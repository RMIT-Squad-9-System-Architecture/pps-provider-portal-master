---
tags: [design-rationale, architecture, observability, gcp, pps]
aliases: [GCP Observability Rationale, Rationale 09]
status: approved
decided: 2026-11-27
---

# GCP Observability Rationale

> [!abstract] Tóm tắt
> Người dùng chọn Cloud Monitoring, Cloud Logging và Ops Agent cho Provider Portal trên GCP ngày 2026-11-27. Bỏ phương án tự vận hành Prometheus và Grafana vì các dịch vụ quản lý của GCP đáp ứng nhu cầu giám sát M2 và giảm số thành phần cần bố trí, cập nhật và khôi phục.

**Điều hướng:** ⬆ [[design-rationales/architecture-design-rationales/00-index|Architecture Design Rationales]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index|D15 Deployment View]] · [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01]]

## 1. Bối cảnh và yêu cầu

Kế hoạch M2 dùng Compute Engine trên ba tài khoản GCP. C4 Context trước đó đặt stack giám sát cùng frontend trên Máy 3, còn bảng phân bổ M2 chưa cấp tài nguyên cho stack đó. PPS cần theo dõi sức khỏe VM, độ trễ Search, tiến độ giao kết quả Booking cho CP, Kafka consumer lag, tuổi outbox và lỗi DLT của Booking/PMS.

Các yêu cầu BE-U01 → BE-U09 và DEP-U01 → DEP-U06 quy định kiến trúc, thành phần và phân bổ máy ở cấp Ultimo. Rubric M1/M2 đánh giá khả năng giải thích kiến trúc và chứng minh kết quả triển khai. Bộ yêu cầu đã rà để lại lựa chọn công cụ giám sát cho nhóm. [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements]] · [[assignment-requirements/milestone-1/01-milestone-1-overview|Rubric M1]] · [[assignment-requirements/milestone-2/01-milestone-2-overview|Rubric M2]]

## 2. Quyết định

| Thành phần | Cách dùng cho PPS |
|---|---|
| Cloud Monitoring | Dùng số đo CPU và lưu lượng mạng có sẵn từ Compute Engine. Tạo dashboard và cảnh báo từ số đo VM và số đo ứng dụng đã xuất. |
| Cloud Logging | Tra log Docker có cấu trúc bằng `X-Request-Id` cho HTTP và `correlationId` cho Kafka. Dùng sự kiện log của DLT Booking/PMS để phát cảnh báo. Thêm nguồn cảnh báo từ log thứ ba (D18-6): dòng log hỏi lại của Booking Relay trên Máy 5 có thời gian chờ quá 30 phút; alert policy ở project C do chủ tài khoản C thêm (bổ sung 2026-11-30, Tran Dinh Hai, chờ Tran Nhat Minh review). |
| Ops Agent | Chạy trong hệ điều hành của Máy 1, 2 và 6 của PP. Máy 3 dùng số đo có sẵn, bổ sung agent khi cần log frontend. Chủ Máy 4 và 5 phối hợp cấu hình máy dùng chung. |
| OpenTelemetry | Service hoặc bộ thu phát các số đo cần thiết qua OTLP. Ops Agent được cấu hình `metrics_mode: googlecloudmonitoring` để gửi số đo qua Cloud Monitoring API. |

Service xuất phân bố độ trễ của Search và thời gian giao kết quả Booking để kiểm chứng SLO. Bài kiểm thử tải cung cấp số đo đối chiếu cho Search. Consumer lag đến từ phép đo offset Kafka theo group và partition. Service sở hữu outbox cung cấp tuổi bản ghi chưa publish lâu nhất. Dùng log tương quan để lần theo luồng giữa service trong phạm vi M2. Dashboard, bộ nhận log và số đo ứng dụng được kiểm chứng theo lộ trình deploy. [Giám sát VM](https://docs.cloud.google.com/compute/docs/instances/observe-monitor-vms) · [Thu thập OTLP](https://docs.cloud.google.com/monitoring/agent/ops-agent/otlp) · [Structured logging](https://docs.cloud.google.com/logging/docs/structured-logging)

## 3. Lựa chọn đã cân nhắc

| Lựa chọn | Đánh đổi |
|---|---|
| Tự vận hành Prometheus và Grafana | Kiểm soát lưu trữ, truy vấn và dashboard. Nhóm phải cấp tài nguyên trên VM và quản lý cấu hình thu thập, phiên bản, lưu trữ, sao lưu và truy cập. Kế hoạch M2 đã cần kiểm chứng dung lượng trên các máy dùng chung. |
| Managed Service for Prometheus | Giảm phần vận hành máy chủ và phù hợp nếu cần hệ sinh thái Prometheus. PPS đã chọn API gốc của Cloud Monitoring cho số đo ứng dụng, nên thêm đường thu thập này sẽ tăng số cấu hình cần kiểm chứng. |
| Cloud Monitoring, Cloud Logging và Ops Agent | Tận dụng dữ liệu VM có sẵn và chỗ xem số đo, log, cảnh báo trên GCP. Nhóm vẫn quản lý cấu hình agent, quyền IAM, bộ nhận log và số đo ứng dụng. **Đã chọn.** |

## 4. Đánh đổi vận hành

- **Bảo trì và mở rộng.** Dùng Ops Agent trên VM cần thu thập, đồng thời giữ OpenTelemetry cho số đo ứng dụng. Dashboard, truy vấn log và cảnh báo phụ thuộc vào GCP.
- **Độ tin cậy.** Cảnh báo hỗ trợ điều tra. Service tự ra quyết định ES → B1 theo số đo và ngưỡng tại chỗ như D05 mô tả.
- **Hiệu năng và chi phí.** Đo CPU/RAM của agent trên VM đại diện, ưu tiên Máy 6. Chọn số đo và mức log cần cho vận hành. Số đo ứng dụng và log có thể phát sinh phí theo mức sử dụng. [Giá Google Cloud Observability](https://cloud.google.com/products/observability/pricing)
- **Bảo mật.** Cấp quyền ghi metric và log cho service account của VM theo tín hiệu cần gửi. Log giữ ID tương quan và mã lỗi, tránh token, thông tin thanh toán và payload nhạy cảm. Việc chia sẻ quyền xem giữa các project do chủ project xác nhận. [Quyền Ops Agent](https://docs.cloud.google.com/monitoring/agent/ops-agent/authorization)

## 5. Kiểm chứng và trạng thái

- **GĐ2:** kiểm thử cách lấy p95 Search, tuổi outbox và truy vấn log tương quan với workload sẵn có hoặc dữ liệu mẫu.
- **GĐ3 → GĐ4:** xác minh agent, CPU/RAM Máy 6, log Docker ở project đích và số đo ứng dụng trên service thật. Đối chiếu phần CPU/RAM của agent với ngân sách máy.
- **GĐ5:** kiểm chứng cảnh báo DLT, outbox và đối chiếu log bằng drill trên môi trường demo. Ngưỡng vận hành và người gỡ `MANUAL` (người vận hành) team PP duyệt 2026-11-30 (PQ-62).

Người dùng chốt công cụ trong yêu cầu cập nhật thiết kế ngày 2026-11-27. Các bước trên là tiêu chí kiểm chứng triển khai.

Ngày 2026-11-28, sau Team Meeting cùng ngày (bỏ Prometheus và Grafana khỏi design), người dùng xác nhận: bỏ Prometheus và Grafana, chuyển sang Cloud Monitoring. Vì vậy design vẫn mô tả giám sát bằng Cloud Monitoring, Cloud Logging và Ops Agent. D10, D11 và D14 đã ghi theo quyết định này ở mục "4. Giám sát" của design discussion.

## 🔗 Liên kết kiến thức

- [[technical-documents/c4/01-context-provider-portal#5.4. Observability|C4 Context §5.4]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#9.5. Ngưỡng vận hành Máy 6|D05 §9.5]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#5.5. Điều tra, phát lại và giám sát|D06 §5.5]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|Lộ trình M2]]
- [[technical-documents/devops/00-index#Cấu hình giám sát GCP|Cấu hình giám sát GCP]]
