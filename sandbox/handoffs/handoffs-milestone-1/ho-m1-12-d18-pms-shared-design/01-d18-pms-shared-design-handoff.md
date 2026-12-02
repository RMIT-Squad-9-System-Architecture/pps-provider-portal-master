---
id: HO-M1-12
tags: [handoffs, milestone-1, pms, integration, pps]
aliases: [D18 Handoff, PMS Shared Design Handoff]
status: In Progress
created: 2026-11-28
---
# 🔗 D18 - Bàn giao PMS Shared Design

> [!abstract] Tóm tắt
> D18 có walkthrough, Rationale tích hợp 04 và bản nháp phần Provider Portals của PMS contract, trên nhánh `feature/hai/d18-S1-31` (tách từ `main` ngày 2026-11-28, sau PR #89). PM1 → PM13 được CP đồng ý ngày 2026-11-25. PQ-55 được CP đồng ý ngày 2026-11-28, Tran Dinh Hai chấp nhận 4 điều kiện; D18-1 → D18-4 do Tran Dinh Hai chốt cùng ngày. Squad 10 chưa review gì. D18 không sửa tài liệu của người khác; việc cần họ cập nhật ở §5.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-12-d18-pms-shared-design/00-index|HO-M1-12]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/01-pms-shared-design-walkthrough|D18 Walkthrough]]

## 1. Đã làm

| Tài liệu | Nội dung |
|---|---|
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/01-pms-shared-design-walkthrough\|Walkthrough D18]] | Module và host, dữ liệu, Kafka, publish phòng, booking đối tác, khi chưa biết kết quả, tiền, rating, gói, mock, độ phủ requirement, vấn đáp |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft\|Bản nháp PMS contract]] | Phần Provider Portals (tiếng Anh): 12 topic, payload, lỗi, đối soát, `PARTNER_COLLECTED`, gia hạn |
| [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale\|Rationale tích hợp 04]] | Lý do PQ-55, D18-1 → D18-4 và các phương án đã loại |
| Sổ câu hỏi | PQ-31 → 34, 36, 41, 42 ghi "CP đồng ý 2026-11-25"; PQ-55 sang Đã chốt (chờ Squad 10); PQ-57 đặt lại dòng đã chốt |

## 2. Đã chốt (không mở lại khi review)

| # | Kết quả | Ai chốt |
|---|---|---|
| PQ-55 | `OUTCOME_UNKNOWN`; đối soát cùng khóa mỗi phút trong 30 phút rồi khoảng 10 phút một lần; `deadlineAt` từng lần gửi; hủy theo khóa; hoàn tiền chỉ khi `CANCELLED` hoặc `FAILED` | CP 2026-11-28 (K81 → K85), Tran Dinh Hai chấp nhận |
| D18-1 | Hủy khi create đang chạy: `BOOKING_IN_PROGRESS`, `retryable` true | Tran Dinh Hai 2026-11-28 |
| D18-2 | Rating đối tác theo `providerId` | Tran Dinh Hai 2026-11-28 |
| D18-3 | Gia hạn trước trong 30 ngày cuối bằng gói nối tiếp | Tran Dinh Hai 2026-11-28 |
| D18-4 | `PARTNER_COLLECTED` viết vào contract theo PQ-13, PQ-43 | Đã chốt từ trước |
| D18-5 | Hủy khi chưa biết kết quả nhận `BOOKING_NOT_FOUND` → outcome `CANCELLED` cho CP (`bookingId` `null`); ✅ Team 18 xác nhận 2026-11-30 (`trandat1305`, `pms-master` PR #6) | Tran Dinh Hai 2026-11-29, theo câu hỏi của Bách |
| D18-6 | Vòng đối soát ghi log mỗi lần hỏi lại; cảnh báo từ log khi một khóa chờ quá 30 phút | Tran Dinh Hai 2026-11-29, theo đề nghị của Bách |
| D18-7 | PMS Integration giữ ba bản sao provider, branch, phòng đã bật chia sẻ (đóng PQ-64) | Tran Dinh Hai 2026-11-29 (Bach giao ERD, data model) |
| D18-8 | Báo giá đối tác lưu chung `booking_quote` | Tran Dinh Hai 2026-11-29 |
| D18-9 | Từ chối hủy khi đã qua `checkOut` (`BOOKING_ENDED`) | Tran Dinh Hai 2026-11-29 |
| D18-10 | Giữ `BOOKING_NOT_FOUND` | Tran Dinh Hai 2026-11-29 |
| D18-11 | Booking Relay xóa thông tin khách khi có kết quả cuối | Tran Dinh Hai 2026-11-29 |
| D18-12 | Bản ghi thanh toán, `NOT_DUE` khi bị từ chối hoặc bị hủy | Tran Dinh Hai 2026-11-29 |
| D18-13 | Mỗi lượt tạo booking kết thúc bằng đúng một `CREATE_RESOLVED` (đồng ý K88 của CP); cần trả lời trên `pms-master` PR #6 | Tran Dinh Hai 2026-11-30 |
| D18-14 | Create quá `deadlineAt` mà chưa có dòng: lưu dòng khóa đã đóng rồi mới trả `BOOKING_NOT_FOUND`; SM-17, field guide 05 §3.4, D11 §4, §5 đã sửa, chờ Luong Chi Bach và Minh review | Tran Dinh Hai 2026-11-30 |
| D18-15 | `pms.booking.outcome` giữ tin ít nhất 7 ngày; Booking Relay lưu outcome đã gửi (không giữ chữ tự do) và gửi lại cùng `outcomeId` khi bên đặt yêu cầu | Tran Dinh Hai 2026-11-30 |
| D18-16 | Một đơn mua gói chờ trả tiền cho mỗi provider; bấm mua lại mở lại đơn đó. SM-14, field guide 05 §3.1, D11, D14 đã sửa, chờ Luong Chi Bach và Minh review | Tran Dinh Hai 2026-11-30 |
| D18-17 | `deadlineAt` gửi cho chủ phòng = `sentAt` + 30 s, dung sai lệch giờ 5 s; PMS vẫn chỉ chuyển lần gửi còn trong 10 s. Bản nháp contract, walkthrough §4, §7, Rationale tích hợp 04 đã sửa; SM-17 và D11 chờ owner (§5) | Tran Dinh Hai 2026-11-30 (đồng ý đề xuất của Team 18) |
| D18-18 | `BOOKING_NOT_FOUND` chỉ là kết quả cuối khi chủ phòng bảo đảm không create nào còn commit được: PP Squad 9 có (D18-14), với PP Squad 10 thì đối soát tiếp | Tran Dinh Hai 2026-11-30 (theo K90 của Team 18) |
| D18-19 | Gửi lại outcome bằng tay tra theo `squadCode` và `orderId`; không thấy thì báo rõ một trong ba trường hợp, không câu nào làm bên đặt tự hoàn tiền. Bổ sung 2026-12-01: người nhờ phải có trong danh sách của squad (GitHub và Teams); issue chỉ ghi `squadCode`, chi tiết đơn qua chat riêng Teams | Tran Dinh Hai 2026-11-30 (trường hợp thứ ba theo Team 19); bổ sung kiểm quyền 2026-12-01 (Team 19 yêu cầu) |
| D18-20 | `BOOKING_NOT_FOUND` có `error.details.keyClosed` = `true` là kết quả cuối; PP Squad 9 luôn gửi; phần 3 của PMS contract ở [`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11). Cũng áp cho lệnh hủy tới trước create: Booking Relay chỉ báo `CANCELLED` (`bookingId` `null`) khi `BOOKING_NOT_FOUND` có cờ; không cờ, không trả lời hay `BOOKING_IN_PROGRESS` thì lệnh hủy vẫn chờ, đối soát tiếp, không hoàn tiền (Team 19 yêu cầu 2026-12-01). Create còn chưa có kết quả khi đó kết thúc bằng `FAILED` với `failureCode` `CANCELLED`, không phải `NOT_CREATED`; create đã `CREATED` thì giữ (Team 18 đề xuất, Team 19 ủng hộ, 2026-12-01). Cờ áp cho cả lời từ chối create (ví dụ `SUBSCRIPTION_INACTIVE` cho một lần gửi lại): lời từ chối một lần gửi lại của khóa đã chuyển đi chỉ là kết quả cuối khi có cờ, không có thì Booking Relay đối soát tiếp; PP Squad 9 luôn gửi vì lưu dòng `REJECTED` trước khi trả lời (Team 18, Team 19 yêu cầu; `pms-master` PR #11, commit `c8b51d9`). | Tran Dinh Hai 2026-12-01 |

## 3. Còn chờ

| Việc | Ai | Ghi chú |
|---|---|---|
| Xác nhận PM1 → PM13, PQ-55, bản nháp contract | Squad 10 | Cuộc họp hai squad (PMS plan 0.1 §10) |
| Team nào của Squad 10 làm Listing Publication, Rating Sharing; mở mạng cho Máy 5; ai tạo topic trên mỗi broker | Squad 10, Squad 9 | PMS plan 0.1 §10 |
| Duyệt 8 điểm đầu bản nháp contract (`squadCode`, `source`, tên lỗi, 30 ngày, …) | Bách, khi review PR D18 | Bách review lần 1 ngày 2026-11-29 (PR #100): đã sắp lại bảng, sửa tóm tắt, bỏ danh sách trùng (chỉ giữ ở §5), viết rõ T1, thêm D18-5, D18-6 · ✅ Đủ 8 điểm: Bách đồng ý, điểm 5 xác nhận 2026-11-30 (Tran Dinh Hai ghi lại) |
| Xác nhận outcome `CANCELLED` khi hủy nhận `BOOKING_NOT_FOUND` (D18-5) | CP (Team 18) | ✅ Team 18 xác nhận 2026-11-30 (`trandat1305`, `pms-master` PR #6) |
| Sửa phần Booking và PMS plan theo D18-14, D18-15; đặt thời hạn giữ `pms.booking.outcome` ít nhất 7 ngày trên broker của mình | CP (Team 18); Squad 10 trên broker của họ | Danh sách gửi Lam soạn 2026-11-30; ⏳ chờ Team 18, Squad 10 |
| Tạo alert policy từ log cho khóa treo (D18-6) trên project C | Chủ tài khoản C, CP đồng ý | Máy 5 thuộc tài khoản C (CP K79, HO-M1-11 §4); chủ tài khoản C còn chờ PQ-105 |
| Review Team 17 cho PMS plan 0.1 | ✅ Đã gửi Lam 2026-11-28 | |
| Booking đã tạo trước khi gói PMS hết hạn có được đi tiếp không (PM11) | Giảng viên | Nên hỏi nếu có dịp. Phần phòng ngừng truy cập khi hết gói đã được xác nhận ([[assignment-requirements/forum-qna/discussion-03/03-interpretation\|Forum D03]]) |

## 4. Việc tiếp theo

1. Bách review bản nháp trong PR D18. Sau đó đưa phần Provider Portals vào PMS contract để Team 18 và Squad 10 review. Mỗi squad giữ một bản (Forum D02).
2. Kiểm commit `c15733d` của Lam trên `pms-master` PR #3 (PQ-55 trong PMS plan §5): nội dung khớp D18; plan ghi `NOT_FOUND`, PP đã chốt `BOOKING_NOT_FOUND` (2026-11-29), nhờ Lam sửa chữ này. ✅ Lam đã sửa; `pms-master` PR #3 merge 2026-11-30 (`20ace2c`).
3. Mang PQ-55 và D18-1 → D18-4 vào cuộc họp với Squad 10, nói rõ quy tắc áp cho cả hai chiều.
4. Dựng mock Squad 10 cho phần PP (Listing Publication dự phòng) ở M2 nếu Squad 10 trễ.

## 5. Đề nghị cập nhật tài liệu của người khác

D18 không sửa tài liệu của Minh, Bách. Các chỗ dưới đây đang lệch với D18; đề nghị owner cập nhật hoặc phản hồi:

| Tài liệu (owner) | Đề nghị | Theo |
|---|---|---|
| Field guide 05 §3.5 `partner_rating_snapshot` (Bách) | ✅ Đã làm ở PR #102 (ERD v0.2.1, 2026-11-29). Bỏ `FK publication_id`, thêm `RF provider_id`; một dòng cho mỗi `provider_id` và `partner_squad_code`, giữ bản `as_of` mới nhất | D18-2 |
| Field guide 05 §2 (Mermaid), §4 quan hệ m7 (Bách) | ✅ Đã làm ở PR #102 (ERD v0.2.1, 2026-11-29). m7 thành `provider_account` (stub) → `partner_rating_snapshot`, 1 : 0..N, nét đứt (`RF`) | D18-2 |
| ERD 05 và ERD tổng, Excalidraw (Bách) | ✅ Đã vẽ lại m7 từ stub `provider_account` ở ERD v0.2.1 (PR #102, 2026-11-29); không làm bản v03 riêng | D18-2 |
| Field guide 05 §3.1, m1 (Bách) | ✅ Đã sửa 2026-11-29 (Luong Chi Bach nhờ Tran Dinh Hai sửa; chờ Bach review PR). Không đổi bảng; ghi một provider có tối đa một gói nối tiếp chưa tới ngày hiệu lực | D18-3 |
| SM-14 (Bách) | ✅ Đã sửa 2026-11-29 (Luong Chi Bach nhờ Tran Dinh Hai sửa; chờ Bach review PR). T1 cho mua gói khi gói hiện tại còn 30 ngày hoặc ít hơn và chưa có gói nối tiếp; T2 gói nối tiếp `valid_from` = `valid_to` cũ + 1 ngày; định nghĩa "đang hiệu lực" = `ACTIVE` và hôm nay trong `valid_from` → `valid_to`; T4 không gỡ phòng khi có gói nối tiếp đã trả tiền. Bổ sung so với đề nghị ban đầu: T4 cũng không từ chối booking mới khi có gói nối tiếp; T2 của gói nối tiếp gửi lại phòng qua SM-16 T3 | D18-3 |
| SM-17 (Bách) | ✅ Đã làm ở PR #100 (Bách nhờ Hải, 2026-11-29): T6b, T8, T1c, T1d và guard mới của T1, chi tiết ở §5.1 | D18-1, PQ-55 |
| D11 §6, đặc tả C4 05 dòng 87, Rationale 12 dòng 77 (Minh, PR #92) | ✅ Đã làm ở PR #92 (vào `main` 2026-11-29). Bỏ ghi chú "khóa rating đang lệch"; §6 bước 2 giữ bản mới nhất theo provider và squad đối tác. Sơ đồ C4 05 không cần đổi | D18-2 |
| D11 §1, §4, §7, đặc tả C4 05 §3, D14 walkthrough WT-07, WT-10, Rationale 12 D11-7 (Minh) | ✅ Đã sửa 2026-11-30 trong PR #105 (Tran Dinh Hai sửa, chờ Tran Nhat Minh review); không đổi sơ đồ. PMS Scheduler chỉ gỡ phòng khi provider không có gói nối tiếp đã trả tiền; khi gói nối tiếp được thanh toán, Publication Service gửi lại listing với `subscriptionValidTo` mới | D18-3 |
| D11 §5 "Commit muộn" (Minh, PR #92) | ✅ Đã làm ở PR #92 (vào `main` 2026-11-29). Đoạn "chờ CP và Squad 10 thống nhất ở D18" đổi thành trỏ tới kết quả PQ-55 | PQ-55 |
| [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09]] (Minh) | ✅ 2026-11-30 (chờ Minh review). Thêm nguồn cảnh báo từ log thứ ba bên cạnh DLT và outbox: dòng log hỏi lại của Booking Relay có thời gian chờ quá 30 phút | D18-6 |
| Sổ PQ trong PR #92 (Minh) | ✅ Đã làm ở PR #92 (vào `main` 2026-11-29). PQ-65 (trước là PQ-63) chuyển sang Đã chốt theo D18-2 | D18-2 |
| SM-17 T1 (Bách) | ✅ Tran Dinh Hai sửa 2026-11-30 trong PR #121 (Luong Chi Bach giao toàn quyền phần PMS cho Tran Dinh Hai), chờ Bách review: guard "chưa qua `deadlineAt`" đổi dung sai lệch đồng hồ từ 2 s thành 5 s; `deadlineAt` từ PMS nay là `sentAt` + 30 s. Không đổi bước chuyển hay bảng | D18-17 |
| D11 §4 dòng "Create tới khi đã qua `deadlineAt`" (Minh) | ✅ Tran Dinh Hai sửa 2026-11-30 trong PR #121, chờ Tran Nhat Minh review: "dung sai lệch đồng hồ 2 s" thành 5 s. Không đổi component hay sơ đồ | D18-17 |
| SM-17 T1c, T1d, T8, T8b (Bách) | ✅ Tran Dinh Hai sửa 2026-12-01 (quyền phần PMS Luong Chi Bach giao), chờ Bách review: mọi `BOOKING_NOT_FOUND` của chặng PMS kèm `error.details.keyClosed` = `true` | D18-20 |
| Đặc tả C4 05 §3, §4; C4 09 (S5, S6); catalog Kafka `01-pp-kafka-message-catalog` (Minh) | ✅ Tran Dinh Hai sửa 2026-12-01 trong PR #127, chờ Tran Nhat Minh review (nhánh D20 của Minh cho Forum D07 không đụng ba file này nên làm luôn): mã PMS-API-10 → PMS-API-16 ở C4 05 §4, C4 09 S5, S6 và catalog §6; `INVALID_LISTING` ở SM-16 T6 và S6; `keyClosed` ở SM-17 T1b, T2b, T8, T8b, S5 và bảng lỗi của catalog. Không đổi topic, component hay sơ đồ | D18-20, [`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11) |

### 5.1. SM-17: đề nghị chi tiết

Đề nghị owner D04 thêm vào [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-17 PMS forwarded booking|SM-17]]. T1b hiện có giữ nguyên: phòng chưa `PUBLISHED` hoặc gói hết hạn thì `REJECTED` và trả lỗi.

| # | Từ | Sự kiện | Guard | Đến | Hành động | Nguồn |
|---|---|---|---|---|---|---|
| T1 (thêm guard) | `[*]` | Create request từ PMS | Chưa có dòng cho `pms_booking_id`, chưa qua `deadlineAt` (dung sai lệch đồng hồ 5 s, D18-17; trước là 2 s), cùng các guard T1 hiện có | `RECEIVED` | Như T1 hiện có | PQ-55 |
| T1c | `[*]` | Create request từ PMS | Chưa có dòng cho `pms_booking_id` và đã qua `deadlineAt` | Không tạo dòng | Không tạo booking; trả `BOOKING_NOT_FOUND` (`retryable` false) | PQ-55 |
| T1d | Trạng thái hiện có của dòng | Create request từ PMS với khóa đã có dòng (gửi lại) | Dòng đã có cho `pms_booking_id` | Giữ trạng thái | Không tạo booking thứ hai. Dòng `CANCELLED` từ T8 (`booking_id` `NULL`): trả `BOOKING_NOT_FOUND`. Dòng còn `RECEIVED`: xử lý như T7. Trạng thái khác: trả kết quả đã lưu | PQ-55 |
| T6b | `RECEIVED` | Cancel request từ PMS | Create của cùng `pms_booking_id` chưa có kết quả | Giữ `RECEIVED` | Trả `BOOKING_IN_PROGRESS`, `retryable` true | D18-1 |
| T8 | `[*]` | Cancel request từ PMS | Chưa có dòng nào cho `pms_booking_id` | `CANCELLED` (`booking_id` để `NULL`) | Ghi lại khóa đã hủy, trả `BOOKING_NOT_FOUND` | PQ-55 |

T8 lưu một dòng không có dữ liệu booking. Luong Chi Bach chọn ngày 2026-11-29: 9 cột của `pms_forwarded_booking` cho `NULL`, kèm `CHECK` bắt buộc có giá trị khi `status` khác `CANCELLED` hoặc `booking_id` khác `NULL`. Tran Dinh Hai sửa ở PR #100: SM-17, field guide 05 §3.4, ERD 05 và hình tổng.

Ngày 2026-11-30, D18-14 sửa T1c, T1d và thêm T8b: T1c cũng lưu một dòng như T8. Bảng trên là bản đề nghị ngày 2026-11-29; bản đang dùng ở SM-17.

## 6. Design nào dùng gì

| Design | Dùng từ D18 |
|---|---|
| D11 (Minh) | Topic và payload ở bản nháp contract; PQ-55, D18-1 → D18-3 |
| D14 (Minh) | Luồng booking đối tác và đối soát (walkthrough §6, §7) |
| D04, ERD v0.2.1 (Bách) | §5 ở trên |
| D17 (Minh) | Trade-off ở Rationale tích hợp 04 §4 và câu vấn đáp ở walkthrough §14 |

## 7. Đề nghị cập nhật sau Forum D03 (2026-11-29)

Giảng viên đã trả lời PQ-01, PQ-03, khớp cách hiểu của nhóm ([[assignment-requirements/forum-qna/discussion-03/03-interpretation|Forum D03]]). Không đổi thiết kế. Đề nghị owner cập nhật:

| Tài liệu (owner) | Đề nghị |
|---|---|
| D01 anomalies A04, A09; index, lecturer messages (Luong Chi Bach) | Đổi "chờ thầy", "chốt theo CP" thành ✅ giảng viên xác nhận (Forum D03) |
| D11 walkthrough, dòng nhắc Forum D03 Q1 "giảng viên chưa trả lời" (Tran Nhat Minh) | ✅ 2026-11-30 (chờ Minh review). Ghi giảng viên đã xác nhận; booking đã nhận vẫn theo cách hiểu PM11 |
| Report M1, chương 02 Assumptions (Luong Chi Bach) | PQ-01, PQ-03 viết như requirement đã làm rõ; ghi escrow là bonus ở Milestone 1 |
| `assignment-requirements/` (cả team) | Repo còn PP SRS v1.0 và Common Requirements v1.0; giảng viên đã đăng bản sửa đổi (PP SRS v1.2, Common v1.1), `pms-master` đã thay ở PR #4 |

## 8. Đề nghị cho message nội bộ và design của Minh (D18-7, D18-8, 2026-11-29)

Kiểm luồng ngày 2026-11-29 cho thấy message nội bộ trong catalog Kafka chở thiếu trường mà contract PMS cần (đặt phòng không chạy được trọn đường). D06 §6 của catalog đã ghi các trường đủ sẽ xác nhận ở D18. Đây là đề nghị, D18 chưa sửa tài liệu của Minh. Bảng truy từng trường: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/05-pms-field-trace|Truy vết trường]]. Ngày 2026-11-30 Tran Dinh Hai sửa hộ các dòng có ✅; các dòng còn lại chưa làm. Sơ đồ C4 05, D14 S6 và nhãn D03 View 2 sửa cùng ngày.

| Message / tài liệu | Cần thêm hoặc đổi |
|---|---|
| `pp.account.provider-changed` | ✅ 2026-11-30 (chờ Minh review). Thêm group `pp-pms-main` (PMS Integration). PMS Integration không lưu `payee`; cân nhắc BE-M05 vì event có chở trường này |
| `pp.catalogue.branch-changed` | ✅ 2026-11-30 (chờ Minh review). Thêm group `pp-pms-main`; thêm `cityName` vào payload; ví dụ `cityCode` `VNSGN` sửa thành `VN-SGN` |
| `pp.pms.quote.request` | ✅ 2026-11-30 (chờ Minh review). Bỏ `adults`, `children` khỏi bắt buộc: request báo giá của hai squad không có |
| `pp.pms.quote.response` | ✅ 2026-11-30 (chờ Minh review). Thêm `checkIn`, `checkOut`, `nights`, `quantity`, `pricePerNight`, `subtotal`; Booking lưu báo giá `source = PMS_PARTNER` |
| `pp.pms.booking-create.request` | ✅ 2026-11-30 (chờ Minh review). Thêm `checkIn`, `checkOut`, `quantity`, `adults`, `children`, `guest.fullName`, `guest.email`, `guest.phone`, `guest.countryCode` (thay `displayName`), `payment.amount`, `payment.capturedAt`. Khi sửa: `payment` mang `mode`, `status`, `amount`, `capturedAt`; **không** thêm `requestingSquadCode` vì Booking không có cột lưu, mã squad ở lại PMS Integration |
| `pp.pms.booking-create.response` | ✅ 2026-11-30 (chờ Minh review). Thêm `roomId`, `checkIn`, `checkOut`, `quantity`, `adults`, `children`, `total`, `cancelledBy`, `cancellationReason`, `createdAt`, `updatedAt`; mã lỗi theo contract §5.2 |
| `pp.pms.booking-cancel.request` / `.response` | ✅ 2026-11-30 (chờ Minh review). Request thêm `cancelledBy`, `reason`; response như create response, mã lỗi gồm `BOOKING_ENDED` |
| `pp.booking.status-changed` | ✅ 2026-11-30 (chờ Minh review). Thêm `cancelledBy`, `reason` |
| D06 §3, §8 và catalog | ✅ 2026-11-30 (chờ Minh review). Cập nhật bên nghe và ACL của `pp-pms` |
| D03 §bảng event | ✅ 2026-11-30 (chờ Minh review). Thêm PMS Integration vào bên nghe provider và branch |
| D05 | ✅ 2026-11-30 (chờ Minh review). Ba bảng mới ở PMS Integration DB; tính lại CPU Máy 6 §3.2 (AGENTS §6.4) |
| D11 §1, §2, đặc tả và hình C4 05, Rationale 12, HO-M1-09 | ✅ Chữ và hình C4 05 sửa 2026-11-30, thêm Listing Source Replica (D11-10; chờ Minh review). Listener cho provider và branch, ba domain model bản sao, luồng gửi lại; bỏ PQ-64 còn mở |
| D14 S6 | ✅ Walkthrough D14, hình S6 và note C4 09 sửa 2026-11-30 (chờ Minh review). Nguồn của dữ liệu đăng phòng |
| D08 đặc tả | ✅ 2026-11-30 (chờ Minh review). PMS Integration nhận thêm provider và branch qua Kafka |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-12-d18-pms-shared-design/00-index|HO-M1-12]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 Index]]
- [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale|Rationale tích hợp 04]]
- [[sandbox/status-tracking|Status Tracking]]
