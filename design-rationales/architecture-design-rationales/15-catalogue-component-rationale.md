---
tags: [design-rationale, architecture, c4, component, catalogue, pps]
aliases: [Catalogue Component Rationale, Rationale 15]
status: approved
created: 2026-12-01
---
# 🧭 Rationale 15 - Catalogue là backend component diagram thứ hai

> [!abstract] Tóm tắt
> Catalogue Service là backend component diagram thứ hai của ARCH-D02, thay cho PMS Integration (D11); người dùng duyệt ngày 2026-12-02. Lý do: [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Forum D07]] yêu cầu giao tiếp trực tiếp với Customer Portal. Tran Nhat Minh yêu cầu vẽ ngày 2026-12-01. Chưa qua team review. PQ-15 đã sửa theo quyết định này.

**Điều hướng:** ⬆ [[design-rationales/architecture-design-rationales/00-index|Architecture Rationales]] · [[technical-documents/c4/10-component-catalogue-service|C4 L3 Catalogue]]

## 1. Bối cảnh

ARCH-D02 yêu cầu nộp đúng hai backend component diagram, mỗi cái có component giao tiếp nội bộ, với subsystem partner và với hệ thống ngoài. PQ-15 chọn PMS Integration và loại Catalogue vì Catalogue không gọi hệ thống ngoài. Forum D07 đổi cả hai căn cứ: partner là Customer Portal và phải giao tiếp trực tiếp; storage ngoài on-premise được tính là hệ thống ngoài.

## 2. Đề xuất

Booking (D10) và Catalogue là hai sơ đồ nộp. D11 giữ trong repository làm tài liệu thiết kế, không nộp trong report vì ARCH-D02 yêu cầu đúng hai.

## 3. Lựa chọn khác

| Lựa chọn | Vì sao không chọn |
|---|---|
| Giữ PMS Integration | Không có đường trực tiếp tới CP |
| Search | Có Kafka với CP nhưng không gọi hệ thống ngoài; Elasticsearch chạy trên máy của nhóm |
| Rating, Event Notification | Có Kafka với CP nhưng không có hệ thống ngoài |
| Chuyển Elasticsearch ra dịch vụ thuê ngoài để Search đạt | Đổi D05, D15 và chi phí deploy sát hạn nộp |

## 4. Đánh đổi và rủi ro

Liên hệ của Catalogue với CP chỉ là một API lấy danh sách city và đi qua API Gateway. Giảng viên đã xác nhận (2026-12-02, [[assignment-requirements/forum-qna/discussion-10/03-interpretation|Forum D10]]) rằng Gateway chỉ forward request nên lời gọi này vẫn là giao tiếp trực tiếp với CP; Kafka request/response giữa CP và Catalogue cũng thỏa yêu cầu. Vì vậy không cần phương án dự phòng qua Kafka và không phải sửa contract với CP. Rủi ro còn lại là Gateway bị thêm service nghiệp vụ trung gian, điều thiết kế hiện tại không làm.

Trong sơ đồ, Room Image Controller tách khỏi Room Controller để tải ảnh là một cột riêng, đi tới Image Processor và R2 mà không cắt các luồng khác.

## 5. Tác động quality attributes

Không đổi container, giao thức hay dữ liệu; chỉ đổi service được phóng to để giải trình. Maintainability: năm cột tính năng cho thấy ranh giới trách nhiệm. Resilience: sơ đồ làm lộ Catalogue một instance và lời gọi R2 chưa có breaker riêng.

## 6. Trạng thái duyệt

✅ Người dùng duyệt 2026-12-02: D20 thay D11 làm backend component diagram thứ hai, PQ-15 sửa theo. Các phần từng ghi 📝 trong D20 (outbox, giao thức Kafka, endpoint và tên component ảnh) cũng được duyệt cùng ngày; chúng dựa trên D05, D06 (PQ-48, PQ-52, team PP duyệt 2026-11-30) và đề xuất của D19 (PQ-68 vẫn mở trong sổ PQ), nên D20 sửa theo khi PQ-68 đổi. Chưa qua team PP review. Giả định về Gateway đã được giảng viên xác nhận ([[assignment-requirements/forum-qna/discussion-10/03-interpretation|Forum D10]]).

## 🔗 Liên kết kiến thức
- [[technical-documents/c4/10-component-catalogue-service|C4 L3 Catalogue]]
- [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale|Rationale 12 (D11)]]
- [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Forum D07]]
