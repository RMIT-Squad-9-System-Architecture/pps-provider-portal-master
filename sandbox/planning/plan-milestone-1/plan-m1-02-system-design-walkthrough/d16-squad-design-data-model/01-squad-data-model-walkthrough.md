---
id: PLAN-M1-02
design: D16
tags: [planning, milestone-1, design-walkthrough, data-model, squad, pps]
aliases: [D16 Walkthrough, Squad Data Model Walkthrough]
status: done
updated: 2026-12-03
---
# D16 - Walkthrough Squad Data Model (CP + PP)

> [!abstract] Tóm tắt
> Ghi lại squad data model gộp CP + PP đã merge ở repo CP (`technical-documents/sdd/17-squad-data-model.md`, CP PR #126 merge 2026-12-01 thành `80baa6c`, đối chiếu lại 2026-12-02 trên `main`). Note này là nguồn cho report M1 mục 4.4 (PLAN-M1-04 R1, R2). Bản gốc là của CP (T05); khi bản đó đổi thì sửa note này trước, rồi report.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d16-squad-design-data-model/00-index|D16]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]

## 1. Nguồn và mốc

| Hạng mục | Nội dung |
|---|---|
| File gộp | Repo CP `technical-documents/sdd/images/squad-erd.excalidraw.md` + `.svg` (JSON thường, 1.898 element) |
| Phần CP | `cp-erd-all-services` (T36), CP `main` `8eda0d3` |
| Phần PP | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw\|ERD all services v0.2.1]], PP `main` `bb86693` (sau D18-7 → D18-12) |
| Người làm | CP gộp (T05); Luong Chi Bach review phía PP (S2-04, #33); Tran Nhat Minh review trên PR #126 |
| Hạn tích hợp giao CP | 12:00 ngày 02/12/2026 (Sprint 2 Planning 30/11, [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog\|Sprint 2 Backlog]]) |
| Kết quả | CP merge 01/12, đối chiếu 02/12: đúng hạn, không có block từ CP (Forum D06) |
| Hình report | F03 `erd-squad-merged.png`, xuất từ SVG trên CP `main` `9e9d2f3` ngày 2026-12-03 |

## 2. Cách gộp

Hai file all-services được **chép**, không vẽ lại: mỗi element giữ id, chữ, style, chỉ dời vị trí. Bỏ tiêu đề, legend và bảng chung trùng; thêm một legend chung, một bản `outbox_message` / `processed_message`, một hộp "Cross-team references", khung CP (trái) và PP (phải). Không bảng nào dùng chung giữa hai team.

## 3. Tham chiếu liên team

Mọi liên kết CP ↔ PP là `RF` tới stub xám; nhãn stub ghi service sở hữu bảng thật (`ref only - PP Booking`, `CP Order`...).

| Bảng thật | Chủ | Trường contract | Được tham chiếu bởi |
|---|---|---|---|
| `provider_account` | PP Account | `providerId` | CP order, review, provider directory |
| `reservation` | PP Booking | `bookingId` | CP order, review |
| `booking_quote` | PP Booking | `quoteId` | CP `quote_snapshot` |
| `room_listing` | PP Catalogue | `roomId` | CP `quote_snapshot` |
| `customer_order` | CP Order | `orderId` | PP `reservation` |
| `customer_account` | CP Identity | `customerId` | PP `reservation_guest` |
| `review` | CP Review | `reviewId` | PP `review_snapshot` |
| `event_favorite` | CP Premium | `favoriteId` | PP `event_favorite_schedule` |

## 4. Trace test

Theo booking (B1 → B10), review (R1 → R5), event favorite (E1 → E6): 21/21 đạt; ID lưu ở cả hai bên, cùng kiểu, tên snake_case của trường contract. E6 (favorite rút trước khi publish) đóng 30/11: PP xóa dòng lịch (PQ-66), ERD không đổi.

## 5. Dữ liệu chép từ team kia

Mỗi bản sao ghi nguồn và không ghi ngược: CP giữ `quote_snapshot`, `stay_snapshot`, `city_replica`, `event_suggestion_replica`; PP giữ `reservation_guest`, membership trong `booking_quote`, `event_favorite_schedule`, bảng thống kê rating, `rating_summary_snapshot`. Bên publish là chủ dữ liệu.

## 6. Quyết định và trade-off

| Quyết định | Lợi | Giá |
|---|---|---|
| Giữ stub có tên service thay vì kéo đường sang khung bên kia | Không có đường dài 5.000 → 8.000 đơn vị cắt qua bảng; giống cách vẽ tham chiếu trong một team; thầy chỉ yêu cầu tham chiếu nhất quán (Forum D01) | Người đọc tìm bảng thật theo tên, dùng hộp cross-team làm mục lục |
| Chép hai file all-services | Một bước chép mỗi team, giữ bố cục đã review | Service đổi ERD thì phải chép lại |
| Cột PMS gắn nhãn ở file gộp | Theo thỏa thuận CP issue #6 | Theo trạng thái của PMS contract (sổ PQ đã clear 2026-12-03) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Data Model Walkthrough]]
- [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Forum D01 Interpretation]]
- [[assignment-requirements/forum-qna/discussion-06/03-interpretation|Forum D06 Interpretation]]
- [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/03-chapter-source-map|PLAN-M1-04 Chapter Source Map]]
