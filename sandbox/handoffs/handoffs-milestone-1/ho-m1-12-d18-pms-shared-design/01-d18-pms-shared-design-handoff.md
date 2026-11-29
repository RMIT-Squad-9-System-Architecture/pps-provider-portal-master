---
id: HO-M1-12
tags: [handoffs, milestone-1, pms, integration, pps]
aliases: [D18 Handoff, PMS Shared Design Handoff]
status: In Progress
created: 2026-11-28
---
# 🔗 D18 - Bàn giao PMS Shared Design

> [!abstract] Tóm tắt
> D18 có walkthrough, Rationale tích hợp 04 và bản nháp phần Provider Portals của PMS contract, trên nhánh `feature/hai/d18-S1-31` (tách từ `main` ngày 2026-11-28, sau PR #89). PM1 → PM13 được CP đồng ý ngày 2026-11-25. PQ-55 được CP đồng ý ngày 2026-11-28, Tran Dinh Hai chấp nhận 4 điều kiện; D18-1 → D18-4 do Tran Dinh Hai chốt cùng ngày. Squad 10 chưa review gì. D18 không sửa tài liệu của người khác; việc cần họ cập nhật ở §5.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-12-d18-pms-shared-design/00-index|HO-M1-12]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/01-pms-shared-design-walkthrough|D18 Walkthrough]]

## 1. Đã làm

| Tài liệu | Nội dung |
|---|---|
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/01-pms-shared-design-walkthrough\|Walkthrough D18]] | Module và host, dữ liệu, Kafka, publish phòng, booking đối tác, khi chưa biết kết quả, tiền, rating, gói, mock, độ phủ requirement, vấn đáp |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft\|Bản nháp PMS contract]] | Phần Provider Portals (tiếng Anh): 12 topic, payload, lỗi, đối soát, `PARTNER_COLLECTED`, gia hạn |
| [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale\|Rationale tích hợp 04]] | Lý do PQ-55, D18-1 → D18-4 và các phương án đã loại |
| Sổ câu hỏi | PQ-31 → 34, 36, 41, 42 ghi "CP đồng ý 2026-11-25"; PQ-55 sang Đã chốt (chờ Squad 10); PQ-57 đặt lại dòng đã chốt |

## 2. Đã chốt (không mở lại khi review)

| # | Kết quả | Ai chốt |
|---|---|---|
| PQ-55 | `OUTCOME_UNKNOWN`; đối soát cùng khóa mỗi phút trong 30 phút rồi khoảng 10 phút một lần; `deadlineAt` từng lần gửi; hủy theo khóa; hoàn tiền chỉ khi `CANCELLED` hoặc `FAILED` | CP 2026-11-28 (K81 → K85), Tran Dinh Hai chấp nhận |
| D18-1 | Hủy khi create đang chạy: `BOOKING_IN_PROGRESS`, `retryable` true | Tran Dinh Hai 2026-11-28 |
| D18-2 | Rating đối tác theo `providerId` | Tran Dinh Hai 2026-11-28 |
| D18-3 | Gia hạn trước trong 30 ngày cuối bằng gói nối tiếp | Tran Dinh Hai 2026-11-28 |
| D18-4 | `PARTNER_COLLECTED` viết vào contract theo PQ-13, PQ-43 | Đã chốt từ trước |

## 3. Còn chờ

| Việc | Ai | Ghi chú |
|---|---|---|
| Xác nhận PM1 → PM13, PQ-55, bản nháp contract | Squad 10 | Cuộc họp hai squad (PMS plan 0.1 §10) |
| Team nào của Squad 10 làm Listing Publication, Rating Sharing; mở mạng cho Máy 5; ai tạo topic trên mỗi broker | Squad 10, Squad 9 | PMS plan 0.1 §10 |
| Duyệt 8 điểm đầu bản nháp contract (`squadCode`, `source`, tên lỗi, 30 ngày, …) | Bách, khi review PR D18 | Tên lỗi đã chốt `BOOKING_NOT_FOUND` (2026-11-29) |
| Review Team 17 cho PMS plan 0.1 | ✅ Đã gửi Lam 2026-11-28 | |
| Cách đọc PP-PMS-S02 ở PM11 | Giảng viên | Nên hỏi |

## 4. Việc tiếp theo

1. Bách review bản nháp trong PR D18. Sau đó đưa phần Provider Portals vào PMS contract để Team 18 và Squad 10 review. Mỗi squad giữ một bản (Forum D02).
2. Kiểm commit `c15733d` của Lam trên `pms-master` PR #3 (PQ-55 trong PMS plan §5): nội dung khớp D18; plan ghi `NOT_FOUND`, PP đã chốt `BOOKING_NOT_FOUND` (2026-11-29), nhờ Lam sửa chữ này.
3. Mang PQ-55 và D18-1 → D18-4 vào cuộc họp với Squad 10, nói rõ quy tắc áp cho cả hai chiều.
4. Dựng mock Squad 10 cho phần PP (Listing Publication dự phòng) ở M2 nếu Squad 10 trễ.

## 5. Đề nghị cập nhật tài liệu của người khác

D18 không sửa tài liệu của Minh, Bách. Các chỗ dưới đây đang lệch với D18; đề nghị owner cập nhật hoặc phản hồi:

| Tài liệu (owner) | Đề nghị | Theo |
|---|---|---|
| Field guide 05 §3.5 `partner_rating_snapshot` (Bách) | ✅ Đã làm ở PR #102 (ERD v0.2.1, 2026-11-29). Bỏ `FK publication_id`, thêm `RF provider_id`; một dòng cho mỗi `provider_id` và `partner_squad_code`, giữ bản `as_of` mới nhất | D18-2 |
| Field guide 05 §2 (Mermaid), §4 quan hệ m7 (Bách) | ✅ Đã làm ở PR #102 (ERD v0.2.1, 2026-11-29). m7 thành `provider_account` (stub) → `partner_rating_snapshot`, 1 : 0..N, nét đứt (`RF`) | D18-2 |
| ERD 05 và ERD tổng, Excalidraw (Bách) | ✅ Đã vẽ lại m7 từ stub `provider_account` ở ERD v0.2.1 (PR #102, 2026-11-29); không làm bản v03 riêng | D18-2 |
| Field guide 05 §3.1, m1 (Bách) | Không đổi bảng; ghi một provider có tối đa một gói nối tiếp chưa tới ngày hiệu lực | D18-3 |
| SM-14 (Bách) | T1 cho mua gói khi gói hiện tại còn 30 ngày hoặc ít hơn và chưa có gói nối tiếp; T2 gói nối tiếp `valid_from` = `valid_to` cũ + 1 ngày; định nghĩa "đang hiệu lực" = `ACTIVE` và hôm nay trong `valid_from` → `valid_to`; T4 không gỡ phòng khi có gói nối tiếp đã trả tiền | D18-3 |
| SM-17 (Bách) | T6b: `RECEIVED` + cancel → giữ, trả `BOOKING_IN_PROGRESS`. T8: `[*]` + cancel → `CANCELLED` (`booking_id` `NULL`), ghi khóa đã hủy. T1: không tạo khi khóa đã hủy hoặc đã qua `deadlineAt` | D18-1, PQ-55 |
| D11 §6, đặc tả C4 05 dòng 87, Rationale 12 dòng 77 (Minh, PR #92) | Bỏ ghi chú "khóa rating đang lệch"; §6 bước 2 giữ bản mới nhất theo provider và squad đối tác. Sơ đồ C4 05 không cần đổi | D18-2 |
| D11 §7 "Hết hạn gói" (Minh, PR #92) | PMS Scheduler chỉ gỡ phòng khi provider không có gói nối tiếp đã trả tiền; khi gói nối tiếp được thanh toán, Publication Service gửi lại listing với `subscriptionValidTo` mới | D18-3 |
| D11 §5 "Commit muộn" (Minh, PR #92) | Đoạn "chờ CP và Squad 10 thống nhất ở D18" đổi thành trỏ tới kết quả PQ-55 | PQ-55 |
| Sổ PQ trong PR #92 (Minh) | PQ-63 (Minh đề xuất đổi thành PQ-65) chuyển sang Đã chốt theo D18-2 | D18-2 |

## 6. Design nào dùng gì

| Design | Dùng từ D18 |
|---|---|
| D11 (Minh) | Topic và payload ở bản nháp contract; PQ-55, D18-1 → D18-3 |
| D14 (Minh) | Luồng booking đối tác và đối soát (walkthrough §6, §7) |
| D04, ERD v0.2.1 (Bách) | §5 ở trên |
| D17 (Minh) | Trade-off ở Rationale tích hợp 04 §4 và câu vấn đáp ở walkthrough §14 |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-12-d18-pms-shared-design/00-index|HO-M1-12]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 Index]]
- [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale|Rationale tích hợp 04]]
- [[sandbox/status-tracking|Status Tracking]]
