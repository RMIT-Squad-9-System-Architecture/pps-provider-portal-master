---
tags: [technical-documents, git-flow, ci, github-actions, pps]
aliases: [CI & Branch Health, Hướng dẫn CI]
created: 2026-12-12
updated: 2026-12-12
---
# 🩺 CI & Branch Health

> [!abstract] TL;DR
> Mỗi repo `pps-*` có workflow **CI** (GitHub Actions). CI chạy khi mở hoặc cập nhật PR vào `develop`/`main`, và chạy lại sau khi merge. CI **chỉ để tham khảo**: đỏ vẫn merge được (người dùng chốt 2026-12-12). Quy ước của team: **thấy `develop` đỏ thì sửa trước, chưa merge thêm gì vào repo đó**.

**Điều hướng:** [[technical-documents/git-flow/00-index|🏠 Git Flow]] · ← Prev [[technical-documents/git-flow/03-release-and-freeze|Release & Freeze]]

## 1. CI chạy khi nào, làm gì

| Sự kiện | Chạy trên |
|---|---|
| Mở PR vào `develop` hoặc `main`, hoặc push thêm commit vào nhánh của PR đó | Nhánh của PR |
| Merge (push) vào `develop` hoặc `main` | Nhánh đích |
| Push lên nhánh chưa mở PR | Không chạy |

| Loại repo | Job | Việc |
|---|---|---|
| 9 repo service | `verify` | `./mvnw verify` (build, test, Testcontainers) |
| 9 repo service | `docker` | `docker build` (không push) |
| `pps-provider-client` | `build` | `npm ci`, lint, build, test |
| `pps-provider-client` | `docker` | `docker build` (không push) |
| `pps-deploy` | `compose` | Kiểm `docker-compose.yml` hợp lệ, không dùng tag `latest` |

File workflow: `.github/workflows/ci.yml` trong từng repo. CI không build-push image và không deploy.

## 2. Xem nhánh có "khỏe" không

Nhánh khỏe là **lượt CI mới nhất trên nhánh đó xanh**.

| Cách | Ở đâu |
|---|---|
| Trang repo | Chọn nhánh `develop`; cạnh commit mới nhất có ✅ xanh, ❌ đỏ, 🟡 đang chạy. Bấm vào để xem job |
| Tab **Actions** | Lọc **Branch: develop** để xem lịch sử, ví dụ `https://github.com/RMIT-Squad-9-System-Architecture/<repo>/actions?query=branch%3Adevelop` |
| Trang **Branches** | `https://github.com/RMIT-Squad-9-System-Architecture/<repo>/branches`, dấu trạng thái cạnh từng nhánh |
| PR của mình | Tab **Checks**, hoặc khung trạng thái cuối tab **Conversation** |

Xem cả 11 repo một lúc (cần `gh` CLI đã `gh auth login`):

```bash
ORG=RMIT-Squad-9-System-Architecture
for r in $(gh repo list $ORG --limit 50 --json name -q '.[].name' | grep '^pps-'); do
  printf "%-32s %s\n" $r "$(gh run list -R $ORG/$r --branch develop --limit 1 \
    --json conclusion,displayTitle -q '.[0] | "\(.conclusion) | \(.displayTitle)"')"
done
```

Mỗi repo một dòng `success | ...` hoặc `failure | ...`. Dòng trống nghĩa là nhánh chưa có lượt chạy nào (ví dụ `main` trước lần release đầu).

## 3. Thao tác với một lượt chạy

| Muốn làm | Bấm |
|---|---|
| Xem vì sao đỏ | Tab **Actions** → lượt chạy → job (`verify`, `docker`...) → mở bước có ❌ để đọc log |
| Chạy lại (lỗi mạng, tải dependency) | Trong lượt chạy → **Re-run jobs** → **Re-run failed jobs** |
| Hủy lượt đang chạy | Trong lượt chạy → **Cancel workflow** |
| Chạy tay | Chưa có: workflow chưa có trigger `workflow_dispatch` |

Lượt mới trên cùng nhánh tự hủy lượt cũ đang chạy (`concurrency`), nên push liên tục không xếp hàng.

## 4. Quy trình khi làm task

1. Tạo nhánh từ `develop` mới nhất: `git switch develop && git pull && git switch -c feature/<tên>`.
2. Trước khi push, chạy trên máy đúng những gì CI chạy:
   - Backend: `./mvnw verify` (cần Docker cho Testcontainers).
   - Frontend: `npm run lint && npm run build`.
3. Mở PR vào `develop`, điền template, chờ tab **Checks**.
4. CI đỏ: đọc log (§3), sửa, push thêm commit vào cùng nhánh; CI tự chạy lại.
5. Merge bằng **Create a merge commit** (repo chỉ cho cách này). Nhánh tự xóa sau merge.
6. Sau merge, xem lượt CI trên `develop` (§2). Đỏ thì người vừa merge mở PR sửa ngay.

## 5. Khi `develop` đỏ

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
| Chặn push thẳng vào `develop`, `main` | Chưa bật: organization gói Free (xem [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/03-github-setup/02-branch-protection\|Branch Protection]]). Tạm là quy ước |
| CI bắt buộc xanh mới merge | Không áp dụng, theo quyết định 2026-12-12 |
| CD (build-push image, deploy tự động) | Không có; đề bài không chấm CI/CD, chỉ chấm kết quả deploy |

## 🔗 Liên kết kiến thức
- [[technical-documents/git-flow/01-branching-model|Branching Model]]
- [[technical-documents/devops/01-local-environment|Local Environment]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/04-ci|PLAN-M2-07 §6.5 CI]]
