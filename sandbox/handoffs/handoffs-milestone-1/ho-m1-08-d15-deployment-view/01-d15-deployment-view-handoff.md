---
id: HO-M1-08
tags: [handoffs, milestone-1, deployment, devops, pps]
aliases: [D15 Handoff, Deployment View Handoff]
status: In Progress
created: 2026-11-26
---
# 🚀 D15 - Bàn giao Deployment View

> [!abstract] Tóm tắt
> D15 có sơ đồ deploy chính thức, walkthrough, Rationale 09 và biến mới trong DevOps registry, trên nhánh `feature/hai/d15-S1-30` (tách từ `main` ngày 2026-11-26). Tran Dinh Hai chốt V1 → V3 và V5 (backup, locale, tên biến, TLS của PP) theo luật "theo đề xuất của Minh / Bách nếu có, không thì chọn phương án an toàn nhất". V4 (công cụ đo: Alloy trên mọi VM, thêm Ops Agent trên Máy 6) chờ team ở PQ-62. V6 → V12 chờ team duyệt ở PQ-63. Không đổi phân bổ máy hay phương án A. D15 không sửa tài liệu của người khác; việc cần họ cập nhật ở §7.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-08-d15-deployment-view/00-index|HO-M1-08]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough|D15 Walkthrough]]

## 1. Đã làm

| Đầu ra | Vị trí |
|---|---|
| Sơ đồ Excalidraw + SVG, đặc tả, spec, 7 mục discussion | [[technical-documents/c4/08-deployment-provider-portal\|C4 Deployment]] |
| Walkthrough 13 mục, kèm 4 view làm việc (vùng mạng và cổng, Máy 6, backup, thứ tự bật); cả 5 sơ đồ vẽ lại 2026-11-26 theo cách của D08, không có đường cắt nhau | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough\|D15 Walkthrough]] |
| Rationale V1 → V12 | [[design-rationales/architecture-design-rationales/09-deployment-view-rationale\|Rationale 09]] |
| 14 dòng biến mới, tên theo V3 (nguồn V1, V2, V4, V5) | [[technical-documents/devops/00-index\|DevOps registry]] |
| Đóng PQ-50, mở PQ-63 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index\|Sổ PQ]] |

## 2. Đã chốt (không mở lại khi review)

| # | Nội dung | Nguồn |
|---|---|---|
| V1 | Backup R2 private `pp-db-backups`, `pg_dump` mỗi đêm, bucket lock + lifecycle 8 ngày, cảnh báo tuổi backup 26 giờ, snapshot trước demo | Đề xuất của Tran Nhat Minh (PQ-50); Tran Dinh Hai chốt 2026-11-26 |
| V2 | `UTF8`, `LC_COLLATE=C`, `LC_CTYPE=en_US.UTF-8`; kiểm `show_trgm` ở GĐ2 | Tran Dinh Hai 2026-11-26 (an toàn nhất) |
| V3 | Mẫu tên biến kho, backup, TLS, Kafka, đo | Tran Dinh Hai 2026-11-26 |
| V5 | TLS mọi chặng của PP qua VM, một CA nội bộ | Nối đề xuất của Minh (D06 §8) và D07; Tran Dinh Hai chốt 2026-11-26. Kafka `SASL_SSL` 9093 và TLS Eureka trên Máy 4 dùng chung là PP đề xuất, gửi CP ở §4 |

## 3. Cần review (PQ-63)

| Điểm | Câu hỏi cho team |
|---|---|
| V4 (PQ-62) | Đồng ý Grafana Cloud, Alloy trên mọi VM và Ops Agent trên Máy 6? RAM Máy 6 ước ~6.9–7.1 GB, vượt ngưỡng vàng D05: chấp nhận, đổi ngưỡng, hay bỏ Ops Agent? |
| V6 | Đồng ý Catalogue, Rating ở Máy 1; Event Notification, PMS Integration ở Máy 2? (Search hai máy theo PQ-117) |
| V7 | Đồng ý Edge Proxy nginx trên Máy 4 chia 443 theo hostname? Cần CP đồng ý qua PQ-110 |
| V8 | Đồng ý Cloud NAT, không IP công khai trên Máy 1, 2, 6? Giá kiểm ở GĐ1 (PQ-107) |
| V9 | Đồng ý một file Compose mỗi máy, thứ tự bật và cập nhật Máy 2 trước? |
| V10 | Đồng ý GitHub Container Registry + GitHub Actions (PQ-108)? |
| V11 | Đồng ý quy trình khôi phục Máy 6 và người có quyền dừng ghi, cắt chuyển (PQ-52)? Bách là người chặn writer cũ, cần Bách xác nhận |
| V12 | Đồng ý k3s dùng lại phân bổ này, không vẽ sơ đồ riêng? |

Reviewer đề xuất: Luong Chi Bach (owner hạ tầng chung theo PQ-16), Tran Nhat Minh cho phần Máy 6 (D05).

## 4. Cần gửi CP (cùng lượt PQ-110)

1. Edge Proxy trên Máy 4 nhận 443, chia `api-pp` / `api-cp` theo hostname. Hỏi CP muốn proxy mở TLS cho `api-cp` (proxy giữ chứng chỉ của CP) hay chuyển thẳng theo SNI để Gateway CP tự mở TLS.
2. Kafka dùng `SASL_SSL` ở port 9093; CP và PMS cần tin CA dùng cho broker. Hỏi CP muốn dùng CA nội bộ của PP hay một CA chung của squad.
3. Monitoring của PP dùng Grafana Cloud; CP tự chọn, không ảnh hưởng PP.

## 5. Việc của PLAN-M2-01

| Giai đoạn | Việc |
|---|---|
| GĐ1 | Kiểm giá Cloud NAT (PQ-107; ước tính ~$7/tháng cho 3 VM, trừ vào credit) và giới hạn gói free của Grafana Cloud (10.000 series); tạo bucket `pp-db-backups` với bucket lock + lifecycle 8 ngày, thử credential tạm chỉ cho `PutObject`; bật IAP TCP forwarding cho SSH; token DNS cho Let's Encrypt (PQ-106) |
| GĐ2 | Đo RAM, CPU Máy 6 kèm TLS và agent; chạy `show_trgm('โรงแรม')`; thử `pg_dump` và khôi phục một DB |
| GĐ3 | Điền giá trị không bí mật của biến V3; cấp CA nội bộ và chứng chỉ mỗi máy |
| GĐ5 | Drill T01 → T11 và drill khôi phục `*_global` |

## 6. Design nào dùng gì

| Design | Dùng |
|---|---|
| D14 | Instance theo máy ở walkthrough §2 cho luồng failover |
| D17 | Walkthrough §2, §5, §6 và Rationale 09 §4 cho trade-off resilience, scalability, security |
| S2-10 | Máy 3 chạy Web Server nginx; không cần vẽ nginx trong frontend container |
| D08 / S2-09 | Nhãn kênh đổi theo V5: Gateway → service và service → Discovery là HTTPS, Kafka là `SASL_SSL` (D08 v2 đang ghi `[HTTP]`, `[Kafka, SASL]`); Minh xác nhận khi lên v2 |

## 7. Đề nghị cập nhật tài liệu của người khác

D15 không sửa tài liệu của Minh, Bách. Các chỗ dưới đây đang lệch với D15; đề nghị owner cập nhật hoặc phản hồi:

| Tài liệu (owner) | Đề nghị |
|---|---|
| D05 §3.1, §9.5 (Minh) | Thêm RAM của hai agent (khoảng 0.35 GB) vào bảng Máy 6: tổng ~6.9–7.1 GB, vượt ngưỡng vàng 6.8 GB. Xem lại ngưỡng hoặc ngân sách (PQ-62) |
| D05 §2.1, §2.2, §9.2, §13 (Minh) | Trỏ tới D15: locale (V2), backup R2 private có bucket lock (V1), PQ-50 đã đóng |
| Rationale 04, 06 (Minh) | Con số RAM Máy 6 ~6.6 GB chưa gồm agent |
| PLAN-M2-01 05 Network (Minh) | N5, N8: Kafka 9093 `SASL_SSL` (PP đề xuất, chờ CP); N10: thêm backup R2, Grafana Cloud; N11: SSH qua IAP (`35.235.240.0/20`) vì Máy 1, 2, 6 không có IP công khai |
| PLAN-M2-01 04 Placement (Minh) | Dòng RAM Máy 6 thêm agent; công cụ đo không chiếm máy (Grafana Cloud); `pg_dump` ra bucket R2 private |
| Sổ PQ PLAN-M2-01 (Minh) | PQ-50 đã đóng ở D15; thêm PQ-63; PQ-110 thêm câu hỏi TLS trên Máy 4 và cách mở TLS cho `api-cp` |
| Sổ PQ PLAN-M1-02: PQ-52, PQ-62 (Minh) | PQ-52: phần D15 là V11 (đề xuất); PQ-62: D15 đề xuất nơi đặt công cụ đo (V4) |
| AGENTS §1 dòng D08, D10 và §6.6 (Minh) | PR #88 đã merge ngày 2026-11-26, các dòng vẫn ghi "chờ mở PR" |
| Status tracking dòng PLAN-M2-01 (Minh) | Thêm kết quả D15 |
| C4 02 D08 (Minh) | Nhãn kênh đổi sang HTTPS và `SASL_SSL` theo V5 khi lên v2 (S2-09) |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/00-index|HO-M1-06]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-05-d06-messaging-integration/00-index|HO-M1-05]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|PLAN-M2-01 Roadmap]]
- [[sandbox/status-tracking|Status Tracking]]
