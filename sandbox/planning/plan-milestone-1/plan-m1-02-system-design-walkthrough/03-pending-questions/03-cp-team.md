---
id: PLAN-M1-02
tags: [planning, milestone-1, design-walkthrough, pending-questions, customer-portal, pps]
aliases: [Pending Questions - CP Team, Việc của team CP, Chốt cùng team CP]
status: Active
created: 2026-11-24
---
# 🟩 Team CP (không còn câu hỏi chặn design, 4 việc chờ)

> [!abstract] Tóm tắt
> **PP không còn câu hỏi nào phải quyết ở nhóm này** (Tran Dinh Hai chốt 2026-11-25). Các mục dưới đây chỉ còn **việc chờ CP làm hoặc xác nhận** (PQ-47 thêm 2026-11-25 từ D05); PP đã quyết cách xử lý nên không chặn design. Giữ ở đây tới khi CP làm xong để không quên. Phản hồi đầy đủ của CP ngày 2026-11-24 ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24|CP Alignment]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team|Team PP]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|Đã chốt]]

## 1. Tóm tắt

| PQ | Câu hỏi | PP đã quyết | Còn chờ | Trạng thái |
|---|---|---|---|---|
| PQ-09 | Xử lý PR #3 của API contract thế nào? | **Yêu cầu CP sửa 3 chỗ rồi mới merge**; câu về rating hỏi riêng, không chặn merge | Hải đăng comment (26/11) → CP sửa và merge | ✅ PP chốt · ⏳ chờ CP |
| PQ-40 | Tên bảng thật của CP để thay bảng stub trong ERD của PP? | **Giữ tên stub hiện tại, đổi một lần** khi ghép data model cả squad | CP gửi tên bảng (T02, T09, T15, hạn 28/11) | ✅ PP chốt · ⏳ chờ CP |
| PQ-41 | Khách của CP đặt phòng Squad 10 qua PMS thì ai thu tiền? | **Đề xuất CP thu và hoàn tiền** | CP chốt trong kế hoạch PMS (T64, 26/11) | ✅ PP đề xuất · ⏳ chờ CP |
| PQ-47 | CP đồng ý ba điểm của D05 chạm tới contract (một điểm chỉ báo)? | **Đề xuất**, xem §2 | PP gửi qua PR #3, CP trả lời | 📝 PP đề xuất · ⏳ chờ gửi |

PQ-11 (CP chọn SSO provider nào) đã đóng: hai portal dùng OAuth client riêng nên CP chọn gì cũng không ảnh hưởng PP ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|Đã chốt]]).

## 2. Chi tiết từng mục

### PQ-09 - PR #3 của API contract

| Hạng mục | Nội dung |
|---|---|
| Bối cảnh | Mọi thay đổi contract đi qua PR #3 (`feature/contract-1.0.0`). X1 → X11 là 11 điểm sửa hai team thống nhất tối 24/11 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24#4. Bản nháp sửa contract của CP (X1 → X11)\|CP Alignment §4]]) |
| Đã kiểm tra | Hải đọc nhánh ở commit `45e4faf` ngày 2026-11-25: **X1 → X11 có đủ**. PR chưa merge |
| 3 chỗ yêu cầu sửa | (1) `README.md`: dòng Version còn ghi 0.2.0, chưa có dòng changelog 1.0.0. (2) `04-cross-ecosystem-pms.md`: còn ghi chưa chốt PMS lưu bản sao hay chuyển tiếp, dù hai team cùng hướng (PQ-12, CP K37). (3) Cùng file: ghi lập trường của PP về ai thu tiền booking đối tác (PQ-13, PQ-41) |
| Hỏi riêng | Dòng "CP calculates, PP relays": PP muốn CP trả lời PMS về rating trực tiếp (PQ-33). CP không đồng ý thì giữ như cũ |

| Cách xử lý đã cân nhắc | Ưu điểm | Nhược điểm | Kết quả |
|---|---|---|---|
| **Yêu cầu sửa 3 chỗ, hỏi riêng câu rating** | Bản merge sạch; có bằng chứng review (TW-M02); PMS chưa xong cũng không chặn | Chờ CP sửa một vòng | ✅ Chọn |
| Approve ngay, sửa sau | Contract vào `main` sớm | Bản chính thức còn chỗ cũ, phải mở PR nữa | Loại |
| Chờ chốt PMS với Squad 10 rồi mới merge | Một lần là xong | Bị Squad 10 chặn, dễ trễ S1-15 | Loại |
| PP tự sửa trên nhánh của CP | Nhanh nhất | Sửa nhánh người khác, trái đề nghị của CP | Loại |

Comment soạn sẵn: [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/02-outgoing-messages-2026-11-25|Outgoing Messages §2]] (chưa gửi). Ảnh hưởng: S1-15, S1-16, D06, D11.

### PQ-40 - Tên bảng thật của CP

| Hạng mục | Nội dung |
|---|---|
| Bối cảnh | ERD của PP vẽ bảng của CP thành **stub** (bảng xám chỉ có khóa): `customer`, `order`, `review`, `event_favorite`. Hai team thống nhất stub phải mang tên bảng thật; mới có `review` đã khớp |
| Quyết định | Giữ tên hiện tại trong ERD v03 (PQ-38); đổi **một lần** ở D16 / S2-04 khi ghép data model cả squad |
| Vì sao | CP chỉ có tên bảng sau 28/11. Chờ thì trễ ERD v03; đổi nhiều lần thì phải sinh lại hình nhiều lần |
| Lưu ý gửi CP | Tránh đặt tên bảng là `order` vì trùng từ khóa SQL |

### PQ-41 - Khách CP đặt phòng Squad 10

| Hạng mục | Nội dung |
|---|---|
| Bối cảnh | Chiều kia đã chốt ở PQ-13: khách Squad 10 đặt phòng của PP thì **Squad 10 tự thu tiền**, PP chỉ ghi nhận booking (`PARTNER_COLLECTED`). PQ-41 là chiều ngược lại |
| Đề xuất của PP | Áp cùng luật: **CP thu tiền và hoàn tiền** cho khách của mình, phía Squad 10 không giữ escrow ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|Rationale PM13]]) |
| Vì sao | Một luật cho cả hai chiều; khách trả qua cổng quen thuộc; ít tích hợp nhất |
| Đã loại | Squad 10 thu tiền (khách phải trả qua cổng của squad khác); chia đôi (phải đối soát giữa hai squad) |
| Ai chốt | CP, trong T64. Tin soạn sẵn: [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/02-outgoing-messages-2026-11-25\|Outgoing Messages §3]] (chưa gửi). Ảnh hưởng: PMS contract (S1-16) |

### PQ-47 - Ba điểm của D05 chạm tới contract

| Điểm | Đề xuất của PP | Nếu CP không đồng ý |
|---|---|---|
| Tên có chữ Thái (**báo**, PQ-51) | Tên provider, branch, phòng là chữ Latin hoặc chữ Thái; `q` nhận cả hai, không phân biệt dấu tiếng Việt. Contract không giới hạn bộ chữ nên **không sửa schema**; CP cần gửi `q` dạng UTF-8 (REST thì percent-encode) và font hiển thị được chữ Thái | CP chưa có font Thái: kết quả và điểm không đổi, chỉ lỗi hiển thị; PP gợi ý provider ghi thêm tên Latin |
| Lỗi thử lại được | Quote với `roomId` lạ: `ROOM_NOT_FOUND` như contract (phòng vừa tạo có thể 404 vài giây). Tạo booking mà directory chưa kịp, hoặc một shard lỗi: `ERROR` với `retryable = true`, PP đề xuất **dùng mã đã có** `BOOKING_UNAVAILABLE`, `SEARCH_UNAVAILABLE`; bảng lỗi của **quote** chưa có `BOOKING_UNAVAILABLE`, xin thêm | Thêm mã mới qua PR #3 |
| `matchScore` | Đếm mỗi **term** và mỗi **giá trị** lọc khớp là một điểm (contract ghi "matched terms and filters") | Đếm theo bộ lọc thay vì theo giá trị, chỉ sửa bitmask |

Nguồn: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Walkthrough]] §4.2, §7.1, §7.3. Ảnh hưởng: S1-15, D06, S1-25 (font).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24|CP Alignment 2026-11-24]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index|HO-M1-03]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index|HO-M1-01 API Contract]]
