---
id: PLAN-M1-02
tags: [planning, milestone-1, design-walkthrough, pending-questions, customer-portal, pps]
aliases: [Pending Questions - CP Team, Việc của team CP, Chốt cùng team CP]
status: Active
created: 2026-11-24
---
# 🟩 Team CP (việc PP đang chờ CP làm)

> [!abstract] Tóm tắt
> Những gì CP phải làm hoặc tự chốt mà PP cần kết quả. Không chặn design của PP: PP đã có giả định cho từng mục. Phản hồi đầy đủ của CP ngày 2026-11-24 ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24|CP Alignment]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team|Team PP]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|Đã chốt]]

## 1. Danh sách

| PQ    | Mã gốc                | CP cần làm                                                                                                                                               | Giả định PP đang dùng                                                                                                                                                                                                                               | Ảnh hưởng PP                      |
| ----- | --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------- |
| PQ-09 | CP P4 · X1 → X11 · N3 | Khi thiết kế hai bên ổn định, đưa draft 0.2.1 của PP + X1 → X11 vào **PR #3** (`feature/contract-1.0.0`); nhận bỏ kiểu `Origin` khỏi contract squad (X9). **Cập nhật 2026-11-25: CP ghi X1 → X11 đã vào nhánh PR #3, chưa thấy merge vào `main`**; từ nay mọi thay đổi contract đi qua PR #3 (đề nghị của CP) | PP **không commit** 0.2.1 riêng; nội dung đã khớp X1 → X11 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24#4. Bản nháp sửa contract của CP (X1 → X11)\|CP Alignment §4]]) | S1-15, S1-16, D06, D11            |
| PQ-40 | CP C2                 | Gửi tên bảng thật của CP để PP đổi stub `customer`, `order`, `review`, `event_favorite`                                                                  | `review` đã khớp; các stub khác giữ tên hiện tại                                                                                                                                                                                                    | ERD D04, bản gộp D16 (S2-04)      |
| PQ-41 | CP O3 (chiều ngược)   | Chốt khách của CP đặt phòng Squad 10 qua PMS thì thanh toán ở đâu                                                                                        | Đối xứng PQ-13: squad sở hữu phòng không thu tiền, bên bán (CP) tự thu                                                                                                                                                                              | PMS contract (S1-16)              |
| PQ-11 | D02 §4 · CP C10       | Chọn SSO provider ở kickoff identity-service                                                                                                             | PP dùng Google (✅ đã chốt phía PP); CP không bắt buộc giống                                                                                                                                                                                         | D07 nếu dùng chung client library |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24|CP Alignment 2026-11-24]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index|HO-M1-03]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index|HO-M1-01 API Contract]]
