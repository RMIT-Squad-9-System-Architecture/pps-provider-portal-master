---
id: PLAN-M1-02
tags: [planning, milestone-1, design-walkthrough, pending-questions, pps]
aliases: [Pending Questions - PP Team, Việc của team PP]
status: Active
created: 2026-11-24
---
# 🟦 Team PP (việc chờ xác nhận)

> [!abstract] Tóm tắt
> Những gì team PP tự xử lý. Ngày 2026-11-25 Tran Dinh Hai rà từng câu (S1-32): 12 mục (gồm PQ-43) chuyển sang [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|Đã chốt]], còn **4 việc** chờ người khác xác nhận hoặc gửi đi. D05 (2026-11-25) thêm **4 mục** PQ-46, 48, 49, 50, trong đó chỉ PQ-50 là câu hỏi mở.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions|Hỏi thầy]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/03-cp-team|Team CP]]

## 1. Việc cần làm

| PQ | Việc | Ghi chú | Hạn / task |
|---|---|---|---|
| PQ-16 | Bách và Minh **xác nhận owner** 7 service (bảng §2) | Hải chọn **chia theo cụm data model** (S1-17 → S1-19) ngày 2026-11-25, thêm người phụ cho mỗi service, Bách giữ phần hạ tầng chung, M2 chia lại. Đã loại: chia theo người vẽ component (phải đổi người làm data model khi còn 2 ngày), không chia owner (không ai chịu trách nhiệm khi tài liệu lệch). Đây là phân việc của người khác nên phải xác nhận | 25/11 |
| PQ-30 | Bách **xác nhận làm người tổng hợp** ma trận D01; thêm dòng DoD vào issue #75 → #80 | Hải chọn **một người tổng hợp** ngày 2026-11-25 để tránh conflict: PR ghi bảng "Thay đổi truy vết", Bách cập nhật D01 khi merge, Minh kiểm ở S1-22, S2-14. Đã loại: mỗi người tự sửa ma trận (dễ conflict), chia ma trận theo cụm (design cắt ngang đụng cả 3 cụm), dồn cho Minh cuối kỳ. Backlog đã sửa; issue chưa | 25/11 |
| PQ-38 | Bách **sinh lại ERD v03** một lần sau khi review xong | Hải chọn **Bách sinh lại một lần** vì hình đồng đều và Excalidraw không merge được. Đã loại: mỗi người sửa hình cụm mình, sửa ngay trước review, không sửa hình. **6 bộ hình**: tổng, legend, Account, Catalogue (URL công khai) và **Booking** (`PARTNER_COLLECTED`), cùng `03-erd-conventions-sample` của HO-M1-03. Gộp PQ-43 (Booking thêm `room_directory_replica`, cột thanh toán cho NULL; PMS Integration thêm `total_amount`, `currency`), nên có thêm hình **PMS Integration**. Ghi chú cũ "4 file, schema không đổi" là sai | Sau S1-17 → S1-19 (27/11), trước khi CP ghép T05 |
| PQ-42 | Gửi CP đề xuất PMS ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|PMS Shared Design Rationale]]) để CP xác nhận và đưa Squad 10; hỏi lại ai làm T64, T65, T66. Tin soạn sẵn: [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/02-outgoing-messages-2026-11-25\|Outgoing Messages §3]] | PQ-31 → PQ-34, PQ-36. Kèm báo tên provider, branch, phòng có thể là chữ Thái (PQ-51, mục 8 của tin; chờ Hải xác nhận). Đề xuất CP trả lời PMS về rating trực tiếp (PM8 trong rationale) phải sửa contract 0.2.1 qua PR #3 | Trước T64 của CP (26/11) |
| PQ-46 | Báo Bách **phạm vi ERD v03 nở thêm** theo D05, làm chung PQ-38 | Account (`PENDING`, `lease_until`, `sso_subject`, `migrating_to`, `new_country`, `shard_migration.lease_owner`, `lease_until`, trạng thái `ROLLING_BACK` và partial unique index), Catalogue (`branch_directory`), Search (`name_normalized` (chữ Latin và Thái), `doc_version`, `room_directory_replica`, bỏ `description` khỏi `search_vector`, bản số s1, s4, s7, store Elasticsearch), Booking (`touched_at`, `request_response`), bảng chung `parked_event`. Danh sách đủ: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#12. Tác động tới các design sau\|D05 §12]] | Trước khi Bách sinh v03 (27/11) |
| PQ-48 | Team **duyệt giao thức** G1 → G11 của [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Rationale 06]] | Đang là đề xuất. Không duyệt điểm nào thì sửa D05 §5 → §8; bố trí 15 PostgreSQL không bị ảnh hưởng. Reviewer PR: Luong Chi Bach | Cùng review S1-26 |
| PQ-49 | Viết SDD phần lưu trữ ở `technical-documents/sdd/` | Hoãn theo Q6 (ngoại lệ AGENTS §4.2), làm sau khi PQ-48 xong. Owner `[CẦN ĐIỀN]` | Trước 01/12 |
| PQ-50 | Backup lưu **ở đâu**, **bao lâu một lần**; tên biến connection string, port, credential của 15 PostgreSQL, 4 Redis, Elasticsearch trong DevOps registry; **`lc_ctype`** nào để `pg_trgm` sinh được trigram chữ Thái | Đề xuất: bucket R2 **private riêng** (không dùng 2 bucket ảnh public-read), `pg_dump` mỗi ngày + snapshot trước demo; encoding `UTF8`, `lc_ctype` kiểm bằng `show_trgm` ở GĐ2 (D05 §7.2); tên datasource và port như [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#2. Kiểm kê kho dữ liệu\|D05 §2]]. Chốt ở D15 và GĐ2 | Trước GĐ3 |

## 2. Owner đề xuất (PQ-16, chờ xác nhận)

| Service | Owner | Người phụ |
|---|---|---|
| Account | Luong Chi Bach | Tran Dinh Hai (D07) |
| Catalogue, Search | Tran Nhat Minh | Luong Chi Bach |
| PMS Integration | Tran Nhat Minh | Tran Dinh Hai (D18) |
| Booking | Tran Dinh Hai | Tran Nhat Minh (D10, S2-05) |
| Rating, Event Notification | Tran Dinh Hai | Tran Nhat Minh |
| API Gateway, Discovery, Kafka | Luong Chi Bach | - |

Owner giữ thiết kế nhất quán và trả lời phỏng vấn; người phụ để không ai là điểm lỗi đơn. M2 chia lại khi ước lượng khối lượng (S2-32).

Nguyên tắc PMS (2026-11-24): PP + CP tự chốt, không chờ squad đối tác; đối tác trễ thì dùng mock (Forum D02).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix#5. Lỗ hổng độ phủ và việc đề xuất|D01 - Lỗ hổng G01 → G11]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 PMS Shared Design]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/00-index|D05 Data Storage Strategy]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/00-index|PLAN-M1-01]]
