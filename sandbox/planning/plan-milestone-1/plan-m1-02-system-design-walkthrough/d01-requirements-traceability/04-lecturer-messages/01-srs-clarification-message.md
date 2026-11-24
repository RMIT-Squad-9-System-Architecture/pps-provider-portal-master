---
id: PLAN-M1-02
design: D01
tags: [planning, milestone-1, lecturer-questions, pps]
aliases: [D01 SRS Clarification Message, Tin nhắn hỏi giảng viên về PP SRS]
status: Sent
created: 2026-11-24
---
# ✉️ Tin nhắn hỏi giảng viên về các điểm bất thường của PP SRS

> [!abstract] Tóm tắt
> **Một** tin nhắn duy nhất (tiếng Anh) gộp các câu hỏi về điểm bất thường của PP SRS. Câu hỏi được thêm **từng câu một** sau khi người dùng đọc và đồng ý với phân tích tương ứng trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling|note 02]]. Hiện có: **Q-01** (A04 - điều kiện của PP-PMS-S02), **Q-03** (A09 - escrow có thay hẳn direct payment không). 📤 Đã đăng Canvas 2026-11-24; **bản đã đăng là [[assignment-requirements/forum-qna/discussion-03/01-questions|Forum D03 Questions]]**, khác §3 ở đoạn escrow (bản đăng không nhắc CL-01). Q-02, Q-04 đăng riêng ở [[assignment-requirements/forum-qna/discussion-04/01-questions|Forum D04]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/04-lecturer-messages/00-index|Lecturer Messages]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling|Xử lý điểm bất thường SRS]]

## 1. Thông tin gửi

| Hạng mục | Nội dung |
|---|---|
| Kênh đề xuất | Reply vào thread forum **Discussion 02** (giảng viên mời: *"feel free to reply to this conversation, but ideally not close to the deadline"*); hoặc email nếu team chọn |
| Task trên board | S1-24 [#71](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/issues/71) - owner Luong Chi Bach, reviewer Tran Dinh Hai, hạn 26/11 |
| Người gửi | Luong Chi Bach |
| Ngày gửi | 2026-11-24 01:13 (theo ghi nhận của CP, thread 5 Project Discussion) |

## 2. Các câu hỏi đã đưa vào tin nhắn

> [!info] Trạng thái theo dõi tập trung
> Trạng thái chính thức của các mục ở đây nằm ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions|Pending Questions - Hỏi giảng viên]] (Q-01 → PQ-01, Q-02 → PQ-02, Q-03 → PQ-03, Q-04 → PQ-04, người gửi / ngày → PQ-05); note này giữ phân tích chi tiết. Khi chốt, cập nhật file tổng trước.

| Câu | Điểm bất thường | Requirement | Đã người dùng duyệt? | Ảnh hưởng nếu trả lời khác giả định |
|---|---|---|---|---|
| Q-01 | A04 | PP-PMS-S01, PP-PMS-S02 | ✅ (2026-11-24) | D04, D06, D11, PMS contract với squad partner (S1-16) |
| Q-03 | A09 | PP-MONEY-M01, M02, M03, U01 | ✅ (2026-11-24) - rủi ro thấp, hỏi để chắc chắn. **[[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement\|CL-01]] đã trả lời phần "optional"** (escrow là bonus); đoạn 2 của câu 2 đã sửa theo CL-01 - **cần người dùng đọc lại** | D04, D10, API contract (`payoutReceiver`); khối lượng code M2 |

Q-02 (A08), Q-04 (A10) đã tách sang [[assignment-requirements/forum-qna/discussion-04/00-index|Forum D04]] (đã đăng 2026-11-25). Đã bỏ: Q-05 (A12), Q-06 (A13) - nhóm tự chốt ngày 2026-11-24. Số thứ tự trong tin nhắn (1, 2, ...) theo thứ tự thêm vào, không theo mã Q-NN.

## 3. Nội dung tin nhắn (bản nháp trước khi đăng)

```text
Dear Dr. Tri Huynh,

Our team (Provider Portal, Squad 9) would like to clarify some points in the Provider Portal SRS.

1. PP-PMS-S02 - which subscription controls cross-platform access?

The introduction of section 2.9 says: "Each subscribing accommodation provider pays 200 USD per year to access customer and room data from any partnered platform. This is distinct from customer Premium membership."

However, PP-PMS-S02 says: "Permit the agreed cross-platform customer/room operations only while the premium membership is active."

Does "premium membership" in PP-PMS-S02 refer to the provider's annual PMS subscription (200 USD/year), rather than the customer's Premium membership in the Customer Portal?

Our current understanding: cross-platform operations on a provider's rooms (for example, publishing them to the PMS so customers of the partner squad can see and book them) are allowed only while that provider's PMS subscription is active. When the subscription expires, the Provider Portal stops sharing those rooms through the PMS. Whether the booking customer has Premium membership does not affect this access.

2. PP-MONEY-U01 - does escrow fully replace the Medium direct payment?

Section 2.6.3 says: "Ultimo requires booking-service redundancy and Escrow payment." PP-MONEY-U01 also says escrow "replaces Medium direct payments and separate return payouts for bookings using escrow". Your recent announcement also converted escrow payment (PP-MONEY-U01) into a bonus feature, and we plan to implement it.

We plan to implement the escrow flow (authorize, capture, release/transfer, payout, refund) for all bookings. In this case, do we only need to design and demonstrate the escrow flow, without also implementing the Medium direct payment and separate provider payout (PP-MONEY-M01, PP-MONEY-M02)? Our understanding is yes, based on the Common Requirements rule: "Where a higher tier replaces an implementation, demonstrate the replacement rather than both versions."

Could you please confirm whether our understanding of these points is correct?

Kind regards,
[CẦN ĐIỀN: tên người gửi] - Provider Portal team, Squad 9
```

## 4. Xử lý khi có trả lời

| Câu | Nếu trả lời đúng giả định | Nếu trả lời khác |
|---|---|---|
| Q-01 | Giữ thiết kế: kiểm tra `PmsSubscription` ở PMS Integration Service; đổi A04 sang đã chốt | Là Premium của khách → sửa note 01, 02, 03 của D01; luồng PMS lấy membership từ CP; báo team CP và squad partner sửa PMS contract. Cần cả hai → kiểm tra cả hai điều kiện |
| Q-03 | Giữ thiết kế chỉ escrow; PP-MONEY-M01, M02 giữ 🔁; report ghi "thay bằng escrow" kèm mã `CL-NN` | Phải có cả direct payment → đổi M01, M02 sang ✅ trong D01; data model thêm `paymentMode`; D10 thêm nhánh direct; thỏa thuận lại với CP (xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/terms/01-escrow-vs-direct-payment#8. Làm cả hai được không?\|Terms §8]]) |

Sau khi có trả lời: ghi nguyên văn vào `assignment-requirements/forum-qna/` hoặc `clarifications/` (AGENTS §3d.4, §3e.3) và cập nhật bảng §2.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling|D01 - Xử lý điểm bất thường SRS]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi#2.9. Gói PMS trả phí của provider và truy cập liên nền tảng|PP SRS 2.9 (VI)]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
