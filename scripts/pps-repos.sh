#!/usr/bin/env bash
# pps-repos.sh: run one git or build command across every PP repo in codebase/.
#
# Usage: scripts/pps-repos.sh <command> [args] [--only repo1,repo2]
#   checkout <branch>   switch every repo to <branch> (local, or tracked from origin)
#   update              git fetch --prune, then git pull --ff-only on the current branch
#   package             Maven package (with tests)
#   check               Maven package -DskipTests (build check only)
#   test                Maven test
#   list                show the repos found and their current branch
#
# Paths are resolved from where this file lives, so it works on any machine:
#   <repo master>/scripts/pps-repos.sh -> repos in <repo master>/codebase/pps-*
# Override with PPS_CODEBASE=/other/path.
# A repo that fails or cannot run the command is reported and skipped; the run continues.
# Logs: scripts/logs/<time>-<command>/ (gitignored). Exit code 1 when any repo failed.

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MASTER_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
CODEBASE="${PPS_CODEBASE:-$MASTER_DIR/codebase}"
LOG_ROOT="$SCRIPT_DIR/logs"

if [ -t 1 ]; then
  C_OK=$'\e[32m'; C_FAIL=$'\e[31m'; C_SKIP=$'\e[33m'; C_DIM=$'\e[2m'; C_OFF=$'\e[0m'
else
  C_OK=""; C_FAIL=""; C_SKIP=""; C_DIM=""; C_OFF=""
fi

usage() { sed -n '2,17p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; }

CMD="${1:-}"; [ $# -gt 0 ] && shift
ARG=""
ONLY=""
while [ $# -gt 0 ]; do
  case "$1" in
    --only) ONLY="${2:-}"; shift 2 ;;
    --only=*) ONLY="${1#--only=}"; shift ;;
    -h|--help) usage; exit 0 ;;
    *) if [ -z "$ARG" ]; then ARG="$1"; shift; else echo "Unknown argument: $1" >&2; exit 2; fi ;;
  esac
done

case "$CMD" in
  checkout) [ -n "$ARG" ] || { echo "checkout needs a branch name, e.g. scripts/pps-repos.sh checkout main" >&2; exit 2; } ;;
  update|package|check|test|list) ;;
  ""|-h|--help|help) usage; exit 0 ;;
  *) echo "Unknown command: $CMD" >&2; usage; exit 2 ;;
esac

[ -d "$CODEBASE" ] || { echo "Codebase folder not found: $CODEBASE (set PPS_CODEBASE)" >&2; exit 2; }

# Collect repos: every git repo named pps-* in the codebase folder.
REPOS=()
for d in "$CODEBASE"/pps-*/; do
  [ -d "$d/.git" ] || [ -f "$d/.git" ] || continue
  name="$(basename "$d")"
  if [ -n "$ONLY" ] && [[ ",$ONLY," != *",$name,"* ]]; then continue; fi
  REPOS+=("$name")
done
[ ${#REPOS[@]} -gt 0 ] || { echo "No pps-* git repos found in $CODEBASE" >&2; exit 2; }

STAMP="$(date +%Y%m%d-%H%M%S)"
LOG_DIR="$LOG_ROOT/$STAMP-$CMD${ARG:+-${ARG//\//_}}"
mkdir -p "$LOG_DIR"
SUMMARY="$LOG_DIR/summary.log"

if [ "$CMD" = list ]; then
  {
    echo "command : list"
    echo "codebase: $CODEBASE"
    echo "time    : $(date '+%Y-%m-%d %H:%M:%S')"
    echo
  } > "$SUMMARY"
  for r in "${REPOS[@]}"; do
    b="$(git -C "$CODEBASE/$r" branch --show-current 2>/dev/null)"
    printf "%-34s %s\n" "$r" "${b:-(detached)}" | tee -a "$SUMMARY"
  done
  echo "${C_DIM}Summary: $SUMMARY${C_OFF}"
  exit 0
fi

OK=(); FAILED=(); SKIPPED=()
SKIP_REASON=""

# --- per-repo actions: return 0 ok, 1 failed, 3 skipped (reason in SKIP_REASON) ---

run_checkout() {
  local repo_dir="$1" branch="$ARG"
  git -C "$repo_dir" fetch --prune origin || { SKIP_REASON="git fetch failed"; return 3; }
  if [ "$(git -C "$repo_dir" branch --show-current)" = "$branch" ]; then
    echo "Already on $branch"; return 0
  fi
  if [ -n "$(git -C "$repo_dir" status --porcelain --untracked-files=no)" ]; then
    SKIP_REASON="uncommitted changes, commit or stash first"; return 3
  fi
  if git -C "$repo_dir" show-ref -q --verify "refs/heads/$branch"; then
    git -C "$repo_dir" switch "$branch" || { SKIP_REASON="git switch failed (see log)"; return 3; }
  elif git -C "$repo_dir" show-ref -q --verify "refs/remotes/origin/$branch"; then
    git -C "$repo_dir" switch --track "origin/$branch" || { SKIP_REASON="git switch failed (see log)"; return 3; }
  else
    SKIP_REASON="branch $branch not found locally or on origin"; return 3
  fi
}

run_update() {
  local repo_dir="$1" branch
  branch="$(git -C "$repo_dir" branch --show-current)"
  [ -n "$branch" ] || { SKIP_REASON="detached HEAD, checkout a branch first"; return 3; }
  git -C "$repo_dir" fetch --prune origin || { SKIP_REASON="git fetch failed"; return 3; }
  if ! git -C "$repo_dir" rev-parse -q --verify "@{upstream}" >/dev/null; then
    SKIP_REASON="branch $branch has no upstream (fetched only)"; return 3
  fi
  git -C "$repo_dir" pull --ff-only || { SKIP_REASON="pull failed: local changes or diverged from origin (see log)"; return 3; }
}

run_maven() {
  local repo_dir="$1"; shift
  if [ ! -f "$repo_dir/pom.xml" ]; then SKIP_REASON="not a Maven repo"; return 3; fi
  if [ -f "$repo_dir/mvnw" ]; then
    (cd "$repo_dir" && sh ./mvnw -B -ntp "$@")
  elif command -v mvn >/dev/null; then
    (cd "$repo_dir" && mvn -B -ntp "$@")
  else
    SKIP_REASON="no mvnw and no mvn on PATH"; return 3
  fi
}

run_one() {
  local repo_dir="$1"
  case "$CMD" in
    checkout) run_checkout "$repo_dir" ;;
    update)   run_update "$repo_dir" ;;
    package)  run_maven "$repo_dir" package ;;
    check)    run_maven "$repo_dir" package -DskipTests ;;
    test)     run_maven "$repo_dir" test ;;
  esac
}

{
  echo "command : $CMD ${ARG}"
  echo "codebase: $CODEBASE"
  echo "started : $(date '+%Y-%m-%d %H:%M:%S')"
  echo
} > "$SUMMARY"

echo "${C_DIM}$CMD ${ARG} on ${#REPOS[@]} repo(s) in $CODEBASE${C_OFF}"
echo "${C_DIM}logs: $LOG_DIR${C_OFF}"
if [ "$CMD" = test ] || [ "$CMD" = package ]; then
  if ! docker info >/dev/null 2>&1; then
    echo "${C_SKIP}WARNING: Docker is not running. Tests that use Testcontainers will FAIL; start Docker or use 'check' to build without tests.${C_OFF}"
    echo "warning : Docker not running" >> "$SUMMARY"
  fi
fi

i=0
for r in "${REPOS[@]}"; do
  i=$((i + 1))
  repo_dir="$CODEBASE/$r"
  log="$LOG_DIR/$r.log"
  printf "[%2d/%d] %-34s " "$i" "${#REPOS[@]}" "$r"
  start=$(date +%s)
  SKIP_REASON=""
  run_one "$repo_dir" > "$log" 2>&1
  rc=$?
  secs=$(( $(date +%s) - start ))
  branch="$(git -C "$repo_dir" branch --show-current 2>/dev/null)"
  if [ $rc -eq 0 ]; then
    OK+=("$r"); echo "${C_OK}OK${C_OFF}   ${secs}s  (${branch})"
    printf "OK    %-34s %4ss  %s\n" "$r" "$secs" "$branch" >> "$SUMMARY"
  elif [ $rc -eq 3 ]; then
    SKIPPED+=("$r"); echo "${C_SKIP}SKIP${C_OFF} ${SKIP_REASON}"
    printf "SKIP  %-34s %4ss  %s\n" "$r" "$secs" "$SKIP_REASON" >> "$SUMMARY"
    echo "SKIP: $SKIP_REASON" >> "$log"
  else
    FAILED+=("$r"); echo "${C_FAIL}FAIL${C_OFF} ${secs}s  see $log"
    printf "FAIL  %-34s %4ss  %s\n" "$r" "$secs" "$log" >> "$SUMMARY"
    # Show the real error lines (Maven [ERROR] without its help footer), else the log tail.
    errs="$(grep -E '^\[ERROR\] .+' "$log" | grep -vE 'Help 1|re-run|Re-run|For more information|full stack trace|^\[ERROR\] *$' | head -n 10 | cut -c1-220)"
    [ -n "$errs" ] || errs="$(tail -n 10 "$log" | cut -c1-220)"
    printf '%s\n' "$errs" | sed "s/^/       ${C_DIM}| /;s/\$/${C_OFF}/"
  fi
done

{
  echo
  echo "finished: $(date '+%Y-%m-%d %H:%M:%S')"
  echo "ok ${#OK[@]}, skipped ${#SKIPPED[@]}, failed ${#FAILED[@]}"
} >> "$SUMMARY"

echo
echo "Done: ${C_OK}${#OK[@]} ok${C_OFF}, ${C_SKIP}${#SKIPPED[@]} skipped${C_OFF}, ${C_FAIL}${#FAILED[@]} failed${C_OFF}"
[ ${#SKIPPED[@]} -gt 0 ] && echo "Skipped: ${SKIPPED[*]}"
[ ${#FAILED[@]} -gt 0 ] && echo "Failed : ${FAILED[*]}"
echo "Summary: $SUMMARY"
[ ${#FAILED[@]} -eq 0 ]
