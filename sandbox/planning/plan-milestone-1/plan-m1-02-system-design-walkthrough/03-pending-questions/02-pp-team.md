---
id: PLAN-M1-02
tags: [planning, milestone-1, design-walkthrough, pending-questions, pps]
aliases: [Pending Questions - PP Team, Việc của team PP]
status: Active
created: 2026-11-24
---
# 🟦 Team PP (việc chờ xác nhận)

> [!abstract] Tóm tắt
> Team PP còn **0 câu mở và 0 việc chờ** (PQ-16, PQ-30 và PQ-49 đóng 2026-12-02; PQ-66 mở và chốt 2026-11-30; PQ-48, PQ-52 và PQ-62 team duyệt theo đề xuất ngày 2026-11-30; PQ-46 và PQ-54 duyệt 2026-12-02 theo PQ-48, PQ-52, PQ-62); PQ-64 đã chốt 2026-11-29 (D18-7). D11 thêm PQ-65 (khóa rating snapshot từ PMS) và PQ-64 (nguồn dữ liệu phòng khi gói PMS kích hoạt) ngày 2026-11-26; PQ-65 đã đóng 2026-11-29 theo D18-2. PQ-38 (vẽ lại ERD) đã chốt 2026-11-29: hình ERD v0.2.1 merge ở PR #102, không làm bản v03 riêng. PQ-55 (đối soát booking qua PMS khi chưa biết kết quả) CP đồng ý ngày 2026-11-28 (K81 → K85); chốt 2026-12-02 khi PMS contract phần 2, 3 merge (Team 20 nêu lập trường M1). PQ-42 (gửi đề xuất PMS cho CP) đã xong: CP viết PMS plan 0.1 từ PM1 → PM13 ngày 2026-11-25. PQ-50 (backup, `lc_ctype`, tên biến) đã chốt ở D15 ngày 2026-11-26; PQ-63 (duyệt V6 → V12 của D15) đã chốt ngày 2026-11-28. PQ-60 (API frontend) đã chốt ở D10 ngày 2026-11-26. D05 thêm PQ-62 (ngân sách CPU Máy 6, ngưỡng ES → B1), PQ-61 (D07), PQ-58 (D09), PQ-59 (D12, D13) đã chốt theo đề xuất ngày 2026-11-28; PQ-60 đã chốt ở D10. D06 thêm PQ-52 cho giao thức nội bộ, PQ-54 cho bàn giao ERD và PQ-55 cho đối soát với PMS. Quyết định phỏng vấn Q0–Q5 nằm trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|Đã chốt]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions|Hỏi thầy]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/03-cp-team|Team CP]]

## 1. Việc cần làm

| PQ | Việc | Ghi chú | Hạn / task |
|---|---|---|---|
| PQ-16 | ✅ **Đã chốt 2026-12-02**: duyệt owner 7 service theo đề xuất của Hải (bảng §2), xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Đã chốt]]. Việc cũ: Bách và Minh **xác nhận owner** 7 service (bảng §2) | Hải chọn **chia theo cụm data model** (S1-17 → S1-19) ngày 2026-11-25, thêm người phụ cho mỗi service, Bách giữ phần hạ tầng chung, M2 chia lại. Đã loại: chia theo người vẽ component (phải đổi người làm data model khi còn 2 ngày), không chia owner (không ai chịu trách nhiệm khi tài liệu lệch). Đây là phân việc của người khác nên phải xác nhận | 25/11 |
| PQ-30 | ✅ **Đã chốt 2026-12-02**: duyệt Bách làm người tổng hợp ma trận D01, xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Đã chốt]]. Việc cũ: Bách **xác nhận làm người tổng hợp** ma trận D01; thêm dòng DoD vào issue #75 → #80 | Hải chọn **một người tổng hợp** ngày 2026-11-25 để tránh conflict: PR ghi bảng "Thay đổi truy vết", Bách cập nhật D01 khi merge, Minh kiểm ở S1-22, S2-14. Đã loại: mỗi người tự sửa ma trận (dễ conflict), chia ma trận theo cụm (design cắt ngang đụng cả 3 cụm), dồn cho Minh cuối kỳ. Backlog đã sửa; issue chưa | 25/11 |
| PQ-38 | ✅ **Đã chốt 2026-11-29**: hình ERD v0.2.1 merge ở PR #102 (Bách approve), xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Đã chốt]]. Việc cũ: Bách **sinh lại ERD v03** một lần sau khi review xong. **Cập nhật 2026-11-29:** phần đã chốt (CP P1 URL công khai, PQ-13/PQ-43 `PARTNER_COLLECTED` và `room_directory_replica`, D18-2 rating theo provider) đã vẽ ở hình ERD v0.2.1 (Tran Dinh Hai vẽ 2026-11-29, Bách approve, merge ở PR #102 ngày 2026-11-29). Không làm bản v03 riêng; đề xuất PQ-46, PQ-54, PQ-62 đã duyệt (PQ-46, PQ-54 ngày 2026-12-02), việc vẽ thêm vào cùng bộ hình còn lại | Hải chọn **Bách sinh lại một lần** vì hình đồng đều và Excalidraw không merge được. Đã loại: mỗi người sửa hình cụm mình, sửa ngay trước review, không sửa hình. **6 bộ hình**: tổng, legend, Account, Catalogue (URL công khai) và **Booking** (`PARTNER_COLLECTED`), cùng `03-erd-conventions-sample` của HO-M1-03. Gộp PQ-43 (Booking thêm `room_directory_replica`, cột thanh toán cho NULL; PMS Integration thêm `total_amount`, `currency`), nên có thêm hình **PMS Integration**. Ghi chú cũ "4 file, schema không đổi" là sai | Sau S1-17 → S1-19 (27/11), trước khi CP ghép T05 |
| PQ-42 | Gửi CP đề xuất PMS ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|PMS Shared Design Rationale]]) để CP xác nhận và đưa Squad 10; hỏi lại ai làm T64, T65, T66. Tin soạn sẵn: [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/02-outgoing-messages-2026-11-25\|Outgoing Messages §3]] | PQ-31 → PQ-34, PQ-36. Kèm báo tên provider, branch, phòng có thể là chữ Thái (PQ-51, mục 8 của tin; chờ Hải xác nhận). Đề xuất CP trả lời PMS về rating trực tiếp (PM8 trong rationale) phải sửa contract 0.2.1 qua PR #3. Ảnh hưởng thêm D11 (đặc tả §4, walkthrough §2 → §6): nên bổ sung thời gian chờ PM5, đối soát PQ-55 vào tin trước khi gửi (HO-M1-09 §2). D14 S5, S6 dùng giao thức với nhãn đề xuất và sẽ rà lại sau D18/S1-16 | ✅ Xong 2026-11-25: CP viết PMS plan 0.1 từ PM1 → PM13 (`pms-master` PR #3), xem Đã chốt. Giao thức chốt cho M1 2026-12-02: PMS contract phần 2 ([`pms-master` PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/6)) và phần 3 ([`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11)) merge 2026-12-02, draft 0.1, trạng thái Proposed |
| PQ-46 | ✅ **Đã chốt 2026-12-02**: phạm vi ERD nở thêm được duyệt theo PQ-48 và PQ-62; việc vẽ vào ERD còn ở AGENTS §6.3 #13 (Bách), xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Đã chốt]]. Việc cũ: Báo Bách **phạm vi ERD nở thêm** theo D05, làm chung PQ-38 | Account (`PENDING`, `lease_until`, `sso_subject`, `migrating_to`, `new_country`, `shard_migration.lease_owner`, `lease_until`, trạng thái `ROLLING_BACK` và partial unique index), Catalogue (`branch_directory`), Search (`name_normalized` (chữ Latin và Thái), `doc_version`, `room_directory_replica`, bỏ `description` khỏi `search_vector`, bản số s1, s4, s7, store Elasticsearch), Booking (`booking_directory.request_fingerprint`, `touched_at`, `request_response`), bảng chung `parked_event`. Danh sách đủ: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#12. Tác động tới các design sau\|D05 §12]] | Trước khi vẽ thêm vào ERD |
| PQ-48 | ✅ **Đã chốt 2026-11-30**: team PP duyệt G1 → G11 theo đề xuất, xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Đã chốt]]. Việc cũ: Team **duyệt giao thức** G1 → G11 của [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Rationale 06]] | Đang là đề xuất. Không duyệt điểm nào thì sửa D05 §5 → §8; bố trí 15 PostgreSQL không bị ảnh hưởng. D14 gắn nhãn phần giao thức dùng ở S1, S3, S4, S5 và walkthrough. Reviewer PR: Luong Chi Bach | Cùng review S1-26 |
| PQ-49 | ✅ **Đã chốt 2026-12-02**: SDD phần lưu trữ viết xong ở [[technical-documents/sdd/02-data-storage\|SDD Data Storage]] (owner Bách, người dùng duyệt), xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Đã chốt]]. Việc cũ: Viết SDD phần lưu trữ ở `technical-documents/sdd/`, hoãn theo Q6 (ngoại lệ AGENTS §4.2) | Trước 01/12 |
| PQ-52 | ✅ **Đã chốt 2026-11-30**: team PP duyệt theo đề xuất, xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Đã chốt]]. Việc cũ: Team PP duyệt các đề xuất giao thức nội bộ D06 và quyền phục hồi dữ liệu | Xem §3. Kết hợp rà giao thức lưu trữ D05 ở PQ-48. D14 S1, S3, S5, S6 đối chiếu lại khi giao thức được duyệt | Review D06 |
| PQ-54 | ✅ **Đã chốt 2026-12-02**: các đề xuất mô hình dữ liệu D06 được duyệt theo PQ-52; việc vẽ vào ERD ở #13, xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Đã chốt]]. Việc cũ: Chuyển các đề xuất mô hình dữ liệu D06 cho Bách rà | Xem §4. Gộp với PQ-38 và PQ-46 khi vẽ thêm vào ERD sau review | Trước khi vẽ thêm vào ERD |
| PQ-55 | D18/S1-16 đưa giao thức đối soát booking commit muộn ra bàn với CP và Squad 10 | ✅ CP đồng ý 2026-11-28 (K81 → K85), Tran Dinh Hai chấp nhận 4 điều kiện của CP; ✅ Squad 10 (Team 20) nêu lập trường M1 trên [`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11), hai phần merge 2026-12-02. Xem §5. Dùng lại PQ-32/33/41/42 cho kênh, dữ liệu, thanh toán và phối hợp PMS. D14 rà S5 và mục cancel/outcome trong walkthrough khi chốt | D18 / S1-16 |
| PQ-62 | ✅ **Đã chốt 2026-11-30**: team PP duyệt ngân sách CPU và bộ ngưỡng theo đề xuất (người vận hành gỡ `MANUAL`; `search_engine_flag` vẽ cùng PQ-46), xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Đã chốt]]. Việc cũ: Team **duyệt ngân sách CPU Máy 6 và bộ ngưỡng** (G12 của [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Rationale 06]]) | Minh yêu cầu 2026-11-25 (trao đổi trực tiếp). Đề xuất: CPU 18% ở demo, 50% ở trần contract, mức cao 111% ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#3.2. CPU\|D05 §3.2]]); B1 theo từng request, tạm qua breaker hoặc chuyển hẳn bằng cờ. Lần `SLOW` thứ hai trong 60 phút cần người vận hành gỡ `MANUAL` ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.8. Ngưỡng chuyển ES → B1\|§7.8]]); ngưỡng Máy 6 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#9.5. Ngưỡng vận hành Máy 6\|§9.5]]). Thêm bảng `search_engine_flag` ở Search, gộp PQ-46 nếu duyệt. Cần chốt số ngưỡng và người vận hành gỡ `MANUAL`. Phương án thu thập số liệu đã chọn ở [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09]]; phần nơi đặt công cụ đo đã xong (D15 V4, 2026-11-28). D14 S4 dùng ngưỡng đề xuất. Số đo ở GĐ2 | Review PR #85 (AGENTS §6.3 #4e); số đo GĐ2 |
| PQ-64 | ✅ **Đã chốt 2026-11-29**: giữ ba bản sao (D18-7), xem Đã chốt. Việc cũ: Team PP chọn **nguồn dữ liệu phòng khi gói PMS vừa kích hoạt** (SM-14 T2 → SM-16 T1) | Xem §9. ERD 05 không có bản sao listing. Ảnh hưởng D11, D14 (mua gói và khởi tạo publication trong walkthrough), ERD | Review D11 |

## 2. Owner đề xuất (PQ-16, chờ xác nhận)

> [!success] Đã chốt 2026-12-02
> Người dùng duyệt bảng owner dưới đây theo đề xuất của Hải (PQ-16).

| Service | Owner | Người phụ |
|---|---|---|
| Account | Luong Chi Bach | Tran Dinh Hai (D07) |
| Catalogue, Search | Tran Nhat Minh | Luong Chi Bach |
| PMS Integration | Tran Nhat Minh | Tran Dinh Hai (D18) |
| Booking | Tran Dinh Hai | Tran Nhat Minh (D10, S2-05) |
| Rating, Event Notification | Tran Dinh Hai | Tran Nhat Minh |
| API Gateway, Discovery, Kafka | Luong Chi Bach | - |

Owner giữ thiết kế nhất quán và trả lời phỏng vấn; người phụ để không ai là điểm lỗi đơn. M2 chia lại khi ước lượng khối lượng (S2-32).

PP và CP thống nhất phương án trước khi trao đổi với Squad 10. Dùng mock nếu đối tác trễ (Forum D02).

## 3. PQ-52 - Giao thức nội bộ và phục hồi D06

> ✅ Đã chốt 2026-11-30: team PP duyệt các điểm dưới đây theo đề xuất. Phần semantics chung với CP vẫn ở PQ-53; trường mới vào ERD theo PQ-54.

- Duyệt envelope và version, key và payload trạng thái đầy đủ của từng topic compact, đặc biệt inventory theo `roomId` với trạng thái theo đêm và `activeBookingCount`. Đo kích thước với booking horizon và cấu hình giới hạn message. Duyệt partition/RF/retention, group request theo service và group projection theo shard. D07 và GĐ2 đo quota, dung lượng và retention.
- Duyệt pending request bền vững, cố định shard và fingerprint theo khóa booking từ TX global đầu tiên (D05 §5.3, PQ-48), lưu kết quả terminal, bọc lại kết quả theo correlation hiện tại, ngân sách chờ theo chặng và resend. Kiểm hai retry cùng khóa tranh chấp, shard lỗi, commit muộn và recovery directory thiếu khóa. Phần semantics chung với CP đi theo PQ-53. Chốt cách giữ thứ tự theo key và ack cho outbox relay/DLT, pause shard theo partition và tiếp tục poll, chạy lại lỗi hạ tầng, chuyển DLT và `parked_event`.
- Dựng lại projection rỗng hoặc chứng minh đủ tập key khi nguồn và log còn lành. Chốt quyền phát lại DLT. Phần D15 (dừng ghi, fence writer/relay cũ, đối soát ngoài RPO, cắt chuyển khi mất Máy 6) không còn: V11 chỉ giữ backup ngoài GCP, M2 không có quy trình dựng lại Máy 6 (team PP 2026-11-28, [PR #89](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/89)).

Đưa vào cùng lượt review giới hạn ba lần xử lý bền theo group/topic/partition/offset, quarantine cục bộ cho topic partner chưa có grant DLT, và thứ tự outbox của các outcome Booking qua failover.

## 4. PQ-54 - Đề xuất cho vòng review ERD

> [!success] Đã chốt 2026-12-02
> Người dùng duyệt các đề xuất dưới đây theo PQ-52 (đã duyệt 2026-11-30). Việc vẽ vào ERD cùng PQ-46 còn lại ở AGENTS §6.3 #13 (Bách).

- Theo owner từng service, rà cấu trúc pending/correlation của requester (Rating, Event Notification, PMS Integration), deadline và trạng thái phục hồi sau restart. Rà `booking_directory.request_fingerprint` cùng shard cố định theo `booking_id` ở PQ-46, và `request_response` của responder theo operation/nguồn với business key duy nhất, outcome terminal và dữ liệu để trả lại theo correlation của lần gửi hiện tại. Chi tiết tên bảng và cột chờ Bách và team duyệt.
- Rà version theo key của snapshot tại owner, đặc biệt version Booking tăng theo phòng cho inventory và version Account tiếp tục tăng khi đổi shard. Ghi cách projection lưu/so sánh version đã nhận và cách dọn projection cũ khi rebuild. Vị trí cấp generation, phạm vi fence và metadata cắt chuyển thuộc D15 cùng PQ-52.
- Vẽ phạm vi đã duyệt vào ERD cùng PQ-46, giữ ranh giới database-per-service và quy ước tham chiếu đã thống nhất theo Forum D01.

Rà thêm mốc publisher/outbox per-key, version marker cho key rời shard, counter poison record, quarantine và tham chiếu đối soát late response. Kiểm tác động của PMS quote lưu số khách và khả năng một số trường khách chỉ bắt buộc ở luồng CP theo payload chốt tại S1-16.

## 5. PQ-55 - Đối soát kết quả commit muộn với PMS

> [!success] Kết quả 2026-11-28
> ✅ CP đồng ý 2026-11-28, Tran Dinh Hai chấp nhận 4 điều kiện của CP; ✅ chốt cho M1 2026-12-02 (PMS contract phần 2 ([`pms-master` PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/6)) và phần 3 ([`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11)) merge 2026-12-02, draft 0.1, trạng thái Proposed). Kết quả: PMS trả CP `OUTCOME_UNKNOWN` (envelope `OK`) rồi gửi kết quả cuối qua `pms.booking.outcome` kèm `orderId`; CP không hỏi trạng thái; Booking Relay hỏi lại chủ phòng cùng khóa mỗi phút trong 30 phút, sau đó khoảng 10 phút một lần tới khi có trả lời (cả create và cancel); chủ phòng trả `BOOKING_NOT_FOUND` khi chưa tạo, không tạo gì sau `deadlineAt`, hủy theo khóa và ghi lại khóa đã hủy; `deadlineAt` tính riêng cho từng lần gửi của CP (tối đa 4 lần), lần thứ 4 hết hạn mà chưa chuyển thì PMS báo `FAILED`; khách tự quyết hủy hay chờ, CP chỉ hoàn tiền khi nhận outcome hủy hoặc `FAILED`; mọi máy đồng bộ NTP. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft\|bản nháp PMS contract §5]] · D11 §5 và D14 đã cập nhật theo kết quả này (PR #92, 2026-11-29)

Khi create đã commit gần deadline nhưng PMS hết resend hoặc restart trước khi nhận phản hồi, D18/S1-16 cần CP và Squad 10 xác nhận trạng thái hiển thị khi chưa biết kết quả, định danh và đường tra cứu hoặc đối soát outcome, quy tắc nhận response muộn, cùng bên chịu trách nhiệm hủy/nhả giữ chỗ và xử lý thanh toán. Chốt tuổi attempt, dung sai lệch đồng hồ và phần deadline truyền tiếp nếu hợp đồng đối tác hỗ trợ. Giữ mở khi chưa có đồng thuận. Cập nhật 2026-12-02: đã đồng thuận cho M1 ở PMS contract phần 2, 3. Thay đổi sau 2026-11-28: `deadlineAt` gửi chủ phòng là `sentAt` + 30 s, dung sai 5 s (D18-17); `BOOKING_NOT_FOUND` và lời từ chối một lần gửi lại chỉ là kết quả cuối khi có `keyClosed` (D18-20); trả lời của Squad 10 trong M1 không có cờ.

Tái dùng PQ-32 cho tên topic, correlation và lịch resend; PQ-33 cho cấu trúc/trường dữ liệu và rating; PQ-41 cho chiều thu tiền của CP; PQ-42 cho kênh gửi đề xuất. Ba cặp request/response nội bộ đã chốt ở D06 Q2, còn semantics bên ngoài do D18/S1-16 thống nhất.

## 6. PQ-61 - Đề xuất D07

> ✅ Đã chốt 2026-11-28: theo đề xuất; E4 giữ nguyên vì PP-LOGIN-M03, M04; E5 theo đề xuất (RFC 9700); E11 vẫn ở PQ-53. Chi tiết ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách|Đã chốt]].

| Điểm | Cần team trả lời |
|---|---|
| E3 | Đồng ý JWE bọc một JWT đã ký? Phương án nhẹ hơn: JWE đối xứng không chữ ký, chấp nhận mọi service giữ khóa đều tạo được token |
| E4, E5 | Đồng ý `revoked:sid`, `revoked:ready`, job ghi lại 10 s, khoảng 10 s khi refresh? |
| E6, E8 | Đồng ý đếm rate limit trong bộ nhớ và chỉ gửi lại khi chưa kết nối được? |
| E7, E10 | Đồng ý tự viết breaker theo instance và readiness không gồm DB? |
| E9, E12, E13 | Đồng ý credential Eureka theo service, tắt self-preservation, secret Gateway, khóa không đá phiên? |
| Con số | Ngưỡng, timeout trong [[technical-documents/sdd/01-edge-security-resilience\|SDD Edge]] dùng làm mặc định tới khi đo ở GĐ2? |
| ERD | Thêm index `refresh_token (revoked_at)`, không thêm cột (gộp PQ-54) |

**Design đã dùng đề xuất này:** D08 v2 (2026-11-26) ghi E3, E6, E7, E9, E12 vào mô tả box và nhãn, và dùng E4, E8, E10 trong truy vết, thảo luận của [[technical-documents/c4/02-container-provider-portal#2. Truy vết qua các container|sơ đồ backend container]]. Điểm nào không được duyệt thì sửa D08 (Excalidraw, SVG, chú thích cuối sơ đồ, đặc tả §2, §4) cùng đợt với D07.

## 7. PQ-58 - Đề xuất D09

> ✅ Đã chốt 2026-11-28: theo đề xuất; F1 vẽ theo quy ước tuần 3. Chi tiết ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách|Đã chốt]].

| Điểm | Cần team trả lời |
|---|---|
| F1 | Đồng ý vẽ mỗi nhóm module React là một container theo W3? Nếu không: một hộp SPA, chi tiết chuyển hết sang component diagram |
| F2, F7, F8 | Đồng ý gói theo tính năng, bốn headless, headless không biết service? |
| F3 | Đồng ý Vite, React, TypeScript, React Router, Redux Toolkit, Axios? |
| F4, F5, F6 | Đồng ý state tối thiểu, khóa refresh giữa các tab, `HttpUtil` chỉ tự thử lại `GET`? |
| F9 | Đồng ý polling 15 s, không socket? |
| F10 | Đồng ý URL backend đọc lúc khởi động? |

## 8. PQ-59, PQ-60 - Đề xuất D12, D13

> ✅ Đã chốt 2026-11-28: theo đề xuất. Chi tiết ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách|Đã chốt]].

| Điểm | Cần trả lời |
|---|---|
| B3 | Đồng ý backend trả `allowedActions` để frontend bật nút? |
| B4 | Đồng ý kết quả chưa biết thì đọc lại, không gửi lại? |
| B5 | Đồng ý bốn danh sách và chỉ archive khi `CONFIRMED` hoặc `CANCELLED`? |
| H2, H3 | Đồng ý headless nhận hàm tải thay vì service? |
| H5, H6 | Đồng ý cách xử lý trả lời muộn và giữ lựa chọn? |
| B7 (PQ-59) | Phần API đã chốt ở PQ-60 (Tran Nhat Minh xác nhận ở D10, 2026-11-26, xem [[technical-documents/c4/04-component-booking-service#4. API REST cho frontend (PQ-60)\|C4 L3 Booking Service §4]]); team chỉ còn duyệt cách frontend dùng API |

## 9. PQ-64, PQ-65 - Câu hỏi của D11

Phát sinh khi làm D11 ngày 2026-11-26 (plan consensus v3, Architect vòng 1). D11 ghi nhãn hai câu này, không tự chọn.

> ✅ PQ-65 đóng 2026-11-29: rating theo `providerId` (D18-2, Tran Dinh Hai 2026-11-28). PQ-64 đóng cùng ngày (D18-7).

| PQ | Câu hỏi | Lựa chọn | Hệ quả | Ai chốt |
|---|---|---|---|---|
| PQ-64 | Khi gói vừa kích hoạt, lấy `listing_snapshot` ở đâu? | (a) Lưu một publication chưa publish cho mỗi `pp.catalogue.listing-changed`, kể cả khi gói chưa hoạt động. (b) Đọc lại topic compact `pp.catalogue.listing-changed` từ đầu cho provider đó khi gói kích hoạt | (a) thêm bản ghi và trạng thái chờ gói; (b) không thêm bảng nhưng phải quét cả topic, chậm khi nhiều phòng | ✅ Tran Dinh Hai 2026-11-29 (D18-7): biến thể của (a), bảng bản sao riêng thay vì publication chờ gói |

Nguồn: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11 Walkthrough]] §2, §6; [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale\|Rationale 12]] §4.

## 10. PQ-63 - D15 (đã chốt 2026-11-28)

| Điểm | Kết quả (Team PP 2026-11-28 (PQ-63): Bách, Minh trả lời 2026-11-27, Tran Dinh Hai chốt các điểm được giao) |
|---|---|
| V4 | ✅ Đã chốt: theo [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09 GCP Observability]] (Tran Nhat Minh đề xuất 2026-11-27, Tran Dinh Hai chốt 2026-11-28); Team Meeting 2026-11-28 bỏ Prometheus, Grafana (#96). Không còn câu hỏi |
| V6 | ✅ Theo đề xuất; thêm circuit breaker theo instance ở Gateway cho service một instance |
| V7 | ✅ Theo đề xuất; CP đồng ý 2026-11-28 (K76, K77) |
| V8 | ✅ Theo đề xuất; giá ở PLAN-M2-01 PQ-107 |
| V9 | ✅ Theo đề xuất |
| V10 | ✅ Theo đề xuất (PLAN-M2-01 PQ-108) |
| V11 | ✅ Chỉ giữ bản backup ngoài GCP (V1); M2 không có quy trình dựng lại Máy 6. Phần D15 của PQ-52 không còn |
| V12 | ✅ Theo đề xuất; go/no-go ở PLAN-M2-01 PQ-109 |

Đã cập nhật sơ đồ (spec → sinh lại), walkthrough và Rationale 11 cùng đợt ngày 2026-11-28. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough\|D15 Walkthrough]].

## 11. PQ-66 - Favorite bị rút hoặc đổi ngày (đã chốt 2026-11-30)

Chọn **xóa dòng** lịch chưa publish. Xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách|Đã chốt]] và [[design-rationales/integration-design-rationales/05-event-favorite-withdrawal-reschedule-rationale|Rationale tích hợp 05]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging & Integration]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix#5. Lỗ hổng độ phủ và việc đề xuất|D01 - Lỗ hổng G01 → G11]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 PMS Shared Design]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/00-index|D05 Data Storage Strategy]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/00-index|PLAN-M1-01]]
