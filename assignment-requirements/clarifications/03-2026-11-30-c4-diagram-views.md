---
id: CL-03
tags: [clarifications, assignment-requirements, c4, component-diagram, pps]
aliases: [CL-03, C4 Diagram Views, Chia view cho sơ đồ C4]
status: 🔁 Đã áp dụng
recorded: 2026-11-30
---
# 🧩 CL-03 - Chia sơ đồ C4 phức tạp thành nhiều view

> [!abstract] Tóm tắt
> Được phép chia một sơ đồ C4 phức tạp (ví dụ Component diagram của Booking Service) thành nhiều view nhỏ để nộp. Các view giữ cùng mức trừu tượng, có sơ đồ tổng quan đứng trước, chia theo khối logic và giữ nguyên tên component, ranh giới, nhãn quan hệ.

**Điều hướng:** ⬆ [[assignment-requirements/clarifications/00-index|Clarifications]] · [[AGENTS|Project Rules]]

## 1. Bối cảnh và requirement liên quan

Liên quan tới các sơ đồ C4 nộp ở Milestone 1, trước hết là Component diagram backend của Booking Service ([[technical-documents/c4/04-component-booking-service|C4 L3 Booking Service]]), sơ đồ có nhiều component và element ngoài ranh giới.

## 2. Câu hỏi (nguyên văn)

> Dear Dr Dat Trinh,
> This is Hai from the Provider Portal team of Squad 9 Hanoi. We have a short question about the diagrams.
> Some of our diagrams have become too packed to read, for example the component diagram of the Booking Service. May we break one diagram down into several smaller views (sub-diagrams)?
> We would keep one overview diagram, then add smaller views that each zoom into one part. The names and links would be the same in every view.
> Would this be acceptable for the submission?
> Thank you.

## 3. Kênh, ngày và người trao đổi

| Hạng mục | Giá trị |
|---|---|
| Người hỏi | Hai, Provider Portal team, Squad 9 Hanoi |
| Người trả lời | Dr. Dat Trinh |
| Kênh | Email |
| Ngày hỏi và ngày trả lời | 2026-11-30 |
| Ngày ghi nhận | 2026-11-30 |

## 4. Câu trả lời (nguyên văn)

> Hi Hai. Yes, breaking a complex diagram down into smaller, focused views is a great idea and completely acceptable for the submission. In the C4 model, the standard way to handle a large service like the Booking Service is to keep everything within the same abstraction level (e.g., staying at the Component level) and create multiple scoped sub-diagrams focused on specific functional areas or workflows, rather than trying to pack everything into one chart or digging unnecessarily deep into code-level details.
> To make your submission as clear and readable as possible, please keep the following points in mind:
> - Provide the overview first: Include a general overview diagram at the beginning so the reader can understand the big picture and how the major parts fit together before looking at the zoomed-in views.
> - Break down logically and cohesively: Split the sub-diagrams in an optimal way (by logical module, responsibility, or core workflow) rather than fragmenting them into too many tiny pieces.
> - Keep naming and links consistent: Ensure that component names, boundaries, and relationship labels remain identical across the overview and all sub-views so everything maps together.

## 5. Cách hiểu đã chốt

- Chia view là **được phép**, không bắt buộc. Sơ đồ còn đọc tốt thì giữ một hình.
- Mọi view nằm **cùng một level** với sơ đồ gốc. Không xuống mức code để giảm độ phức tạp.
- Đã chia thì phải đủ ba điều: sơ đồ tổng quan đặt trước các view; chia theo khối chức năng, trách nhiệm hoặc workflow chính, không chia vụn; tên component, ranh giới và nhãn quan hệ giống hệt giữa tổng quan và mọi view.
- **Giả định của nhóm:** câu trả lời không cho phép tách Container diagram thành bản frontend và bản backend. Quy tắc một Container diagram chung ở [[c4-rules/01-c4-modeling-rules|C4 Modeling Rules]] giữ nguyên, vì ví dụ giảng viên đưa là mức Component. Muốn chia Container diagram thì hỏi thêm.
- Mandatory check **L1** vẫn áp dụng: mỗi chuỗi Controller → Service → Domain Model ← Repository → database trong view phải đủ.

## 6. Tác động

| Tài liệu hoặc bước | Áp dụng |
|---|---|
| [[c4-rules/03-excalidraw-c4-drawing#5b. Chia sơ đồ phức tạp thành nhiều view (CL-03)\|Excalidraw C4 §5b]] | Thêm quy tắc chia view |
| [[technical-documents/c4/04-component-booking-service\|C4 L3 Booking Service]], [[technical-documents/c4/05-component-pms-integration-service\|C4 L3 PMS Integration Service]] | Mỗi sơ đồ chia bốn view; view là sơ đồ nộp, sơ đồ đầy đủ chuyển sang folder planning D10, D11 làm bản tham chiếu (2026-11-30) |
| [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/00-index\|PLAN-M1-04 Report]] | Nếu chia thì thêm mã hình cho từng view và đặt hình tổng quan trước |

## 🔗 Liên kết kiến thức

- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[c4-rules/00-index|C4 Rules]]
- [[technical-documents/c4/00-index|C4 Architecture]]
