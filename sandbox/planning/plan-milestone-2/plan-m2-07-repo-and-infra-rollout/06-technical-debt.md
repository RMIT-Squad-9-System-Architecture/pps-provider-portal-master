---
id: PLAN-M2-07-06
tags: [planning, milestone-2, technical-debt, deployment, pps]
aliases: [Technical Debt PLAN-M2-07, Nợ kỹ thuật Rollout]
created: 2026-12-15
updated: 2026-12-31
---
# 🧾 Technical Debt - PLAN-M2-07

> [!abstract] TL;DR
> Những việc **cố ý hoãn** trong lúc Rollout để đi nhanh, kèm lý do, rủi ro nếu để lâu và lúc phải trả. Mã **TD-NN**. Trạng thái chi tiết của việc gốc vẫn ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking|Plan Status Tracking]]; trả xong thì đổi trạng thái ở cả hai nơi.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/00-index|PLAN-M2-07]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking|05 Plan Status Tracking]]

## 1. Danh sách

| ID | Nợ | Vì sao hoãn | Rủi ro nếu để lâu | Trả khi | Ai | Việc gốc | Trạng thái |
|---|---|---|---|---|---|---|---|
| TD-01 | Quyền cho Tran Nhat Minh trên Máy 5 (`shared-m5-pms`): user SSH, sudo; laptop của Minh: `.local/`, `ssh_config`, hook | Người dùng 2026-12-15: làm máy và quyền của Luong Chi Bach trước, thành viên khác sau | Minh là owner PMS (Guide S5) nhưng không tự vào Máy 5; mọi việc PMS dồn về Luong Chi Bach; Minh không tự xem log, deploy PMS khi Luong Chi Bach vắng | **Trước S5** (dựng Máy 5, deploy skeleton PMS) | Luong Chi Bach cấp quyền (user `bachluong` có sudo), anh Ngọc nếu cần | S0-2, T8 | ✅ Đã trả 2026-12-17 (S5-1) |
| TD-02 | Laptop của Tran Dinh Hai: `.local/` (IP, secrets), `ssh_config` alias `m1` → `m6` (Máy 4, 5, 6 cần user anh Ngọc cấp), bật hook `core.hooksPath .githooks` | Cùng quyết định với TD-01 | Hải sửa tài liệu có thể lọt IP vào commit vì chưa bật hook; không dùng được alias trong cheatsheet | Trước khi Hải sửa tài liệu Rollout hoặc làm việc trên VM theo guide | Tran Dinh Hai, theo [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup\|Thiết lập `.local`]] | - | ⏸ Hoãn |
| TD-03 | Env pool phần CP: thêm dòng `CP_FE_ORIGIN` = `https://app-cp.roomscanner.me`, `CP_API_BASE_URL` = `https://api-cp.roomscanner.me` (hoặc tên biến CP dùng), giao Lam điền vào cấu hình CP | Người dùng 2026-12-15: env pool chưa có mục cho CP; làm sau khi tạo mục env pool cho CP | CP chưa có nơi chung ghi tên miền của mình; Gateway CP thiếu CORS `app-cp` khi CP chuyển sang `roomscanner.me` | Trước khi CP deploy frontend lên `app-cp` hoặc trước giờ chuyển Caddy CP sang `:9443` (S3-0) | Luong Chi Bach tạo mục, Lam điền và xác nhận | SD-7, [[technical-documents/devops/02-domain-strategy\|Domain strategy]] | ⏸ Hoãn |
| TD-04 | Số đo nghiệp vụ lên Datadog qua DogStatsD (future works): p95 Search, Kafka consumer lag, tuổi outbox ([[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09]] §1). Phần hạ tầng: bật DogStatsD nhận từ container khác trên agent Máy 1, 2 (UDP 8125); check `kafka_consumer` ở agent Máy 4 với user SASL chỉ đọc. Phần service: `micrometer-registry-statsd`, histogram `http.server.requests`, gauge tuổi outbox | Người dùng 2026-12-17: ghi future works. Rà `main` 2026-12-17: Search, Booking, Event Notification, PMS Integration mới là khung (11 file Java, chưa controller, chưa `@KafkaListener`/`KafkaTemplate`, chưa outbox), chưa có gì để đo | Không chứng minh được độ trễ Search, lag Kafka, outbox tồn đọng khi nộp M2; chỉ có số đo máy, container và 3 HTTP check | Service đầu tiên có endpoint Search, consumer Kafka hoặc bảng outbox trên `main` (GĐ4 roadmap PLAN-M2-01); kiểm giới hạn custom metrics của gói Datadog trước khi bật | Luong Chi Bach (hạ tầng), dev từng service (code) | S7 Guide §9, GĐ4 | ⏸ Hoãn |
| TD-05 | Datadog phần kiểm trên UI: DD-1 xem gói, ngày hết trial, quyết định vì 6 host > 5 của gói Free; DD-9 thấy log một service trong Logs Explorer, Live Tail, đặt retention ngắn nhất và quota ngày | Người dùng 2026-12-17: cấu hình Datadog coi như xong (6 agent, dashboard, 5 monitor) | Hết trial mà chưa chọn gói thì có host ngừng nhận số đo; log không quota có thể vượt mức gói | **Trước ngày hết trial** (tab Trial Management của Plan & Usage) | Luong Chi Bach | DD-1, DD-9 | ✅ Đã trả 2026-12-29 (PLAN-M2-33) |
| TD-06 | ACL Kafka trên broker chung Máy 4: bật authorizer, quyền đọc, ghi theo topic cho từng principal như D06 §8 (PQ-821) | Người dùng 2026-12-19: bật authorizer trên broker chung dễ làm CP mất kết nối; chờ topic hai bên ổn định | User Kafka nào đăng nhập được cũng đọc, ghi, xóa mọi topic, kể cả topic của bên kia | Sprint sau: người dùng plan ở sprint planning kế tiếp, sau S10 | Luong Chi Bach, báo Lam | PQ-821, S10 | 🟢 Đã trả 31/12, PLAN-M2-30 |
| TD-07 | PayPal Sandbox cho Booking (S12-3): tạo app Sandbox `pps-booking-sandbox` (Merchant) trên `developer.paypal.com`, lấy Client ID, Secret; PR `pps-deploy` truyền `PAYPAL_BASE_URL`, `PAYPAL_CLIENT_ID`, `PAYPAL_CLIENT_SECRET` cho Booking (Máy 1, 2); env pool, `ENV_M1`, `ENV_M2`, deploy lại; thử lấy access token sandbox. Cách làm ở Guide S12 Bước 5 | Người dùng 2026-12-19: đăng ký PayPal bị kẹt mã SMS ("can't send a new code"); Booking chưa có luồng escrow chạy thật nên chưa cần | Dev làm escrow không có credential sandbox, gọi PayPal trả 401 | **Giai đoạn dev**: ai nhận feature escrow của Booking thì tạo app Sandbox (tài khoản PayPal Personal là đủ) và báo PP infra để nối biến | Dev nhận escrow Booking; Luong Chi Bach nối deploy | S12-3 | ⏸ |
| TD-08 | Trang `https://app-pp.roomscanner.me/privacy` (chính sách quyền riêng tư) và trang chủ `app-pp` phải mở được: Google OAuth consent screen của client `pp-web` đã điền hai link này để Publish (In production 2026-12-19) dù trang `/privacy` chưa có. Nội dung tối thiểu: dữ liệu Google mình lấy (email, tên, ảnh), dùng để làm gì, cách xin xóa | Người dùng 2026-12-19: Publish ngay để ai cũng đăng nhập Google được; Google bắt có homepage, privacy URL | Google kiểm thấy link hỏng thì có thể bắt sửa hoặc chặn app, người dùng thấy màn hình cảnh báo | **Giai đoạn dev**, trước demo hoặc trước khi bật nút đăng nhập Google: dev frontend làm trang `/privacy` | Dev frontend PP; Luong Chi Bach kiểm link | S12-4 | 🟡 Đang trả: trang `/privacy` đã hiện đúng (Luong Chi Bach kiểm 2026-12-27), còn thiếu câu cách xin xóa dữ liệu |
| TD-M2-I1-07 | Kafka một principal mỗi service (S5-23): mọi service còn dùng user chung `pp`; chưa đổi `PP_KAFKA_<SERVICE>_SASL_USERNAME` trong `pps-deploy`, chưa đặt ACL theo topic | Luong Chi Bach đồng ý 2026-12-24: mức 🟡 được trễ sang Sprint 6 (PLAN-M2-08), phải đụng broker Máy 4 dùng chung với CP | Một service bị lộ hoặc lỗi ghi được vào mọi topic của PP | Sprint 6, cùng lúc bật authorizer (TD-06) | Luong Chi Bach (từ 2026-12-30, [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/04-pending-questions/02-closed-history\|PQ-3001]]) | S5-23 | 🟢 Đã trả 31/12, PLAN-M2-30 |

Trạng thái: ⏸ Hoãn · 🟡 Đang trả · ✅ Đã trả · ⚫ Bỏ (ghi lý do).

## 2. Quy tắc

- Chỉ ghi việc **cố ý hoãn** có người đồng ý; lỗi phát hiện thì ghi vào issue, câu hỏi chưa chốt thì ghi PQ.
- Mỗi nợ phải có cột **Trả khi** là một mốc cụ thể (bước S nào, sự kiện nào), không ghi "sau".
- Trước khi bắt đầu một bước S, xem bảng này có nợ nào phải trả trước bước đó.
- Mỗi buổi sprint planning: đưa các nợ ⏸ có mốc "Trả khi" rơi vào sprint tới vào meeting minutes, tạo task trên board; ghi số task vào cột **Việc gốc** (AGENTS §3h).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/00-index|Rollout]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/06-guide-s5-m5-pms|Guide S5 Máy 5]]
