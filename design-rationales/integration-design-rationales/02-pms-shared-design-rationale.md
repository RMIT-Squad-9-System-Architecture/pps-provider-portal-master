---
tags: [design-rationale, integration, pms, kafka, milestone-1, pps]
aliases: [PMS Shared Design Rationale, Rationale PMS, Rationale PQ-31 PQ-36]
status: proposed
created: 2026-11-25
---
# 🌐 PMS dùng chung - Design Rationale

> [!abstract] Tóm tắt
> Đề xuất của **PP Squad 9** cho PMS dùng chung: Squad 9 host Máy 5, PMS là modular monolith, 4 module chia cho 4 team, Kafka qua broker của từng squad với topic `pms.*`, chia sẻ dữ liệu tối thiểu, CP trả lời rating trực tiếp. **PP đã chốt đề xuất 2026-11-25; chưa được CP và Squad 10 xác nhận**, nên chưa được ghi "Đã chốt" trong repo PMS.

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/integration-design-rationales/00-index|Integration Rationale Index]] · ← Prev [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Quyết định đề xuất]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Topic đề xuất]] |
| 5 | [[#5. Trade-off và rủi ro]] |
| 6 | [[#6. Trạng thái và việc còn mở]] |

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Yêu cầu | BE-U09, PP-PMS-S01, PP-PMS-S02, INT-U01 → INT-U03, DEP-U05; PP SRS §1 ("ratings and reviews available across the partnered platforms"), §2.9 |
| Forum | [[assignment-requirements/forum-qna/discussion-02/03-interpretation\|Forum D02]] §1b: cả 4 team phải góp và kết nối; PP publish phòng; được dùng mock khi squad đối tác trễ; PMS contract là bằng chứng ở M1 |
| Đã chốt trước | Phòng: PMS giữ bản sao; booking: PMS chuyển về PP sở hữu phòng (PQ-12, CP K37). Booking của squad đối tác: `PARTNER_COLLECTED` (PQ-13). PMS Integration thu phí gói (PQ-17) |
| Nguồn quyết định | [[meeting-minutes/sprint-1-22-11-2026/02-2026-11-24-daily-stand-up\|Stand-up 24/11]] quyết định #1 (PP tự design PMS rồi handoff) và #5; trao đổi từng câu ngày 2026-11-25 |

## 2. Quyết định đề xuất

| # | Quyết định | PQ |
|---|---|---|
| PM1 | **Squad 9 host Máy 5** (PMS + database của PMS) | PQ-31 |
| PM2 | PMS là **modular monolith** + 1 PostgreSQL | PQ-31 |
| PM3 | Mỗi team một module: PP Squad 9 = **Booking Relay** · CP Squad 9 = **Listing Search** · PP Squad 10 = **Listing Publication** · CP Squad 10 = **Rating Sharing** | PQ-31 |
| PM4 | PMS **nối vào broker Kafka của từng squad**; topic `pms.<domain>.<action>.request/.response`; dùng lại envelope của contract, thêm `squadCode`, giữ nguyên `correlationId` qua hai chặng | PQ-32 |
| PM5 | Chặng trong PMS → PP chờ 3 s, gửi lại 1 lần sau 1 s (tổng 7 s) để kịp mốc 10 s của CP; hết lần thử vào `<topic>.dlt`. Lễ tân duyệt **không** nằm trong mốc này, kết quả gửi qua outcome | PQ-32 |
| PM6 | Phòng: chỉ gửi **thông tin tĩnh** (ID, tên, loại, mô tả, thành phố, địa chỉ, ảnh công khai, tiện nghi, giá gốc USD, tổng số phòng, `squadCode`, `listingVersion`). Còn phòng hay không hỏi PP lúc báo giá. Không gửi email/phone đăng nhập, tài khoản PayPal, giảm giá Premium | PQ-33 |
| PM7 | Khách: chỉ họ tên, email, phone, nước, số khách, ngày ở (đúng contract 0.2.1) | PQ-33 |
| PM8 | Rating và review: **CP trả lời PMS trực tiếp**, PP không chuyển tiếp nữa; PMS giữ bản sao gần nhất. Chiều ngược lại PMS gửi tóm tắt về `partner_rating_snapshot` (D03 R15) | PQ-33 |
| PM9 | PP mỗi squad tự thu 200 USD của provider mình | PQ-34 |
| PM10 | Hết hạn: kiểm `valid_to` ở **mọi** thao tác liên nền tảng + job **mỗi phút** gỡ phòng | PQ-34 |
| PM11 | Gói hết hạn: chặn booking **mới**; booking đang chờ và đã duyệt xử lý tiếp tới khi xong. Quyền lợi xét lúc tạo booking | PQ-34 |
| PM12 | `cityCode` theo `^[A-Z]{2}-[A-Z]{3}$` cho cả hai squad (ví dụ `KR-SEL`, `JP-TYO`), luôn gửi cả `name`, `countryCode`, `timeZone` | PQ-36 |
| PM13 | Chiều ngược: khách CP đặt phòng Squad 10 thì **CP thu và hoàn tiền**, không escrow phía Squad 10 (đối xứng PQ-13). CP chốt ở T64 | PQ-41 |

```mermaid
flowchart LR
    subgraph S9["Squad 9 (VN, TH)"]
        CP9["CP Squad 9"]
        PP9["PP Squad 9"]
        K9[("Kafka Squad 9")]
    end
    subgraph M5["Máy 5 - Squad 9 host"]
        PMS["PMS modular monolith<br/>Publication · Search · Booking Relay · Rating"]
        DB[("PMS DB")]
        PMS --- DB
    end
    subgraph S10["Squad 10 (KR, JP)"]
        CP10["CP Squad 10"]
        PP10["PP Squad 10"]
        K10[("Kafka Squad 10")]
    end
    CP9 <--> K9
    PP9 <--> K9
    K9 <--> PMS
    PMS <--> K10
    CP10 <--> K10
    PP10 <--> K10
    style PMS fill:#7D3C98,stroke:#4A235A,color:#ffffff
    style S9 fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style S10 fill:#ffffff,stroke:#e67e22,color:#1a1a1a
    style M5 fill:#ffffff,stroke:#7D3C98,color:#1a1a1a
```

## 3. Lựa chọn thay thế đã cân nhắc

| Điểm | Phương án loại | Vì sao |
|---|---|---|
| Host | Squad 10 host · mỗi squad một bản | Phụ thuộc Squad 10 để demo · trái DEP-U05 (phải dùng chung một máy) |
| Kiến trúc | Nhiều microservice · chỉ Kafka topic | Nặng cho một máy và 4 team · không có nơi giữ bản sao phòng (PQ-12) |
| Chia module | Squad 9 làm hết · PP Squad 9 làm 3 module lõi · đổi để Squad 9 giữ Publication | Trái "all 4 teams contribute" · dồn việc vào PP · người dùng chọn giữ bảng gốc |
| Broker | Dùng broker Squad 9 · broker riêng ở Máy 5 | Mở broker cho squad ngoài, Máy 4 chết mất cả hai · PP và CP phải nối 2 broker |
| Topic | Dùng lại `rs.*` · một topic nhiều loại | Lẫn trong và ngoài squad · khó phân quyền, yếu với INT-U02 |
| Gửi lại | 10 s + 2/4/8 s cho cả hai chặng · không gửi lại | Chặng ngoài hết giờ khi chặng trong còn chạy · trái INT-U03 |
| Dữ liệu phòng | Gửi số phòng trống từng đêm · gửi toàn bộ | Nhiều message mà vẫn trễ · lộ dữ liệu nội bộ |
| Dữ liệu khách | Chỉ tên + mã · thêm passport, ngày sinh | Lễ tân không liên lạc được · trái contract 0.2.1 |
| Rating | PP gửi kèm (contract 0.2.1) · trộn hai nguồn | PP chuyển dữ liệu không thuộc mình, không có review · hai nguồn dễ lệch |
| Booking khi hết hạn | Hủy hết · hủy booking đang chờ | Khách mất phòng dù không có lỗi |
| Thanh toán chiều CP → Squad 10 | Squad 10 thu · chia đôi | Khách phải trả qua cổng của squad khác · phải đối soát liên squad |
| `cityCode` | Chuỗi tự do · ISO 3166-2 | PMS không kiểm tra được · phải đổi 12 mã đã chốt (CP K50) |

## 4. Topic đề xuất

| Chiều | Topic | Kiểu |
|---|---|---|
| PP → PMS | `pms.listing.publish`, `pms.listing.withdraw` | request/response |
| PMS → PP | `pms.reservation.quote`, `pms.reservation.create`, `pms.reservation.cancel` | request/response |
| PP → PMS | `pms.reservation.outcome` | một chiều |
| PMS → PP | `pms.rating.snapshot` | một chiều |
| CP → PMS | `pms.listing.search`, `pms.booking.quote`, `pms.booking.create`, `pms.booking.cancel` | request/response |
| PMS → CP | `pms.booking.outcome` | một chiều |
| PMS → CP | `pms.rating.summaries`, `pms.rating.reviews` | request/response |

Dòng của CP chỉ là gợi ý; CP viết ở T65, T66. Idempotency: `correlationId` cho mọi request, `orderId` và `pmsBookingId` cho booking, `listingVersion` cho phòng; outbox theo SM-18.

## 5. Trade-off và rủi ro

| Rủi ro | Giảm thiểu |
|---|---|
| Squad 10 trễ thì thiếu module Publication và Rating (PM3) | Mock application cho Squad 10 (Forum D02); mock phải gồm cả phần Publication |
| PMS phải cấu hình 2 broker; Máy 5 phải tới được Kafka của cả hai squad | Phần phức tạp nằm trong PMS, 4 team chỉ nối 1 broker; mock cần broker thứ hai |
| Khách thấy phòng đã hết tới bước báo giá (PM6) | Chấp nhận; PP quyết định nên không bán trùng |
| CP tắt thì không có rating mới (PM8) | PMS hiển thị bản sao gần nhất. CP không đồng ý PM8 thì lùi về PP gửi kèm như contract 0.2.1 |
| PM11 là cách hiểu của nhóm, có thể bị đọc chặt hơn từ "only while ... active" | Ghi rõ vào PMS contract; nên hỏi thầy |
| Gia hạn chỉ làm được sau khi hết hạn (SM-14 T1) nên phòng bị gỡ rồi đăng lại | ✅ D18-3 (Tran Dinh Hai 2026-11-28): mua trước gói nối tiếp trong 30 ngày cuối, PP gửi lại listing với `subscriptionValidTo` mới; SM-14 sửa theo đề nghị của D18 |
| Chặng trong 3 s là con số đề xuất | Đo lại ở M2 |

## 6. Trạng thái và việc còn mở

| Hạng mục | Trạng thái |
|---|---|
| PM1 → PM13 | 🟡 PP chốt đề xuất 2026-11-25; ✅ CP (Team 18) đồng ý 2026-11-25 kèm điều kiện ở PMS plan 0.1 §5, §7 (`pms-master` PR #3); ⏳ chờ Squad 10. Tin soạn sẵn cũ ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/02-outgoing-messages-2026-11-25\|Outgoing Messages]] |
| SM-17 chưa có luồng báo giá và hủy từ PMS | D18 bổ sung |
| Rating tính theo provider nhưng `partner_rating_snapshot` gắn theo phòng (`publication_id`) | ✅ D18-2 (Tran Dinh Hai 2026-11-28): theo provider, key `providerId`; ERD 05 đã đổi ở ERD v0.2.1 (PR #102, 2026-11-29), xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft\|bản nháp PMS contract]] |
| Contract 0.2.1 dòng "CP calculates, PP relays" | Sửa qua PR #3 của contract nếu CP đồng ý PM8 |
| Squad 10 ở Hàn Quốc và Nhật Bản | Theo CP K44; nhánh ghi trong repo PMS chưa merge |
| `PARTNER_COLLECTED` trong PMS contract | ✅ D18-4 (2026-11-28): đã viết vào bản nháp phần Provider Portals của PMS contract §5.2, theo PQ-13, PQ-43 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 PMS Shared Design]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|PLAN-M1-02 - Đã chốt]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index|HO-M1-01 API Contract]]
- [[assignment-requirements/forum-qna/discussion-03/03-interpretation|Forum D03 Interpretation]]
