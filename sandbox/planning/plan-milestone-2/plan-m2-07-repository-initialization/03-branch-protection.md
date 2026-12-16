---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, github, git-flow, branch-protection]
aliases: [Branch Protection Guide, Hướng dẫn bảo vệ nhánh]
created: 2026-12-12
updated: 2026-12-12
---
# 🛡️ Hướng dẫn chặn push thẳng vào `main` (§3.4)

> [!abstract] Tóm tắt
> **Người dùng chốt 2026-12-12:** chỉ cần **không cho push thẳng** vào `main` (2026-12-15 bỏ `develop`, PQ-817); mọi thay đổi phải qua PR. Không bắt buộc review, không bắt buộc CI xanh: CI chỉ để tham khảo. Cách làm: **một ruleset** nhắm cả hai nhánh, bật 3 rule. **Vướng:** organization đang ở gói **Free**, repo private không bật được ruleset (lỗi `403`). **Không được chuyển public để lách:** TW-E02 cấm public sớm hơn 24 giờ trước hạn nộp (P2, trừ 3 điểm). Cách chặn thật trước hạn: xin gói Team (§2).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|PLAN-M2-07]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/00-index|Pending Questions]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]]

## 1. Rule cần bật

Một ruleset tên `protect-main`, target nhánh `main`:

| Rule trên GitHub | Bật | Để làm gì |
|---|---|---|
| Require a pull request before merging | ✅, **Required approvals = 0** | Chặn push thẳng; thay đổi chỉ vào được qua PR. Không cần ai duyệt |
| Block force pushes | ✅ | Chặn `git push --force` ghi đè lịch sử |
| Restrict deletions | ✅ | Chặn xóa nhánh |
| Require status checks to pass | ❌ **Không bật** | CI vẫn chạy trên PR, hiện xanh/đỏ để tham khảo; CI đỏ vẫn merge được |
| Bypass list | Để trống | Không ai, kể cả admin, được push thẳng |

Quy ước "chỉ SA merge `main`" giữ trong [[technical-documents/git-flow/01-branching-model#3. Quy ước|Branching Model §3]] nhưng không cài thành rule.

## 2. Vướng gói Free

Organization `RMIT-Squad-9-System-Architecture` ở gói **Free** (kiểm 2026-12-12). Trên gói này, ruleset và branch protection chỉ dùng được cho repo **public**. Repo private trả lỗi `Upgrade to GitHub Pro or make this repository public`.

| Cách | Làm gì | Ghi chú |
|---|---|---|
| A. Xin gói Team (đề xuất) | Đăng ký qua [GitHub Education](https://education.github.com/) cho organization, hỏi giảng viên xác minh | Cách duy nhất vừa chặn thật vừa giữ private |
| B. Hạ thành viên xuống quyền Read, làm việc trên fork | Organization → **People**: quyền base **Read**; mọi người fork repo, mở PR từ fork | Không cần nâng gói. Chỉ admin merge được PR; admin vẫn push thẳng được |
| C. Quy ước | Giữ quy ước "không push thẳng", nhắc nhau qua review | Không có gì chặn kỹ thuật. Dùng trong lúc chờ A |

> [!danger] Không chuyển public sớm
> **TW-E02:** "không public sớm hơn 24 giờ trước khi nộp"; P2 trừ 3 điểm. Hạn M2 là 13/01 18:00 ([[technical-documents/git-flow/03-release-and-freeze|Release & Freeze]]), nên chỉ đổi public từ **12/01 18:00**. Từ lúc đó gói Free bật được ruleset trên repo public, làm §3 ngay sau khi đổi visibility.

Có gói Team (A) thì làm §3 ngay.

**Người dùng chốt 2026-12-17:** bỏ, không xin gói Team, không làm tiếp; giữ cách C (P1-07 ⚫).

## 3. Cách bật

### 3.1. Trên web (từng repo)

1. Vào repo → **Settings** → **Rules** → **Rulesets** → **New ruleset** → **New branch ruleset**.
2. **Ruleset name:** `protect-main`. **Enforcement status:** **Active**.
3. **Target branches** → **Add target** → **Include by pattern** → gõ `main`.
4. Tick **Restrict deletions** và **Block force pushes**.
5. Tick **Require a pull request before merging**, đặt **Required approvals** là **0**.
6. Không tick **Require status checks to pass**. Bấm **Create**.

### 3.2. Bằng lệnh cho cả 11 repo

```bash
ORG=RMIT-Squad-9-System-Architecture
for r in pps-provider-client pps-discovery-service pps-gateway-service pps-account-service \
         pps-catalogue-service pps-search-service pps-booking-service pps-rating-service \
         pps-event-notification-service pps-pms-integration-service pps-deploy; do
  gh api -X POST "repos/$ORG/$r/rulesets" --input - <<'EOF'
{
  "name": "protect-main",
  "target": "branch",
  "enforcement": "active",
  "conditions": { "ref_name": { "include": ["refs/heads/main"], "exclude": [] } },
  "bypass_actors": [],
  "rules": [
    { "type": "deletion" },
    { "type": "non_fast_forward" },
    { "type": "pull_request", "parameters": {
        "required_approving_review_count": 0,
        "dismiss_stale_reviews_on_push": false,
        "require_code_owner_review": false,
        "require_last_push_approval": false,
        "required_review_thread_resolution": false } }
  ]
}
EOF
  echo "done $r"
done
```

Có gói Team thì làm một lần ở cấp organization thay cho 11 lần: organization → **Settings** → **Repository** → **Rulesets**, chọn repository theo pattern `pps-*`, các rule giống trên.

## 4. Kiểm chứng

| Thử | Kết quả đúng |
|---|---|
| Từ máy: commit rồi `git push origin main` | Bị từ chối, báo `GH013: Repository rule violations` |
| Như trên với `main` | Bị từ chối |
| Mở PR từ `feature/x` vào `main`, CI đỏ | Vẫn bấm Merge được (GitHub không ép; R2 là quy ước) |
| Xem cấu hình | `gh api repos/$ORG/<repo>/rulesets --jq '.[].name'` ra `protect-main` |

## 5. Theo dõi theo repo

| Repo | Đã bật | Đã kiểm push bị chặn |
|---|---|---|
| `pps-provider-client` | ⬜ | ⬜ |
| `pps-discovery-service` | ⬜ | ⬜ |
| `pps-gateway-service` | ⬜ | ⬜ |
| `pps-account-service` | ⬜ | ⬜ |
| `pps-catalogue-service` | ⬜ | ⬜ |
| `pps-search-service` | ⬜ | ⬜ |
| `pps-booking-service` | ⬜ | ⬜ |
| `pps-rating-service` | ⬜ | ⬜ |
| `pps-event-notification-service` | ⬜ | ⬜ |
| `pps-pms-integration-service` | ⬜ | ⬜ |
| `pps-deploy` | ⬜ | ⬜ |

## 🔗 Liên kết kiến thức
- [[technical-documents/git-flow/01-branching-model|Branching Model]]
- [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/02-pending-questions/02-closed-history|PLAN-M2-06 Đã chốt]] - PQ-701
