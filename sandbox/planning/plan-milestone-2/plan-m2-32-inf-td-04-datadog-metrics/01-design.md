---
id: PLAN-M2-32
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Done
created: 2026-12-27
updated: 2027-01-02
---

# 🧩 PLAN-M2-32 - INF-TD-04 - Design

> [!abstract] TL;DR
> Datadog mới biết máy và container còn khỏe, chưa biết hệ thống phục vụ khách nhanh hay chậm. Task này đưa thêm 3 số đo lên dashboard: tốc độ Search, tin Kafka chờ xử lý, tin chờ gửi.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/00-index|PLAN-M2-32]]

## 1. Ba số đo trả lời câu hỏi gì

| Số đo | Câu hỏi | Số tăng nghĩa là |
|---|---|---|
| Thời gian Search trả lời (p95) | 95 trên 100 lần tìm xong trong bao lâu? | Khách phải chờ lâu |
| Tin Kafka chờ xử lý (consumer lag) | Service nào đang đọc không kịp? | Service chậm, treo hoặc bị từ chối quyền |
| Tuổi của tin chờ gửi lâu nhất (outbox) | Có tin nào ghi rồi mà chưa gửi được? | Kafka hoặc job gửi tin đang hỏng |

Hai số sau bổ sung cho nhau, vì chúng nằm ở hai đầu của cùng một đường:

![[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/01-design-1-two-queues.excalidraw.png]]

*Tin kẹt ở bên gửi hay bên nhận. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/01-design-1-two-queues.excalidraw|mở bản Excalidraw]]*

## 2. Số đo đi lên Datadog bằng đường nào

![[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/01-design-2-metric-paths.excalidraw.png]]

*Mỗi số đo đi một đường riêng. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/01-design-2-metric-paths.excalidraw|mở bản Excalidraw]]*

## 3. Hiện trạng và việc phải làm

| # | Việc | Hiện trạng |
|---|---|---|
| 1 | Search xuất số đo: thêm thư viện gửi StatsD, đo thời gian xử lý | Search mới có `actuator`, chưa gửi số đo nào |
| 2 | Mở agent Máy 1, 2 nhận số đo từ container khác | Agent đang chạy, chưa mở cổng 8125 |
| 3 | Agent Máy 4 đọc số tin chờ của Kafka | Tài khoản `pp-monitor` đã tạo 31/12, có quyền xem mọi group |
| 4 | Agent Máy 6 đọc tuổi tin chờ gửi từ 12 database (PQ-3201) | Tài khoản chỉ đọc `pp_readonly` đã có |
| 5 | Thêm 3 biểu đồ vào dashboard của PPS | Dashboard hạ tầng đã có |

Search nhận yêu cầu của CP qua Kafka, không qua HTTP. Vì vậy phải đo **thời gian xử lý một yêu cầu Kafka**; chỉ bật số đo HTTP có sẵn thì biểu đồ sẽ trống.

## 4. Rủi ro và cách quay lại

> [!warning] Máy 4 dùng chung với CP
> Kafka bị giới hạn 1 GiB bộ nhớ và đang dùng khoảng 725 MB. Ngày 31/12 Kafka đã tự khởi động lại khi chạy nhiều công cụ cùng lúc trong container. Agent phải đọc từ bên ngoài, không chạy lệnh trong container Kafka. Báo CP trước khi bật.

| Rủi ro | Cách tránh | Quay lại |
|---|---|---|
| Quá nhiều số đo riêng, vượt mức của gói | Chỉ gửi 3 số đo, không gắn mã booking hay mã phòng vào nhãn | Tắt biến gửi số đo, xem [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/04-rollback\|Rollback]] |
| Agent hỏng làm chậm service | Gửi UDP nên service không chờ trả lời | Như trên |
| Mật khẩu `pp-monitor` lộ | Chỉ nằm ở env pool và cấu hình trên Máy 4 | Đổi mật khẩu |

## 5. Xong khi

- [x] Dashboard hiện đủ 3 số đo bằng dữ liệu thật
- ~~Dừng một service đọc tin trên laptop để xem số tin chờ tăng~~ Bỏ theo quyết định của Luong Chi Bach 02/01
- ~~Đo p95, p99 bằng 1.000 lần tìm trước và sau S6-06~~ Bỏ theo quyết định của Luong Chi Bach 02/01. Report dùng số thật trên dashboard

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/00-index|Rollout]]: 6 bước làm · [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/04-pending-questions/01-open-questions|Câu hỏi mở]]
- [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09 Giám sát]] · [[sandbox/planning/plan-milestone-2/plan-m2-33-inf-td-05-datadog-plan/00-index|PLAN-M2-33 Gói Datadog]]
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/00-index|PLAN-M2-30 Quyền Kafka]]: tài khoản `pp-monitor`
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]] §1 · [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/00-index|PLAN-M2-48 Search]]
