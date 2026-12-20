---
id: PLAN-M2-06
tags: [planning, milestone-2, pending-questions, pps]
aliases: [PLAN-M2-06 Closed History]
---
# ✅ PLAN-M2-06 - Đã chốt

> [!abstract] TL;DR
> 5 câu chốt ngày 2026-12-12: người dùng duyệt toàn bộ đề xuất. Cùng lúc thêm quy tắc chỉ SA được merge lên `main`. PQ-706 đóng 2026-12-19 (ngoài phạm vi PP).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/02-pending-questions/00-index|Pending Questions]]

| Mã | Câu hỏi | Kết quả | Ai chốt, ngày |
|---|---|---|---|
| PQ-701 | Bảo vệ nhánh trên repo private | Kiểm gói khi tạo repo; không được thì xin GitHub Team qua Education, lùi về quy ước + workflow cảnh báo | Người dùng, 2026-12-12 |
| PQ-702 | Nhánh mặc định | `develop` | Người dùng, 2026-12-12 |
| PQ-703 | Cách merge, bảo vệ `develop` | Chỉ merge commit; `develop` cần 1 review + CI | Người dùng, 2026-12-12 |
| PQ-704 | Repo deploy | Có `pps-deploy` giữ Compose và tag image theo môi trường | Người dùng, 2026-12-12 |
| PQ-705 | Lịch load test trên `dev` | Hằng đêm + trước mỗi PR release | Người dùng, 2026-12-12 |
| PQ-706 | Repo squad dùng chung Máy 4 có theo cùng git flow? | Đóng, không cần hỏi CP: không có repo chung; phần PP trên Máy 4 (Gateway) nằm trong `pps-deploy`, theo git flow PP; repo của CP (gồm Kafka chung nếu CP giữ) do CP tự quyết. Phạm vi chỉ PP từ 2026-12-18 | Người dùng, 2026-12-19 |

## 🔗 Liên kết kiến thức
- [[technical-documents/git-flow/00-index|Git Flow]]
