---
id: HO-M1-11
tags: [handoffs, milestone-1, deployment, devops, pps]
aliases: [D15 Handoff, Deployment View Handoff]
status: In Progress
created: 2026-11-26
---
# 🚀 D15 - Bàn giao Deployment View

> [!abstract] Tóm tắt
> D15 có sơ đồ deploy chính thức, walkthrough, Rationale 11 và biến mới trong DevOps registry, vào `main` ngày 2026-11-28 qua PR #89 (`ce2f323`). Tran Dinh Hai chốt V1 → V3 và V5 (backup, locale, tên biến, TLS của PP) theo luật "theo đề xuất của Minh / Bách nếu có, không thì chọn phương án an toàn nhất". V4 (giám sát) theo Rationale 09 GCP Observability của Minh: Cloud Monitoring, Cloud Logging, Ops Agent trên Máy 1, 2, 6 (Tran Dinh Hai chốt 2026-11-28; họp 28/11 bỏ Prometheus, Grafana). V6 → V12 team duyệt 2026-11-28 (PQ-63): theo đề xuất, V6 thêm circuit breaker, V11 chỉ giữ backup ngoài GCP. CP trả lời phần Máy 4, 5 dùng chung ngày 2026-11-28 (K76 → K80, §4). Không đổi phân bổ máy hay phương án A. D15 không sửa tài liệu của người khác; việc cần họ cập nhật ở §7.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-11-d15-deployment-view/00-index|HO-M1-11]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough|D15 Walkthrough]]

> [!info] D15 v2 (2026-12-14): Oracle
> Hạ tầng đổi sang Oracle Cloud (PQ-121). Sơ đồ C4 08, đặc tả và [[design-rationales/architecture-design-rationales/11-deployment-view-rationale|Rationale 11]] §0 đã cập nhật: A1.Flex ARM64, một môi trường main, Internet Gateway thay Cloud NAT, Tailscale thay VPC peering và IAP (PQ-125), giám sát chờ PQ-124, build `linux/arm64`. Các việc GĐ1 → GĐ3 về GCP ở note này (Cloud NAT, Ops Agent, IAP, chủ tài khoản C) không còn áp dụng; việc hạ tầng hiện tại ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01]].

## 1. Đã làm

| Đầu ra | Vị trí |
|---|---|
| Sơ đồ Excalidraw + SVG, đặc tả, spec, 7 mục discussion | [[technical-documents/c4/08-deployment-provider-portal\|C4 Deployment]] |
| Walkthrough 13 mục, kèm 4 view làm việc (vùng mạng và cổng, Máy 6, backup, thứ tự bật); cả 5 sơ đồ vẽ lại 2026-11-26 theo cách của D08, không có đường cắt nhau | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough\|D15 Walkthrough]] |
| Rationale V1 → V12 | [[design-rationales/architecture-design-rationales/11-deployment-view-rationale\|Rationale 11]] |
| 13 dòng biến mới, tên theo V3 (nguồn V1, V2, V5) | [[technical-documents/devops/00-index\|DevOps registry]] |
| Đóng PQ-50, mở PQ-63 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index\|Sổ PQ]] |

## 2. Đã chốt (không mở lại khi review)

| # | Nội dung | Nguồn |
|---|---|---|
| V1 | Backup R2 private `pp-db-backups`, `pg_dump` mỗi đêm, bucket lock + lifecycle 8 ngày, cảnh báo tuổi backup 26 giờ, snapshot trước demo | Đề xuất của Tran Nhat Minh (PQ-50); Tran Dinh Hai chốt 2026-11-26 |
| V2 | `UTF8`, `LC_COLLATE=C`, `LC_CTYPE=en_US.UTF-8`; kiểm `show_trgm` ở GĐ2 | Tran Dinh Hai 2026-11-26 (an toàn nhất) |
| V3 | Mẫu tên biến kho, backup, TLS, Kafka, đo | Tran Dinh Hai 2026-11-26 |
| V5 | TLS mọi chặng của PP qua VM, một CA nội bộ | Nối đề xuất của Minh (D06 §8) và D07; Tran Dinh Hai chốt 2026-11-26. Kafka `SASL_SSL` 9093 và TLS Eureka trên Máy 4 dùng chung là PP đề xuất, gửi CP ở §4 |

## 3. Kết quả review (PQ-63, 2026-11-28)

| Điểm | Kết quả |
|---|---|
| V4 | ✅ Không còn câu hỏi: theo [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09 GCP Observability]] (Tran Nhat Minh đề xuất 2026-11-27, Tran Dinh Hai chốt 2026-11-28). Ngưỡng vẫn ở PQ-62 |
| V6 | ✅ Theo đề xuất (Search hai máy, PQ-117). Thêm circuit breaker theo instance ở Gateway cho service một instance |
| V7 | ✅ Theo đề xuất; CP đồng ý 2026-11-28 (K76, K77) |
| V8 | ✅ Theo đề xuất; giá kiểm ở GĐ1 (PQ-107) |
| V9 | ✅ Theo đề xuất |
| V10 | ✅ Theo đề xuất (PQ-108) |
| V11 | ✅ Chỉ giữ bản backup ngoài GCP (V1); M2 không có quy trình dựng lại Máy 6, không cần quyền dừng ghi hay chặn writer cũ |
| V12 | ✅ Theo đề xuất; go/no-go ở PQ-109 |

Trả lời: Luong Chi Bach, Tran Nhat Minh (2026-11-27); Tran Dinh Hai chốt các điểm được giao (2026-11-28).

## 4. Phần gửi CP (CP trả lời 2026-11-28)

Lam Dao Duc trả lời ngày 2026-11-28, ghi ở K74 → K80 trong Decisions Log của CP ([PR #116](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/pull/116) của vault CP).

1. **Edge Proxy (K77):** chuyển thẳng `api-cp` theo SNI; Gateway CP tự giữ chứng chỉ và mở TLS. Proxy bật PROXY protocol cho `api-cp` (nginx `stream`, `proxy_protocol on`). Người giữ domain (PQ-106) cấp cho CP token DNS-01 chỉ sửa được zone đó, hoặc cấp chứng chỉ `api-cp`. `api-pp` giữ như D15.
2. **CA cho Kafka 9093 và Eureka chung (K78):** dùng CA nội bộ của PP. CP để CA trong truststore riêng chỉ cho Kafka, Eureka. PP gửi CP file PEM của CA khi tạo xong và báo trước khi đổi CA hoặc chứng chỉ broker. Contract ghi Kafka "over TLS" (PR #3, commit `c8db3a7`).
3. **Ops Agent Máy 4, 5 (K79):** chủ tài khoản C cài một agent mỗi máy, số đo và log vào project C. Thành viên CP (ít nhất Lam và người debug Gateway CP) có quyền Monitoring Viewer, Logs Viewer; log mang tên container. Không ràng buộc công cụ giám sát trên máy của CP.
   **Compose Máy 4 (K80):** phần chung (Kafka, Eureka, Edge Proxy, ACL, quota) ở một repo chung của squad, chỉ sửa qua PR có người của cả hai team review. Restart phần chung do chủ tài khoản C hoặc người hai team cùng chỉ định, báo nhóm Messenger của squad trước ít nhất 30 phút (sự cố thì báo ngay sau), không restart khi team kia demo hoặc phỏng vấn; đổi cấu hình nginx thì dùng `nginx -s reload`. Gateway mỗi team một file Compose riêng, tự restart.
4. **Bố cục Máy 4 (K76):** CP đồng ý Gateway riêng mỗi team, Eureka chung 2 peer, Edge Proxy chia theo hostname. Tên app trong Eureka có tiền tố `pp-` / `cp-`, mỗi team một user; team nào đổi cấu hình Eureka server thì báo team kia trước.
5. **Còn chờ phía PP:** chủ tài khoản C (PQ-105, liên quan mục 3) và người giữ domain (PQ-106, liên quan mục 1). Có kết quả thì báo CP.

## 5. Việc của PLAN-M2-01

| Giai đoạn | Việc |
|---|---|
| GĐ1 | Kiểm giá Cloud NAT (PQ-107; ước tính ~$7/tháng cho 3 VM, trừ vào credit) và phí Cloud Monitoring, Cloud Logging theo mức dùng; tạo bucket `pp-db-backups` với bucket lock + lifecycle 8 ngày, thử credential tạm chỉ cho `PutObject`; bật IAP TCP forwarding cho SSH; token DNS cho Let's Encrypt (PQ-106) |
| GĐ2 | Đo RAM, CPU Máy 6 kèm TLS và agent; chạy `show_trgm('โรงแรม')`; thử `pg_dump` và khôi phục một DB |
| GĐ3 | Điền giá trị không bí mật của biến V3; cấp CA nội bộ và chứng chỉ mỗi máy |
| GĐ5 | Drill T01 → T11 và drill khôi phục `*_global`; tắt mock chủ phòng hơn 30 phút để thử cảnh báo đối soát PMS (D18-6) |

## 6. Design nào dùng gì

| Design | Dùng |
|---|---|
| D14 | Instance theo máy ở walkthrough §2 cho luồng failover |
| D17 | Walkthrough §2, §5, §6 và Rationale 11 §4 cho trade-off resilience, scalability, security |
| S2-10 | Máy 3 chạy Web Server nginx; không cần vẽ nginx trong frontend container |
| D08 / S2-09 | Nhãn kênh đổi theo V5: Gateway → service và service → Discovery là HTTPS, Kafka là `SASL_SSL` (D08 v2 đang ghi `[HTTP]`, `[Kafka, SASL]`); Minh xác nhận khi lên v2 |

## 7. Đề nghị cập nhật tài liệu của người khác

D15 không sửa tài liệu của Minh, Bách. Các chỗ dưới đây đang lệch với D15; đề nghị owner cập nhật hoặc phản hồi:

**Phản hồi của Tran Nhat Minh (2026-11-29, PR #92):** đã làm các dòng thuộc Minh: D05 §2, §9 trỏ D15 (V1, V2); Rationale 04, 06 ghi RAM chưa gồm agent; PLAN-M2-01 Network (N3 → N11) và Placement; sổ PQ-110 đóng theo K76, K77 (PQ-50, 63, 117 đã đóng trước); PQ-62 ghi phần công cụ đo đã xong; status-tracking PLAN-M2-01; nhãn kênh D08 đổi theo V5. Rà cắt chuyển theo V11 ở D05 §6.3, D06 §6.5 và message catalog. Dòng AGENTS D08, D10 đã đúng từ trước.

| Tài liệu (owner) | Đề nghị |
|---|---|
| D05 §3.1, §9.5 (Minh) | ✅ Không còn đề nghị: D15 bỏ Alloy, chỉ dùng Ops Agent theo Rationale 09; Minh đã ghi đo RAM, CPU của agent ở GĐ2/GĐ3 (PLAN-M2-01 §2.2) |
| D05 §2.1, §2.2, §9.2, §13 (Minh) | Trỏ tới D15: locale (V2), backup R2 private có bucket lock (V1), PQ-50 đã đóng |
| Rationale 04, 06 (Minh) | Con số RAM Máy 6 ~6.6 GB chưa gồm agent |
| PLAN-M2-01 05 Network (Minh) | N5, N8: Kafka 9093 `SASL_SSL` (CP đồng ý 2026-11-28, K78); N10: thêm backup R2 và đường tới API Cloud Monitoring, Cloud Logging; N11: SSH qua IAP (`35.235.240.0/20`) vì Máy 1, 2, 6 không có IP công khai |
| PLAN-M2-01 04 Placement (Minh) | `pg_dump` ra bucket R2 private (phần Ops Agent Minh đã ghi ở §2.2) |
| Sổ PQ PLAN-M2-01 (Minh) | PQ-50 đã đóng ở D15; PQ-63 đã chốt 2026-11-28; PQ-117 (Search hai máy) Minh đồng ý ở V6, đề nghị đóng; PQ-110: CP đã trả lời 2026-11-28 (K76 → K80, §4), đề nghị ghi kết quả và đóng phần Máy 4 |
| Sổ PQ PLAN-M1-02: PQ-52, PQ-62 (Minh) | PQ-52: phần D15 (dừng ghi, chặn writer cũ, cắt chuyển khi mất Máy 6) không còn, V11 chỉ giữ backup ngoài GCP (PQ-63, 2026-11-28); PQ-62: phần nơi đặt công cụ đo đã xong (V4 theo Rationale 09) |
| AGENTS §1 dòng D08, D10 và §6.6 (Minh) | PR #88 đã merge ngày 2026-11-26, các dòng vẫn ghi "chờ mở PR" |
| Status tracking dòng PLAN-M2-01 (Minh) | Thêm kết quả D15 |
| C4 02 D08 (Minh) | Nhãn kênh đổi sang HTTPS và `SASL_SSL` theo V5 khi lên v2 (S2-09) |

## 8. Việc kế tiếp của Tran Dinh Hai

Chuyển từ AGENTS §6.3 ngày 2026-11-29 theo §6.0 quy tắc 4. Bảng AGENTS §6.3 là nguồn trạng thái của từng việc; mục này chỉ ghi thứ tự, Hải cập nhật khi đổi.

| Thứ tự | Việc (số ở AGENTS §6.3) | Trạng thái ghi trên `main` |
|---|---|---|
| 1 | #6 gửi CP đề xuất PMS · #7 review PR #3 contract | ⚪ |
| 2 | #11 D18 (S1-31) | 🟡 [PR #100](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/100), Bách review lần 1 ngày 2026-11-29, đã sửa |
| 3 | #10 review data model | ⚪ |
| - | #4f rà D07 theo D05 §3.2 | ⚪, người làm chờ xác nhận |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/00-index|HO-M1-06]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-05-d06-messaging-integration/00-index|HO-M1-05]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|PLAN-M2-01 Roadmap]]
- [[sandbox/status-tracking|Status Tracking]]
