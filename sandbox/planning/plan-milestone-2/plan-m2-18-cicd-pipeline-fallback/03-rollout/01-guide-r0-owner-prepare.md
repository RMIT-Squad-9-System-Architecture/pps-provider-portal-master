---
id: PLAN-M2-18-03-01
tags: [planning, milestone-2, cicd, guide, github, owner, pps]
aliases: [Guide R0 Chuẩn bị owner, Rollout R0]
created: 2026-12-23
updated: 2026-12-24
---
# 🧰 Guide R0 - Chuẩn bị của owner org

> [!abstract] TL;DR
> Năm việc trên laptop và trang Settings của org, không đụng VM. Mục đích: chắc chắn bạn đang dùng quyền owner, ghi lại quota, kiểm runner group `pp-runners` vẫn đúng cấu hình (PQ-1805), xem biến cấp org có dùng được cho repo private không (kiểm thiết kế D2). PQ-1804 (giới hạn tài nguyên) đã chốt 2026-12-23.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/00-index|Rollout]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/02-guide-r1-m3-install|02 Guide R1]]

## Bước 1. `gh` đăng nhập đúng tài khoản owner

```bash
ORG=RMIT-Squad-9-System-Architecture
gh auth status
gh api orgs/$ORG/memberships/$(gh api user --jq .login) --jq .role
```

**Kiểm:** dòng cuối in `admin`. Nếu in `member`: `gh auth login` lại bằng tài khoản owner.

## Bước 2. Ghi lại quota hiện tại

```bash
gh api "organizations/$ORG/settings/billing/usage?year=2026&month=12" \
  --jq '[.usageItems[]|select(.sku=="Actions Linux")]|map(.quantity)|add'
```

**Kiểm:** ra số ≥ 2000 (đã hết quota). Ghi số này vào tracking R0-2 để sau so với số phút sau khi chuyển runner.

## Bước 3. Runner group `pp-runners` (PQ-1805, ✅ đã làm 2026-12-23)

Đã làm cùng ngày viết plan. Cấu hình đúng (làm lại nếu có ai đổi):

1. Org → **Settings** → **Actions** → **Runner groups** → **pp-runners** (group mặc định của org, tên cũ `Default`, đổi 2026-12-23).
2. **Repository access** → **Selected repositories** → bánh răng → tick 13 repo trong `REPOS` . Không tick repo `cps-*`, `pms-master`, `squad-9-room-scanner-api-contract`.
3. **Allow public repositories**: không tick.
4. **Workflow access**: **All workflows**. Nếu để *Selected workflows* với 0 workflow thì runner không nhận job nào.
5. Trang **tự lưu** sau mỗi thay đổi, báo *Runner group updated*. Nút **Save** cạnh tên group chỉ dùng để đổi tên.
6. Group này vẫn là group mặc định: runner cấp org nào đăng ký mà không ghi group đều rơi vào đây, và chỉ repo PP dùng được. Runner của CP nên đăng ký ở cấp repo: **báo kênh squad** một câu (tracking R0-7).

**Kiểm:** trang **Runner groups** ghi dòng `pp-runners` · *Default* · *Selected repositories (13), excluding public repositories*; mở group thấy *All workflows*.

## Bước 4. Biến cấp org có dùng được cho repo private không

Kiểm thiết kế D2 (vì sao dùng biến repo):

1. Org → **Settings** → **Secrets and variables** → **Actions** → tab **Variables** → **New organization variable**.
2. Mở ô **Repository access**, xem các lựa chọn, rồi bấm **Cancel** (không tạo).

**Kiểm:** nếu chỉ có **Public repositories** thì đúng như D2, dùng biến repo. Nếu có **Private repositories** hoặc **Selected repositories**: báo Claude, có thể đổi sang một biến org cho gọn (sửa D2 trước R3).

## Bước 5. Quyền Actions của org

Org → **Settings** → **Actions** → **General**:

| Mục | Giá trị cần có |
|---|---|
| Actions permissions | **Allow all actions and reusable workflows** (workflow dùng `docker/*`, `actions/*`) |
| Fork pull request workflows in private repositories | **Không tick** *Run workflows from fork pull requests* |
| Workflow permissions | Giữ như hiện tại (đang chạy được `publish` lên GHCR) |

**Kiểm:** chụp màn hình trang này, đính vào tracking R0-5 (ảnh không chứa token).

**Kiểm R0 xong:** Bước 1 → 5 đều có kết quả.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/01-problem-and-design#3. Thiết kế|Thiết kế D2, D7, D8]]
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/04-plan-status-tracking|Plan Status Tracking]]
