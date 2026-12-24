---
id: PLAN-M2-18-01
tags: [planning, milestone-2, cicd, github-actions, self-hosted-runner, design, pps]
aliases: [PLAN-M2-18 Vấn đề và thiết kế, Thiết kế runner dự phòng]
created: 2026-12-23
updated: 2026-12-24
---
# 🔍 Vấn đề và thiết kế runner dự phòng

> [!abstract] TL;DR
> Org hết phút GitHub Actions nên CI không chạy, image không được build, `pps-deploy` không được gọi. Merge vẫn bấm được vì gói Free không có branch protection. Cách sửa: đặt **một self-hosted runner trên Máy 3**. Máy 3 là máy rảnh nhất, cùng kiến trúc ARM64 với image cần build, và runner tự host không tính phút. Biến repo `PP_RUNNER` chọn runner cho từng repo; workflow chỉ đổi dòng `runs-on`, bỏ QEMU khi chạy trên ARM64, và đặt khóa SSH deploy vào thư mục tạm của job.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/00-index|PLAN-M2-18]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/02-pending-questions/00-index|02 Pending Questions]]

## 1. Bằng chứng hết quota (đo 2026-12-23)

| Mục | Giá trị | Nguồn |
|---|---|---|
| Gói org | Free, 2.000 phút/tháng cho repo private | `gh api orgs/<org>` |
| Đã dùng tháng 12 | 2.009 phút Linux (≈ 12,05 USD giá niêm yết, 0,006 USD/phút) | API billing usage |
| Thông báo trên run | *"The job was not started because recent account payments have failed or your spending limit needs to be increased."* | Annotation run `pps-deploy` 51252630360, `pps-account-service` 51248894483 |
| Tốc độ 7 ngày gần nhất | ≈ 180 phút/ngày (PP ≈ 38%, CP ≈ 62%); cao điểm 20 → 22/12 ≈ 305 phút/ngày | API billing usage theo ngày |
| Reset | Đầu tháng, khoảng 2027-01-01 | Chu kỳ billing tháng |
| Branch protection | Không có (gói Free, repo private trả `403 Upgrade to GitHub Pro`) | `gh api .../branches/main/protection` |

Hệ quả: merge vẫn vào `main` nhưng không chạy test, không có image, VM vẫn chạy bản cũ. Sau khi quota reset, CI **không tự chạy lại** cho các merge đã bị chặn; phải chạy lại run `main` mới nhất của từng repo.

> [!warning] Không phải lỗi quota
> Run `pps-account-service` 51247374053 (04:29, ngay trước khi bị chặn) lỗi thật ở bước *Build and test (Testcontainers…)*. Phải tách lỗi này ra khi thử runner ở R4, để không đổ cho runner.

## 2. Máy nào chạy được CI (đo lúc 13:11, 2026-12-23, chỉ đọc)

| Máy | Vai trò | Lõi | RAM còn dùng được | Tải | Ổ trống | Kết luận |
|---|---|---|---|---|---|---|
| **Máy 3** `pp-m3-frontend` | provider-client, Caddy (3 container) | 1 | **4,2 / 5,5 GB** | load 0,02 | 18 GB | ✅ **Chọn** |
| Máy 5 `shared-m5-pms` | PMS, dùng chung | 1 | 4,0 GB | thấp | 17 GB | 🟡 Máy chung với team khác, để làm runner thứ hai sau (TD-1801) |
| Máy 1, 2 | Service PP | 1 | ≈ 3,0 GB | thấp | 15 GB | ❌ Tranh CPU với service, lại là đích deploy |
| Máy 4 `shared-m4-gateway` | Gateway, Kafka chung | 2 | 7 GB (phần lớn cache) | load ≈ 1, container 24% CPU | 40 GB | ❌ Nghẽn thì cả PP và CP hỏng |
| Máy 6 `pp-m6-db` | 15 PostgreSQL, 4 Redis, ES | 2 | 7 GB | load 1,7 | 15 GB | ❌ Điểm lỗi đơn (Rationale 04) |

Máy 3: Oracle Linux 9.9 `aarch64`, Docker 29.10.2, Compose 5.8.1, có Tailscale, firewall mở `ssh`, `http`, `https`. **Chưa có** `git`, Java, Node: `setup-java`, `setup-node` tự tải bản ARM64; `git` phải cài (R1).

## 3. Thiết kế

![[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/assets/01-cicd-runner-flow.excalidraw.md]]

| # | Quyết định | Chi tiết | PQ |
|---|---|---|---|
| D1 | Một runner trên Máy 3 | Tên `pp-m3-runner`, label mặc định `self-hosted`, `Linux`, `ARM64` cộng label riêng `pp-m3`; chạy như service systemd bằng user riêng `ghrunner` | PQ-1801 ✅ |
| D2 | Biến repo `PP_RUNNER` chọn runner | `runs-on: ${{ fromJSON(vars.PP_RUNNER \|\| '"ubuntu-latest"') }}`. Giá trị JSON: `["self-hosted","Linux","ARM64","pp-m3"]` để chạy Máy 3; xóa biến hoặc đặt `"ubuntu-latest"` để về runner GitHub. Dùng biến **repo** vì biến cấp org không dùng được cho repo private ở gói Free (kiểm lại ở R0) | PQ-1802 ✅ |
| D3 | Phạm vi 13 repo PP | 10 service, `pps-provider-client`, `pps-security-lib`, `pps-deploy`, cộng `pms-service` (PP quản lý deploy). Không đụng repo CP | PQ-1803 ✅ |
| D4 | Bỏ QEMU khi runner là ARM64 | Bước `docker/setup-qemu-action` thêm `if: runner.arch != 'ARM64'`. Trên Máy 3, buildx build `linux/arm64` trực tiếp | - |
| D5 | Khóa SSH deploy nằm trong thư mục tạm của job | Action `deploy-machine` đang ghi `~/.ssh/config`, `~/.ssh/known_hosts`, `~/.ssh/id_deploy`. Runner GitHub mỗi job một máy mới nên không sao; trên Máy 3 thư mục home **còn lại** sau job. Đổi sang `$RUNNER_TEMP/ssh` (runner tự xóa sau job) và gọi `ssh -F`, `scp -F` | - |
| D6 | ShellCheck chạy bằng container | `ubuntu-latest` có sẵn `shellcheck`, Máy 3 thì không. Dùng `docker run --rm koalaman/shellcheck:v0.11.0` (có bản ARM64) để chạy giống nhau ở cả hai nơi. Ghim phiên bản: `stable` (v0.12) thêm cảnh báo SC2336/SC2337 làm đỏ script hiện có (đo 2026-12-23) | - |
| D7 | Giới hạn tài nguyên runner, **nhường frontend** | Một runner (job xếp hàng). Service systemd: `MemoryMax=3G`, `CPUWeight=20`, `IOWeight=20`: khi tranh nhau, container frontend (mặc định 100) được khoảng 5 phần CPU và đọc ghi đĩa, job được 1 phần. `.env` của runner: `JAVA_TOOL_OPTIONS=-XX:MaxRAMPercentage=20` để mọi JVM trong job (Maven và JVM test Surefire tách ra) tối đa khoảng 1,1 GB. Giới hạn **không** áp lên container do job tạo qua Docker (Testcontainers, `docker build`): R6 đo RAM cả máy | PQ-1804 ✅ |
| D8 | Giới hạn ai dùng được runner | Runner group mặc định của org, đổi tên thành `pp-runners`, đặt *Selected repositories*: 13 repo PP, không cho public, *Workflow access* All workflows. Repo CP không có trong danh sách nên không dùng được runner. Lưu ý: runner cấp org nào đăng ký sau này cũng vào group này (gói Free chỉ có một group) | PQ-1805 ✅ |
| D9 | Mặc định sau khi quota reset | **Chuyển hẳn sang Máy 3**: mặc định cả sau khi quota reset, không tốn phút; runner GitHub chỉ là dự phòng khi Máy 3 hỏng | PQ-1806 ✅ |
| D10 | Cache build image trên Máy 3 | Khi `runner.environment == 'self-hosted'`: buildx dùng driver `docker` (Docker của máy), bỏ `cache-from/to: type=gha`. Cache layer nằm sẵn trên đĩa Máy 3. Lý do (đo 2026-12-23, job `docker` booking 380 s): 286 s là upload cache lên GitHub, biên dịch chỉ 22 s. Runner GitHub vẫn dùng `type=gha` | Luong Chi Bach chọn, 2026-12-23 |
| D11 | Build image ở PR chỉ khi cần | Job `docker` của PR so commit với nhánh gốc; chỉ build khi đổi `Dockerfile`, `.dockerignore`, `pom.xml`, `.mvn/`, `package*.json`, `nginx.conf`. Merge vẫn luôn build và publish. Giảm khoảng một nửa số job xếp hàng trên runner duy nhất | Luong Chi Bach chọn, 2026-12-23 |

Pipeline sau khi job đã chạy trên runner **giữ nguyên**: GHCR tag `sha-<7>`, dispatch sang `pps-deploy`, `deploy.yml` SSH bằng user `deploy`, rolling Máy 1 rồi Máy 2, healthcheck lỗi thì quay về tag cũ ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/01-cicd-design#1. Luồng|PLAN-M2-07 §1]]).

## 4. Thay đổi code (Claude viết PR ở R3, R4)

| Repo | File | Thay đổi |
|---|---|---|
| `pps-deploy` | `.github/workflows/ci.yml` | `runs-on` theo D2 cho `compose`, `scripts`; ShellCheck bằng container (D6) |
| `pps-deploy` | `.github/workflows/deploy.yml` | `runs-on` theo D2 cho `plan`, `deploy-first`, `deploy-second` |
| `pps-deploy` | `.github/actions/deploy-machine/action.yml` | Thư mục SSH trong `$RUNNER_TEMP` (D5); bước dọn luôn chạy |
| 10 repo service, `pms-service` | `.github/workflows/ci.yml` | `runs-on` cho `verify`, `docker`, `publish`; `if` cho QEMU (D4) |
| `pps-provider-client` | `.github/workflows/ci.yml` | `runs-on` cho `build`, `docker`, `publish`; `if` cho QEMU; D10, D11 |
| `pps-security-lib` | `ci.yml`, `publish.yml` | `runs-on` theo D2 |

Ví dụ một job sau khi sửa:

```yaml
  verify:
    runs-on: ${{ fromJSON(vars.PP_RUNNER || '"ubuntu-latest"') }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with: {distribution: temurin, java-version: 21, cache: maven}
      - run: ./mvnw -B -ntp verify
  publish:
    runs-on: ${{ fromJSON(vars.PP_RUNNER || '"ubuntu-latest"') }}
    steps:
      - uses: docker/setup-qemu-action@v3
        if: runner.arch != 'ARM64'      # Máy 3 build arm64 trực tiếp
      - uses: docker/setup-buildx-action@v3
```

## 5. Rủi ro và cách giảm

| Rủi ro | Cách giảm |
|---|---|
| Máy 3 chỉ 1 lõi: job xếp hàng, một lần `mvnw verify` có Testcontainers có thể 5 → 10 phút | Đo ở R6; vẫn giữ `cancel-in-progress` trên PR; runner thứ hai ở Máy 5 là TD-1801 |
| Frontend chậm hoặc thiếu RAM lúc build | `MemoryMax=3G`, `CPUWeight=20`, `IOWeight=20`, `JAVA_TOOL_OPTIONS=-XX:MaxRAMPercentage=20` (D7); Datadog theo dõi RAM Máy 3 |
| User `ghrunner` ở nhóm `docker` tương đương root trên Máy 3; job có secret deploy | Chỉ repo private của PP, không có fork; khóa SSH chỉ nằm trong `$RUNNER_TEMP` lúc job chạy (D5); ghi TD-1803 |
| Ổ đĩa đầy dần vì image, cache build, `~/.m2` | Script dọn mỗi giờ (`/etc/cron.hourly/pp-runner-prune`) và monitor đĩa (R5) |
| Máy 3 hỏng thì mất cả CI lẫn frontend | Runbook chuyển runner: đặt `PP_RUNNER` về `ubuntu-latest` (khi quota còn) |
| Runner ARM64 của GitHub đang ở dạng *public preview* | Runner tự cập nhật; theo dõi log service; ghi TD-1802 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/00-index|Rollout R0 → R7]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/01-cicd-design|PLAN-M2-07 Thiết kế CI/CD]]
- [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale|Rationale 04]] (Máy 6 là điểm lỗi đơn)
