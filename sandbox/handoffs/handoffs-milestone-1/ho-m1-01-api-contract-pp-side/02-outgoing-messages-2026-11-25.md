---
id: HO-M1-01
tags: [handoff, milestone-1, api-contract, pms, messages, pps]
aliases: [Outgoing Messages 2026-11-25, Tin nhắn soạn sẵn 25-11]
status: Draft
created: 2026-11-25
---
# ✉️ Tin nhắn soạn sẵn ngày 2026-11-25

> [!abstract] Tóm tắt
> Ba tin Tran Dinh Hai tự gửi: (1) comment review PR #3 của contract (PQ-09), (2) tin gửi team CP về đề xuất PMS (PQ-42, kèm PQ-40, PQ-41), (3) tin Teams nhắc giảng viên về Forum D03, D04 (S1-32). **⚪ Cả ba chưa gửi.** Gửi xong thì ghi ngày vào bảng §1.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index|HO-M1-01]] · ← Prev [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/01-api-contract-pp-side-handoff|Handoff API Contract]]

## 1. Trạng thái

| # | Tin | Gửi ở | Hạn | Trạng thái |
|---|---|---|---|---|
| 1 | Comment review PR #3 | GitHub, PR #3 của `squad-9-room-scanner-api-contract` | 26/11 22:00 (S1-15) | ⚪ Chưa gửi |
| 2 | Đề xuất PMS | Kênh liên lạc với CP | 26/11, trước T64 | ⚪ Chưa gửi |
| 3 | Nhắc giảng viên | Microsoft Teams | 25/11 09:00 (S1-32) | ⚪ Chưa gửi |

Nội dung PR #3 đã đọc ở commit `45e4faf`. Chưa đọc được comment trên PR; xem qua trước khi dán để không nhắc lại điều CP đã trả lời.

## 2. Comment review PR #3 (chọn "Request changes")

```text
Thanks for bringing everything into one PR. I read the branch at 45e4faf against the alignment of 24 Nov: X1 to X11 are all there.

Please change three things before merging:

1. README.md, Version row. It still says "0.2.0 (draft, PP side added, awaiting CP review)". Please set it to 1.0.0 and add a 1.0.0 row to the changelog, which stops at 0.2.1.

2. pp-provided/04-cross-ecosystem-pms.md, open item about the PMS copy. Both teams already hold the same position (CP K37, PP PQ-12): the PMS keeps a copy of shared rooms and answers searches, and forwards bookings to the owning PP. Please write it as the squad's position, pending Squad 10.

3. Same file, open item about payment ownership. Please record PP's position: when a partner guest books a PP room, the partner squad collects the money and the PP booking carries PARTNER_COLLECTED, with no escrow on our side (PP PQ-13). For the opposite direction PP proposes the mirror rule: CP collects and refunds. That one is for CP to decide in T64.

One question that should not block this PR: the responsibility table says "CP calculates, PP relays" for ratings on shared rooms, while the review-service container proposes answering the PMS directly. PP would prefer the direct path, because CP owns ratings and the SRS also asks for reviews. If CP agrees, please change that row here or in a follow-up. If not, PP keeps relaying the summary.
```

## 3. Tin gửi team CP

```text
Chào CP, PP vừa chốt đề xuất phía mình cho PMS và cần CP xác nhận trước T64 (26/11), rồi đưa Squad 10 giúp:

1. Squad 9 host Máy 5. PMS là modular monolith + 1 PostgreSQL, chia 4 module: PP9 Booking Relay, CP9 Listing Search, PP10 Listing Publication, CP10 Rating Sharing.
2. PMS nối vào broker Kafka của từng squad, topic pms.<domain>.<action>.request/.response. Các topic CP <-> PMS chỉ là gợi ý, CP viết ở T65, T66.
3. Phòng chỉ gửi thông tin tĩnh, khách chỉ gửi trường tối thiểu như contract 0.2.1.
4. Rating và review: PP đề xuất CP trả lời PMS trực tiếp, PP không chuyển tiếp nữa.
5. Gói 200 USD: PP mỗi squad tự thu. Hết hạn chỉ chặn booking mới.
6. cityCode theo ^[A-Z]{2}-[A-Z]{3}$ cho cả hai squad, kèm name, countryCode, timeZone.
7. Khách CP đặt phòng Squad 10: PP đề xuất CP tự thu và tự hoàn tiền, đối xứng với PARTNER_COLLECTED (O3).
8. Tên provider, branch, phòng của PP có thể là chữ Thái (UTF-8), nhờ CP và Squad 10 dùng font hiển thị được.

Chi tiết và phương án đã loại: design-rationales/integration-design-rationales/02-pms-shared-design-rationale.md trong repo master của PP.

PP cũng hỏi thêm:
- Ai làm T64, T65, T66? K38 và bảng chia việc đang ghi khác nhau.
- Khi xong T02, T09, T15 (28/11), CP gửi tên bảng thật để PP đổi stub customer, order, event_favorite. Nên tránh đặt tên bảng là "order" vì trùng từ khóa SQL.
- Hạn T05 ghép data model squad là 1/12 đúng không? PP sẽ xong ERD v03 trước khi CP ghép.
```

Mục 8 thêm ngày 2026-11-25 theo PQ-51 (Tran Nhat Minh); **chờ Tran Dinh Hai xác nhận** trước khi gửi.

## 4. Tin nhắc giảng viên

```text
Dear Dr. Tri,

This is Tran Dinh Hai from the Provider Portal team, Squad 9. We posted two threads on the Project Discussion board and would be grateful for your answers when you have time, since our Milestone 1 design depends on them:

- 24 Nov: PP-PMS-S02 (which subscription controls cross-platform access) and PP-MONEY-U01 (whether escrow fully replaces the Medium payment flow).
- 25 Nov: PP-LOGIN-M04 (Redis revocation for the JWE issued after SSO) and BE-M07/BE-M08 for a microservices backend.

One related point on PP-PMS-S02: when a provider's PMS subscription expires, we plan to block new cross-platform bookings but let bookings made before the expiry continue until they are completed or cancelled. Is this acceptable?

Until we hear from you, we are designing with the understanding written in each thread.

Kind regards,
Tran Dinh Hai
```

## 🔗 Liên kết kiến thức
- [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Shared Design Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/03-cp-team|Pending Questions - Team CP]]
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
