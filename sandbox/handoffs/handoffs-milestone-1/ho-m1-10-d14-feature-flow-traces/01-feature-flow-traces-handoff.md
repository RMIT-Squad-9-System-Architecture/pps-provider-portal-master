---
id: HO-M1-10
design: D14
tags: [handoff, milestone-1, c4, sequence, pps]
aliases: [HO-M1-10 D14, D14 Feature Flow Traces Handoff]
updated: 2026-11-27
---
# HO-M1-10 - Bàn giao D14 Feature Flow Traces

> [!abstract] Tóm tắt
> D14 bàn giao sáu sequence để giải thích luồng của Provider Portal. D17 lấy S1 làm bằng chứng chính cho M1-P02, D15 dùng S3/S4 và tình huống mất Máy 6 để chuẩn bị số đo, D18 đối chiếu S5/S6 với contract PMS. Các bước còn chờ quyết định giữ mã PQ của nguồn.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/00-index|HO-M1-10]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/status-tracking|Status Tracking]]

## 1. D17 lấy bằng chứng theo luồng

| Luồng | Quality attribute | Vết truy dùng trong report hoặc vấn đáp | Cách kiểm chứng ở M2 |
|---|---|---|---|
| S1 | Correctness, resilience, interoperability | Bước 1–5 ghi giữ phòng và escrow 🎁. Bước 6–12 phân biệt đã có kết quả với `504 OUTCOME_UNKNOWN`. Bước 13–14 giải thích release ngày check-in | Gửi lại cùng khóa, gây trễ phản hồi sau khi duyệt rồi đọc trạng thái. Kiểm số lần ghi giữ phòng, giao dịch release và `PayPal-Request-Id`. |
| S2 | Security, availability | Bước 1–4 cho thấy chuyển Account instance và nơi giữ token. Bước 8–14 minh họa thu hồi và fail-closed E1 ✅ | Dùng một phiên thử nghiệm đã logout, kiểm kết quả 401. Mô phỏng kho thu hồi gián đoạn và kiểm kết quả 503. Dùng bảng thông điệp để biết nguồn chốt của từng bước (E1/E2 và PQ-61). |
| S3 | Resilience, scalability | Bước 1–4 theo cửa FE, bước 5–12 theo cửa CP qua Kafka và xử lý gửi lại | Đo hai cửa riêng. Kiểm một booking theo cùng `orderId` và trạng thái/version ổn định khi thao tác duyệt được đọc lại. |
| S4 | Resilience, performance | Bước 1–7 cho thấy cache và ES. Bước 8–14 phân biệt chuyển tạm qua breaker, chuyển lâu theo cờ `SLOW` và trở lại ES | Đo latency, lỗi, độ đúng và CPU ở cả ES và B1. Trích CL-02 cho quyền chọn ES và ghi ngưỡng chuyển là đã duyệt (PQ-62, 2026-11-30; số đo ở GĐ2). |
| S5 | Interoperability, correctness | Bước 1–6 tra khóa PMS và điều kiện gói/phòng trước khi chuyển tiếp. Bước 7–14 có hai kết quả theo deadline | Dùng cùng định danh PMS khi gửi lại và kiểm một booking `PARTNER_COLLECTED`. Kiểm phản hồi xảy ra sau commit và giữ correlation của chặng ngoài. |
| S6 | Interoperability, maintainability, resilience | Bước 1–7 cho thấy version, kiểm gói và outbox. Bước 8–12 cho thấy `PUBLISHED` hoặc `FAILED` | Cho PMS nhận, từ chối và hết thời gian chờ. Kiểm giao dịch ghi trạng thái cùng outbox, `pms_listing_id` khi thành công và khả năng thử lại. |

Khi đưa hình vào report, dùng SVG từ mục Output và ghi số bước trong explanatory note. Trade-off cho maintainability, extensibility, resilience, scalability, security và performance có ở [[design-rationales/architecture-design-rationales/10-feature-flow-traces-rationale#5. Trade-off theo quality attribute|Rationale 10 §5]]. Các kết quả đo do M2 xác nhận.

## 2. D15 chuẩn bị số đo và phục hồi

| Tình huống | Việc cần đo hoặc diễn tập | Căn cứ |
|---|---|---|
| S3, cửa FE | Tắt process rồi lặp lại với VM không phản hồi, đo riêng thời gian lỗi kết nối và thời gian hoàn tất qua `booking-2`. D07 dự kiến connect timeout tối đa 500 ms mỗi lần chọn trúng VM chết. Ghi rõ kết quả retry an toàn và `504 OUTCOME_UNKNOWN`. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#8. Booking failover\|D07 §8]], ✅ PQ-61 |
| S3, cửa Kafka | Đo mất heartbeat, gán lại partition và phát lại dữ liệu chưa commit. D07 dự kiến `session.timeout` tối đa 10 s cộng rebalance. Chạy ca shutdown có chủ đích và ca mất VM, kiểm cùng `orderId` chỉ tạo một booking. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#6. Failover hai cửa vào\|D10 §6]], 📝 PQ-52, PQ-53 · ✅ PQ-61 |
| S4, Elasticsearch và B1 | Đo trên cả mẫu Latin/Thái và theo loại truy vấn. Rà ngưỡng đề xuất gồm chậm quá 200 ms, breaker mở 30 s, 5 lần thử, `SLOW` khi mở 3 lần/10 phút và phục hồi sau ít nhất 15 phút với 20 phép thử liên tiếp dưới 100 ms, khi không shard nào có `STALE`. Ghi CPU Máy 6, p95, số lỗi và tính nhất quán giữa các trang. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.8. Ngưỡng chuyển ES → B1\|D05 §7.8]], 📝 PQ-62, đo ở GĐ2 |
| Mất Máy 6 | Kiểm Gateway trả lỗi có kiểm soát và cả B1 cũng mất. Diễn tập khởi động lại với volume còn tồn tại, sau đó diễn tập restore từ backup riêng bên ngoài Máy 6. Xác định RPO/RTO từ thực nghiệm và rà generation, directory cùng kết quả Booking/PayPal/CP/PMS trước khi chuyển lại. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|Walkthrough §7]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#9. Sẵn sàng và bền dữ liệu\|D05 §9]], PQ-50/PQ-52 |

B1 xử lý tình huống Elasticsearch lỗi hoặc chậm trong khi PostgreSQL còn phục vụ. Bố trí đã chốt đặt PostgreSQL, Redis và Elasticsearch cùng Máy 6 (PQ-119), nên cần đo ngân sách tổng của máy và khả năng phục hồi khi máy mất.

## 3. D18 rà lại S5 và S6

| Luồng | Việc cần đối chiếu với CP và Squad 10 | Nguồn |
|---|---|---|
| S5, create | Topic/schema chặng ngoài, `pmsBookingId`, nguồn thu tiền, deadline và resend. Kiểm quan hệ giữa retryable reply, phản hồi sau commit, commit muộn và cách đối soát/bù trừ (PQ-55: CP đồng ý 2026-11-28, chờ Squad 10; D11 §5). Chặng nội bộ hiện truy vết qua `pp.pms.booking-create.request`. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough#4. Create từ PMS\|D11 §4]], PQ-42/48/52/53/55 |
| S6, publish | Rà static snapshot, version, khóa định tuyến, ACL và quota, topic phản hồi, cách ghi `FAILED` và thử lại. Chốt nguồn listing khi gói kích hoạt Khóa rating snapshot đã chốt theo provider (D18-2). | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough#2. Publish, cập nhật và gỡ phòng\|D11 §2]], PQ-42/52/53/64/65 |

Forum D02 yêu cầu PP publish phòng và hai squad kết nối. Nếu partner trễ, Forum D02 cho phép mock app để chứng minh gửi/nhận. D18 cập nhật nguồn contract và note 09 sau khi có quyết định với partner.

## 4. S2-08 và các quyết định còn chờ

S2-08 dùng tên component và mũi tên gọi ngược từ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/01-headless-components-walkthrough|D13]]. S1/S2 minh họa đầu vào frontend qua Page → gói → HttpUtil để đối chiếu bối cảnh. Số 07 dành cho sơ đồ headless chính thức theo D13 và [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/00-index|HO-M1-06]].

Sổ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]] giữ PQ-42/48/52/53/55/62/64/65 còn mở. PQ-57 (`503` cho PP-API-01, CP K74), PQ-58, PQ-59, PQ-61 đã chốt ngày 2026-11-28. S2 còn có hai hành vi riêng ở E1 ✅ là trả 401 khi token đã thu hồi và 503 khi kho thu hồi gián đoạn. PQ-58/59 chốt tổ chức và hành vi frontend, PQ-60 chốt API frontend.

## 📦 Output

- [[technical-documents/c4/00-index|C4 Architecture]] · [[technical-documents/c4/09-sequence-feature-flows|Đặc tả 09]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/00-index|D14 Index]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough|D14 Walkthrough]]
- [[design-rationales/architecture-design-rationales/00-index|Architecture Design Rationales]] · [[design-rationales/architecture-design-rationales/10-feature-flow-traces-rationale|Rationale 10]]

| Luồng | Bản Excalidraw | Bản dùng cho report |
|---|---|---|
| S1 | [[technical-documents/c4/09-1-sequence-booking-approval-escrow.excalidraw\|09-1]] | [SVG 09-1](../../../../technical-documents/c4/09-1-sequence-booking-approval-escrow.excalidraw.svg) |
| S2 | [[technical-documents/c4/09-2-sequence-login-refresh-logout.excalidraw\|09-2]] | [SVG 09-2](../../../../technical-documents/c4/09-2-sequence-login-refresh-logout.excalidraw.svg) |
| S3 | [[technical-documents/c4/09-3-sequence-booking-failover.excalidraw\|09-3]] | [SVG 09-3](../../../../technical-documents/c4/09-3-sequence-booking-failover.excalidraw.svg) |
| S4 | [[technical-documents/c4/09-4-sequence-search-es-fallback.excalidraw\|09-4]] | [SVG 09-4](../../../../technical-documents/c4/09-4-sequence-search-es-fallback.excalidraw.svg) |
| S5 | [[technical-documents/c4/09-5-sequence-pms-create.excalidraw\|09-5]] | [SVG 09-5](../../../../technical-documents/c4/09-5-sequence-pms-create.excalidraw.svg) |
| S6 | [[technical-documents/c4/09-6-sequence-pms-publish.excalidraw\|09-6]] | [SVG 09-6](../../../../technical-documents/c4/09-6-sequence-pms-publish.excalidraw.svg) |

## 🔗 Liên kết kiến thức

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/00-index|D17 - Quality Attribute Justification]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index|D15 - Deployment View]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 - PMS Shared Design]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-07-d10-booking-component/00-index|HO-M1-07 - Booking Service]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/00-index|HO-M1-09 - PMS Integration]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02]]
- [[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts|CL-02]]
