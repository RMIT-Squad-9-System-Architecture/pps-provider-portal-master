---
tags: [forum-qna, component-diagram, report, pps]
aliases: [Discussion 07 Questions]
---
# ❓ Discussion 07 — Questions

> [!abstract] Tóm tắt
> Câu hỏi nguyên văn của Lucie Tran (nhóm khác) gồm hai ý: (1) với ARCH-D02, service được chọn vẽ backend component diagram có được thỏa điều kiện "tương tác với partner" hoặc "tương tác với hệ thống ngoài" một cách **gián tiếp** qua service khác trên Kafka không; (2) report M1 phải bao toàn bộ hệ thống hay chỉ phần làm xong ở M1.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-07/00-index|🏠 Discussion 07]] · Next → [[assignment-requirements/forum-qna/discussion-07/02-answers|Answers]]

## Nội dung nguyên văn

Dear Dr. Tri,

We have two question related to **Component diagram** and **Scope of Report**.

### 1/ Component diagram

We are working on the BE/FE component diagrams for the Provider Portal. For the two backend component diagrams, ARCH-D02 requires each selected microservice to satisfy all three conditions:

1. its internal components communicate with each other, AND
2. it interacts with the partner subsystem (Customer Portal), AND
3. it interacts with an external system.

After reviewing our system, the two most reasonable choices are **booking-service** and **payment-service**. On closer look:

- booking-service satisfies **1 and 2** (it talks to the Customer Portal directly over Kafka), but **not 3 directly**.
- payment-service satisfies **1 and 3** (it talks to Stripe directly), but **not 2 directly**.

The missing connection does exist in each case, but only indirectly. booking-service reaches Stripe through payment-service over Kafka, and payment-service reaches the Customer Portal through booking-service over Kafka.

**Would you accept this indirect interaction (through the other service over Kafka) for conditions 2 and 3?** If not, we would like to know before the deadline so that we can change our design.

We would really appreciate a brief confirmation when you have a chance.

### 2/ Scope of report

May I ask a quick question regarding the scope of the project report due in M1? Should the report **cover the entire system**, including features planned for later milestones, **or focus only on the features and deliverables completed for M1**?

Thank you for your clarification!

Kind regards,
Lucie Tran

> [!note] Ghi chú định dạng
> Bản dán từ Canvas có dấu `**` bị lệch (đậm kéo qua nhiều dòng). Đã đóng lại thành `**Component diagram**`, `**Scope of Report**` và tách hai ý thành tiêu đề `1/`, `2/`; câu chữ giữ nguyên.

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-07/02-answers|Answers]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]] — ARCH-D02
