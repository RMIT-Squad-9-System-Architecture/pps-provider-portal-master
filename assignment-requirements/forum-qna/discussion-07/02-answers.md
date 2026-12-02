---
tags: [forum-qna, component-diagram, report, pps]
aliases: [Discussion 07 Answers]
---
# 💬 Discussion 07 — Answers

> [!abstract] Tóm tắt
> Câu trả lời nguyên văn của Dr. Tri Huynh: (1) ở Ultimo, ba điều kiện của ARCH-D02 phải là **giao tiếp trực tiếp**; service chỉ chạm partner gián tiếp thì không được chọn. **PMS** và **Storage Service nằm ngoài hạ tầng on-premise** được tính là **hệ thống ngoài**. Simplex chỉ cần 2/3 điều kiện. (2) Report M1 bao **mọi thiết kế đề xuất**, tức mọi tính năng sẽ làm ở M2.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-07/00-index|🏠 Discussion 07]] · ← Prev [[assignment-requirements/forum-qna/discussion-07/01-questions|Questions]] · Next → [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Interpretation]]

## Nội dung nguyên văn

Dear Lucie,

The 3 requirements indeed are more obvious when you tackle Ultimo-level requirements, and we require **direct communication**. For your scenario, the Payment Service indeed does not directly talk to the partner system, so that should not be selected.

For the Booking Service, I would give you two hints:

1) PMS and
2) Storage Service outside of your on-premise infrastructure are considered external services.

There are two more critical services that satisfy all 3 components, review your design again and you should see them, if your team tackles Ultimo Requirements. Otherwise, for Simplex requirements, I would expect 2 out of 3 conditions to be satisfied.

2/ The report shall **cover your proposed designs**. Note that in Milestone 1, you are planning for your implementation in Milestone 2, so there is no 'features planned for Milestone 2' ;) In other words, your designs in Milestone 1 must cover all features you will develop in Milestone 2.

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-07/01-questions|Questions]]
- [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Interpretation]]
