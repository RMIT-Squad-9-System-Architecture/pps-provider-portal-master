---
tags: [forum-qna, pms, payment, escrow, pps]
aliases: [Discussion 03 Questions]
---
# ❓ Discussion 03 — Questions

> [!abstract] Tóm tắt
> Câu hỏi nguyên văn của team Provider Portal: (1) PP-PMS-S02 - gói nào điều khiển quyền truy cập liên nền tảng; (2) PP-MONEY-U01 - escrow có thay hẳn thanh toán trực tiếp Medium không.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-03/00-index|🏠 Discussion 03]] · Next → [[assignment-requirements/forum-qna/discussion-03/03-interpretation|Interpretation]]

## Nội dung nguyên văn

Dear Dr. Tri Huynh,

Our team (Provider Portal, Squad 9) would like to clarify some points in the Provider Portal SRS.

### PP-PMS-S02 - which subscription controls cross-platform access?

The introduction of section 2.9 says: "Each subscribing accommodation provider pays 200 USD per year to access customer and room data from any partnered platform. This is distinct from customer Premium membership."

However, PP-PMS-S02 says: "Permit the agreed cross-platform customer/room operations only while the premium membership is active."

Does "premium membership" in PP-PMS-S02 refer to the provider's annual PMS subscription (200 USD/year), rather than the customer's Premium membership in the Customer Portal?

Our current understanding is that cross-platform operations on a provider's rooms (for example, publishing them to the PMS so customers of the partner squad can see and book them) are allowed only while that provider's PMS subscription is active. When the subscription expires, the Provider Portal stops sharing those rooms through the PMS. Whether the booking customer has Premium membership does not affect this access.

### PP-MONEY-U01 - does escrow fully replace the Medium direct payment?

Section 2.6.3 says: "Ultimo requires booking-service redundancy and Escrow payment." PP-MONEY-U01 also says escrow "replaces Medium direct payments and separate return payouts for bookings using escrow". However, the same requirement calls escrow an "optional flow", and the required evidence says "If escrow is implemented...".

We plan to implement the escrow flow (authorize, capture, release/transfer, payout, refund) for all bookings. In this case, do we only need to design and demonstrate the escrow flow, without also implementing the Medium direct payment and separate provider payout (PP-MONEY-M01, PP-MONEY-M02)? Our understanding is yes, based on the Common Requirements rule: "Where a higher tier replaces an implementation, demonstrate the replacement rather than both versions."

Could you please confirm whether our understanding of these points is correct?

Kind regards,
Luong Chi Bach (s4029308) - Provider Portal team, Squad 9

> [!note] Ghi chú định dạng
> Hai câu hỏi được đặt thành tiêu đề `###`; chữ giữ nguyên.

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-03/03-interpretation|Interpretation]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/04-lecturer-messages/01-srs-clarification-message|SRS Clarification Message]] — bản nháp trước khi đăng
