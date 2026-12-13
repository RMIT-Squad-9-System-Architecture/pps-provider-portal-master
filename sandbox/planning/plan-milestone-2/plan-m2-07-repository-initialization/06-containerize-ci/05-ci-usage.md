---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, ci, github-actions]
aliases: [PLAN-M2-07 CI Usage, Hướng dẫn dùng CI]
created: 2026-12-12
updated: 2026-12-12
---
# 🩺 §6.6a. Dùng CI và kiểm tra sức khỏe nhánh

> [!abstract] Tóm tắt
> CI đã chạy trên cả 11 repo (2026-12-12): khi mở PR và sau khi merge vào `develop`/`main`. CI chỉ để tham khảo. Hướng dẫn chi tiết cho thành viên nằm ở [[technical-documents/git-flow/04-ci-and-branch-health|CI & Branch Health]]; note này theo dõi việc đã cài và việc phổ biến cho team.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/00-index|Task 4 Containerize]] · ← [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/04-ci|§6.5 CI]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]]

## 1. Đã cài (2026-12-12)

| Việc | Kết quả |
|---|---|
| Trigger `pull_request` và `push` cho `develop`, `main` trong `ci.yml` của 11 repo | ✅ Merge ở PR #1 mỗi repo |
| Repo chỉ cho merge commit, tự xóa nhánh sau merge | ✅ 11 repo (`gh repo edit`) |
| Lượt CI sau merge trên `develop` | ✅ 11/11 `success` |
| PR thử từ nhánh tách khỏi `develop` (`pps-rating-service` PR #2, đã đóng) | ✅ `verify`, `docker` tự chạy và xanh |
| Tài liệu cho thành viên | ✅ [[technical-documents/git-flow/04-ci-and-branch-health\|CI & Branch Health]] |

## 2. Việc còn lại

- [ ] Gửi link [[technical-documents/git-flow/04-ci-and-branch-health|CI & Branch Health]] cho team, nhắc quy ước "`develop` đỏ thì sửa trước" (§5 của tài liệu)
- [ ] Mỗi thành viên chạy thử lệnh xem 11 repo (§2 của tài liệu) và mở một PR đầu tiên thấy tab **Checks**
- [ ] (Tùy chọn) Badge CI trong README 11 repo
- [ ] (Tùy chọn) Trigger `workflow_dispatch` để có nút chạy tay
- [ ] Chặn push thẳng khi organization có gói Team ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/03-github-setup/02-branch-protection|§3.4]])

## 3. Đối chiếu đề bài

Đề bài (rubric M2, Common Requirements) không yêu cầu và không chấm riêng CI/CD; tiêu chí Deployment chấm kết quả deploy nhiều máy. CI giữ lại để bắt lỗi build sớm và làm bằng chứng "tận dụng GitHub" ở tiêu chí Teamwork. CD (§10) hạ xuống tùy chọn.

## 🔗 Liên kết kiến thức
- [[technical-documents/git-flow/01-branching-model|Branching Model]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/04-ci|§6.5 CI]]
