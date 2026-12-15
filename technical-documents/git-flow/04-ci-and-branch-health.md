---
tags: [technical-documents, git-flow, ci, github-actions, pps]
aliases: [CI & Branch Health, Hướng dẫn CI]
created: 2026-12-12
updated: 2026-12-15
---
# 🩺 CI & Branch Health

> [!abstract] TL;DR
> Mỗi repo `pps-*` có workflow **CI** (GitHub Actions). CI chạy khi mở hoặc cập nhật PR vào `main`, và khi merge vào `main` thì build image, deploy (PQ-817, 2026-12-15: bỏ `develop`). **CI xanh mới merge** (R2, 2026-12-13, thay quy ước "chỉ tham khảo" ngày 2026-12-12). Quy ước của team: **thấy `main` đỏ thì sửa trước, chưa merge thêm gì vào repo đó**.

**Điều hướng:** [[technical-documents/git-flow/00-index|🏠 Git Flow]] · ← Prev [[technical-documents/git-flow/03-release-and-freeze|Release & Freeze]]

## 1. CI chạy khi nào, làm gì

| Sự kiện | Chạy trên |
|---|---|
| Mở PR vào `main`, hoặc push thêm commit vào nhánh của PR đó | Nhánh của PR |
| Merge (push) vào `main` | `main`: chạy lại test, build image `arm64`, đẩy GHCR, gọi deploy (Rollout S1-03) |
| Push lên nhánh chưa mở PR | Không chạy |

| Loại repo | Job | Việc |
|---|---|---|
| 9 repo service | `verify` | `./mvnw verify` (build, test, Testcontainers) |
| 9 repo service | `docker` | `docker build` (không push) |
| `pps-provider-client` | `build` | `npm ci`, lint, build, test |
| `pps-provider-client` | `docker` | `docker build` (không push) |
| `pps-deploy` | `compose` | Kiểm `docker-compose.yml` hợp lệ, không dùng tag `latest` |

File workflow: `.github/workflows/ci.yml` trong từng repo. Job `publish` (build-push image, dispatch `pps-deploy`) chỉ chạy khi merge `main`: [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/01-cicd-design\|Thiết kế CI/CD]].

## 2. Xem nhánh có "khỏe" không

Nhánh khỏe là **lượt CI mới nhất trên nhánh đó xanh**.

| Cách | Ở đâu |
|---|---|
| Trang repo | Chọn nhánh `main`; cạnh commit mới nhất có ✅ xanh, ❌ đỏ, 🟡 đang chạy. Bấm vào để xem job |
| Tab **Actions** | Lọc **Branch: main** để xem lịch sử, ví dụ `https://github.com/RMIT-Squad-9-System-Architecture/<repo>/actions?query=branch%3Amain` |
| Trang **Branches** | `https://github.com/RMIT-Squad-9-System-Architecture/<repo>/branches`, dấu trạng thái cạnh từng nhánh |
| PR của mình | Tab **Checks**, hoặc khung trạng thái cuối tab **Conversation** |

Xem cả 11 repo một lúc (cần `gh` CLI đã `gh auth login`):

```bash
ORG=RMIT-Squad-9-System-Architecture
for r in $(gh repo list $ORG --limit 50 --json name -q '.[].name' | grep '^pps-'); do
  printf "%-32s %s\n" $r "$(gh run list -R $ORG/$r --branch main --limit 1 \
    --json conclusion,displayTitle -q '.[0] | "\(.conclusion) | \(.displayTitle)"')"
done
```

Mỗi repo một dòng `success | ...` hoặc `failure | ...`. Dòng trống nghĩa là nhánh chưa có lượt chạy nào.

## 3. Thao tác với một lượt chạy

| Muốn làm | Bấm |
|---|---|
| Xem vì sao đỏ | Tab **Actions** → lượt chạy → job (`verify`, `docker`...) → mở bước có ❌ để đọc log |
| Chạy lại (lỗi mạng, tải dependency) | Trong lượt chạy → **Re-run jobs** → **Re-run failed jobs** |
| Hủy lượt đang chạy | Trong lượt chạy → **Cancel workflow** |
| Chạy tay | Chưa có: workflow chưa có trigger `workflow_dispatch` |

Lượt mới trên cùng nhánh tự hủy lượt cũ đang chạy (`concurrency`), nên push liên tục không xếp hàng.

## 4. Quy trình khi làm task

1. Tạo nhánh từ `main` mới nhất: `git switch main && git pull && git switch -c feature/<tên>`.
2. Trước khi push, chạy trên máy đúng những gì CI chạy:
   - Backend: `./mvnw verify` (cần Docker cho Testcontainers).
   - Frontend: `npm run lint && npm run build`.
3. Mở PR vào `main`, điền template, chờ tab **Checks**.
4. CI đỏ: đọc log (§3), sửa, push thêm commit vào cùng nhánh; CI tự chạy lại.
5. CI xanh mới merge (R2), bằng **Create a merge commit** (repo chỉ cho cách này). Nhánh tự xóa sau merge. **Merge là deploy**: báo kênh squad (R7).
6. Sau merge, xem lượt CI trên `main` (§2) và lượt deploy ở `pps-deploy`. Đỏ thì người vừa merge mở PR sửa hoặc revert ngay.

## 5. Khi `main` đỏ hoặc deploy lỗi

| Bước | Ai |
|---|---|
| Báo nhóm, ghi repo và link lượt chạy | Người thấy đầu tiên |
| Mở PR sửa (không push thẳng), hoặc revert PR gây lỗi bằng nút **Revert** trên PR đó | Người merge PR gây lỗi |
| Chưa merge PR khác vào repo đó tới khi xanh lại | Cả team |

## 6. Hoạt động và đóng góp (bằng chứng Teamwork)

Trong từng repo, tab **Insights**:

| Trang | Thấy gì |
|---|---|
| **Contributors** | Commit, dòng thêm và xóa của từng người theo thời gian |
| **Pulse** | Tóm tắt tuần hoặc tháng: PR đã merge, PR mở, issue |
| **Commits** | Biểu đồ commit theo tuần |
| **Pull requests → Closed** | Ai mở, ai review, ai merge |

Repo chỉ cho merge commit để giữ commit gốc của từng người, nên **Contributors** đếm đúng người làm. Repo private trên gói Free có thể bị giới hạn một số trang Insights; **Pulse** và danh sách PR luôn xem được.

## 7. Giới hạn hiện tại

| Mục | Trạng thái |
|---|---|
| Chặn push thẳng vào `main` | Chưa bật: organization gói Free (xem [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/03-branch-protection\|Branch Protection]]). Tạm là quy ước |
| CI bắt buộc xanh mới merge | Quy tắc R2; GitHub chưa ép được (gói Free), tự giữ |
| CD (build-push image, deploy tự động) | Đang làm ở Rollout S1 (S1-02, S1-03, S1-05) |

## 🔗 Liên kết kiến thức
- [[technical-documents/git-flow/01-branching-model|Branching Model]]
- [[technical-documents/devops/01-local-environment|Local Environment]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/01-init-summary#5. CI hiện có|PLAN-M2-07 §6.5 CI]]
