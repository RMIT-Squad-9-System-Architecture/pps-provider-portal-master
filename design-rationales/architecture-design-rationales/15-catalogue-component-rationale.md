---
tags: [design-rationale, architecture, c4, component, catalogue, pps]
aliases: [Catalogue Component Rationale, Rationale 15]
status: proposed
created: 2026-12-01
---
# 🧭 Rationale 15 - Catalogue là backend component diagram thứ hai

> [!abstract] Tóm tắt
> **Đề xuất** vẽ Catalogue Service làm backend component diagram thứ hai của ARCH-D02 thay cho PMS Integration (D11), vì [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Forum D07]] yêu cầu giao tiếp trực tiếp với Customer Portal. Tran Nhat Minh yêu cầu vẽ ngày 2026-12-01. Chưa được team duyệt; quyết định PQ-15 chưa bị thay cho tới khi duyệt.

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

Liên hệ của Catalogue với CP chỉ là một API lấy danh sách city và đi qua API Gateway. Nếu giảng viên không coi đó là trực tiếp thì Catalogue không đạt. Phương án dự phòng, chưa quyết định: CP gọi danh sách city qua Kafka (INT-U01), cần CP đồng ý sửa contract.

Trong sơ đồ, Room Image Controller tách khỏi Room Controller để tải ảnh là một cột riêng, đi tới Image Processor và R2 mà không cắt các luồng khác.

## 5. Tác động quality attributes

Không đổi container, giao thức hay dữ liệu; chỉ đổi service được phóng to để giải trình. Maintainability: năm cột tính năng cho thấy ranh giới trách nhiệm. Resilience: sơ đồ làm lộ Catalogue một instance và lời gọi R2 chưa có breaker riêng.

## 6. Trạng thái duyệt

📝 Đề xuất, chờ team PP review. Giả định về Gateway chờ giảng viên xác nhận.

## 🔗 Liên kết kiến thức
- [[technical-documents/c4/10-component-catalogue-service|C4 L3 Catalogue]]
- [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale|Rationale 12 (D11)]]
- [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Forum D07]]
