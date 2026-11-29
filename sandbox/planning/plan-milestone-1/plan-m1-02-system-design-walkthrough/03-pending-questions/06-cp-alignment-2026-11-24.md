---
id: PLAN-M1-02
tags: [planning, milestone-1, design-walkthrough, pending-questions, customer-portal, integration, contract, pps]
aliases: [CP Alignment 2026-11-24, Phản hồi CP về walkthrough D01 - D04, CP Design Alignment]
status: Active
created: 2026-11-24
---
# 🔄 Phản hồi của CP về walkthrough D01 → D04 (2026-11-24)

> [!abstract] Tóm tắt
> Ngày 2026-11-24 team CP đọc walkthrough D01 → D04 của PP (D04 lấy từ nhánh `feature/bach/design-d04`, commit `ddfa7ac`) và trả lời trong note `sandbox/planning/plan-milestone-1/06-pp-design-alignment.md` của CP vault. Note này ghi lại từng điểm CP trả lời (C1 → C10), đề nghị PP sửa (P1 → P4), bản nháp sửa contract (X1 → X11) và điểm còn mở (O1 → O4), kèm **PP đã xử lý thế nào**. Hai điểm lệch được người dùng chốt cùng ngày: **D2 đổi sang phương án A** (release escrow vào ngày check-in, theo CP) và **nhận P1** (URL ảnh công khai). Kết quả: đóng PQ-06, PQ-07, PQ-08, PQ-10; phát sinh PQ-37 (đã chốt), PQ-38, PQ-39 (việc PP), PQ-40, PQ-41 (việc CP). Trạng thái hiện tại xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Sổ câu hỏi]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/05-d04-decision-analysis|Phân tích D04]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Nguồn và quy tắc đối chiếu]] |
| 2 | [[#2. Câu trả lời của CP (C1 → C10)]] |
| 3 | [[#3. CP đề nghị PP sửa (P1 → P4)]] |
| 4 | [[#4. Bản nháp sửa contract của CP (X1 → X11)]] |
| 5 | [[#5. Điểm còn mở phía CP (O1 → O4)]] |
| 6 | [[#6. Ghi chú về vault PP (CP §8)]] |
| 7 | [[#7. Tài liệu PP đã sửa cùng đợt]] |

## 1. Nguồn và quy tắc đối chiếu

| Hạng mục | Nội dung |
|---|---|
| Nguồn CP | CP vault, `sandbox/planning/plan-milestone-1/06-pp-design-alignment.md` (2026-11-24); quyết định chính thức CP K45, K46, K47 trong Decisions Log của CP (PR #79), data model review-service (PR #74) |
| Contract dùng để đối chiếu | Repo `8knights-squad-room-scanner-api-contract` (CP gọi theo tên mới trên GitHub `squad-9-room-scanner-api-contract`; remote cũ vẫn chuyển hướng): nhánh `feature/contract-1.0.0` (PR #3, commit `603ece4`) và working tree của PP trên `main` (draft 0.2.1, **chưa commit**) |
| Quy tắc | CP cùng squad: PP + CP chốt luôn, không xếp vào "chờ" ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Cách dùng]]). Chỗ CP chọn khác PP thì hỏi người dùng (AGENTS §1) |
| Người dùng chốt (2026-11-24) | D2 → theo CP (phương án A); P1 → nhận |

## 2. Câu trả lời của CP (C1 → C10)

| # | Điểm PP chờ | CP trả lời | PP xử lý | PQ |
|---|---|---|---|---|
| C1 | Ký hiệu ERD chung (S1-14, HO-M1-03 "Gửi team CP" mục 1 → 3) | Nhận **toàn bộ** HO-M1-03: crow's foot, cột khoá `PK FK UK SK RF`, `ENUM(...)` đủ giá trị và đúng tên `01-shared-types.md`, bảng snake_case số ít, `archived_<tên>`, `outbox_message` / `processed_message`, stub xám ngoài boundary (CP K45) | ✅ Đóng PQ-07; Rationale §4 "CP đồng ý ký hiệu" → ✅; HO-M1-03 handoff thêm cột "CP trả lời" | PQ-07 |
| C2 | Tên bảng trong stub | Stub của CP dùng tên bảng thật của PP (`provider_account`, `reservation`, `room_listing`). CP gửi tên bảng của mình khi xong data model để PP đổi stub `customer`, `order`, `review`, `event_favorite`; review-service đã dùng `review` | Ghi vào D16; việc đổi stub làm khi CP gửi tên (gắn S2-04) | PQ-40 |
| C3 | Công cụ vẽ (D4) | **Cả squad dùng Excalidraw**; Dat (CP T05) ghép bản gộp bằng cách chép ERD của PP rồi thay stub, Bach review trên PR, S2-04 của PP gắn cùng PR (CP K46) | ✅ Sửa R14, ERD Conventions B10, D16 index, Phân tích D04 §4 | PQ-07 |
| C4 | Khách huỷ sau khi escrow release (D2) | Chọn **phương án A**: escrow giữ tới ngày check-in, job release đầu ngày check-in theo múi giờ branch, hoặc release ngay khi duyệt vào/sau ngày đó; huỷ trước check-in luôn refund | ✅ **Người dùng chốt theo CP**, thay phương án B. Sửa R13, R13a, SM-08/09/10/11, field guide Booking, Terms, D03 luồng booking, Phân tích D04 §2. Không còn lỗi 409 mới → PQ-08 bỏ | PQ-08 |
| C5 | Danh sách `cityCode` | Duyệt đủ 12 mã: `VN-HAN`, `VN-SGN`, `VN-DAD`, `VN-HUI`, `VN-DLI`, `VN-PTO`, `TH-BKK`, `TH-CNX`, `TH-HKT`, `TH-KBV`, `TH-URT`, `TH-CBI` | ✅ Khớp [[design-rationales/geography-design-rationales/03-administrative-division-model#3. Danh sách city đề xuất\|Geo Model §3]]; ghi đã đóng | - |
| C6 | Payment gateway | PayPal sandbox | Đã đóng từ trước (D02 C4) | - |
| C7 | Một Kafka broker dùng chung | Đồng ý một broker trên Máy 4; CP cũng ghi outbox trước khi publish | Đã đóng (Q-D03-5). Topic nội bộ của PP đã có tiền tố `pp.` khớp X11 | - |
| C8 | Bảng gom nước vào shard | Hai portal **không cần dùng chung**, mỗi bên shard tài khoản của mình; owner identity-service của CP có thể dùng lại bảng của PP | ✅ Đóng PQ-10 (phần CP). Quy tắc chọn shard của PP giữ ở Geo Model §5, chi tiết vật lý vẫn ở PQ-21, PQ-22 | PQ-10 |
| C9 | Chỉ escrow, bỏ return payout | CP cũng chỉ dùng escrow ở Ultimo cho tới khi thầy trả lời thread 5; nếu thầy bắt có luồng Medium thì hai team cùng thêm lại | Khớp giả định PQ-03. ✅ Đóng 2026-11-25; thầy trả lời khác thì mở lại | PQ-03 |
| C10 | SSO provider | Owner identity-service của CP chọn ở kickoff, nghiêng về Google | Giữ PQ-11 mở, ưu tiên thấp | PQ-11 |

## 3. CP đề nghị PP sửa (P1 → P4)

| # | Đề nghị | PP xử lý | PQ |
|---|---|---|---|
| P1 | Trả URL ảnh phòng và logo **công khai, không hết hạn** thay cho URL có chữ ký 1 giờ; vẫn chỉ lưu object key | ✅ **Người dùng nhận.** Sửa R5 (D04 rationale), SD11, D03 R9 + bảng `object_storage` + luồng upload, D04 walkthrough, field guide 01/02/03, ERD Conventions, C4 L1, DevOps registry (`R2_SIGNED_URL_TTL` → `R2_ROOM_IMAGES_PUBLIC_URL` / `R2_PROVIDER_LOGOS_PUBLIC_URL`). Ghi chú trên 4 file ERD Excalidraw ("presigned GET URL, valid 1 h") **chưa sinh lại** | PQ-38 |
| P2 | Đổi thời điểm release theo C4 (SM-09 T2 do job ngày check-in kích hoạt; luồng đặt phòng D03) | ✅ Đã sửa SM-09 T2, SM-08 T2, D03 bảng luồng "CP đặt phòng + escrow" | - |
| P3 | Luật cho lễ tân huỷ booking sau khi tiền đã release | ✅ Chốt ở PQ-37: từ ngày check-in, lễ tân chỉ huỷ được khi escrow còn `HELD` / `FAILED`; đã `RELEASE_PENDING` / `RELEASED` thì PP FE khóa nút huỷ | PQ-37 |
| P4 | **Chưa commit** draft 0.2.1 riêng; đưa vào PR #3 khi thiết kế ổn định (K18) | ✅ Nhận: working tree contract của PP giữ nguyên, không mở PR riêng. Đổi PQ-09 thành "đối chiếu 0.2.1 với bản nháp X1 → X11 rồi đưa vào PR #3" | PQ-09 |

## 4. Bản nháp sửa contract của CP (X1 → X11)

CP chưa sửa file nào. Cột "Đối chiếu" so với working tree 0.2.1 của PP và nhánh `feature/contract-1.0.0`.

| # | Chỗ sửa | Đối chiếu của PP | Kết luận |
|---|---|---|---|
| X1 → X4 | Release vào ngày check-in: dòng Approve, bước 3 "Escrow operations", ví dụ PP-API-11, bảng outcome của CP | Khớp R13 mới. Contract 1.0.0 vẫn ghi "Ultimo: escrow **release** to the provider" ở dòng Approve và "Receptionist approves" ở bước 3 | ✅ Nhận, đưa vào PR #3 |
| X5 | Ghi rõ squad chỉ gửi `ESCROW` ở Ultimo; giữ `DIRECT`, `RETURN_PAYOUT`, `payoutReceiver` cho Medium; không thêm `payee` vào PP-API-06 | Khớp giả định PQ-03 / C9. `payee` vẫn có trong `booking_quote` của PP (nội bộ, release tới provider) - không ảnh hưởng contract | ✅ Nhận; xem lại nếu thầy trả lời O1 khác |
| X6 | `logoUrl`, `imageUrls`: "Public URL ... does not expire" | Khớp P1 | ✅ Nhận |
| X7 | Ghi đủ 12 city ở PP-API-01, bỏ mục mở "The list of cities" | Khớp C5 | ✅ Nhận |
| X8 | `VN-VTR` → `VN-PTO` trong ví dụ và test TC-06 | Geo Model dùng `VN-PTO` | ✅ Nhận |
| X9 | Bỏ `origin`, `includePartnerPlatforms` và kiểu `Origin` | CP hiểu nhầm một phần: working tree 0.2.1 của PP **đã bỏ** `origin` và `includePartnerPlatforms` khỏi response của PP; chỉ còn giữ kiểu `Origin` trong `01-shared-types.md` làm đề xuất cho schema listing của PMS contract | 🟡 Đề xuất: nhận bỏ hẳn kiểu `Origin` khỏi contract squad, chuyển sang PMS contract (S1-16) - PQ-09 |
| X10 | City list giữ trong bộ nhớ 24 h, search page Redis 60 s | Đúng câu PP đã sửa trong working tree | ✅ Đã có |
| X11 | Topic chung `rs.`, nội bộ `cp.` / `pp.`, SASL không truy cập topic nội bộ team kia; một broker Máy 4 | Topic nội bộ của PP đã dùng `pp.` (D03 bảng topic, SM-07, SM-17) | ✅ Nhận; ACL đưa vào D06 / D07 |

## 5. Điểm còn mở phía CP (O1 → O4)

| # | Điểm | Ở PP | Ghi chú |
|---|---|---|---|
| O1 | Escrow có thay hẳn luồng Medium không | PQ-03 | CP ghi PP đã hỏi ở **thread 5 của Project Discussion** lúc 01:13 ngày 24/11, chưa có thầy trả lời. ✅ 2026-11-25: người dùng xác nhận, thread đã lưu ở [[assignment-requirements/forum-qna/discussion-03/00-index\|Forum D03]], PQ-03 đóng |
| O2 | "premium membership" của PP-PMS-S02 | PQ-01 | Cùng thread 5. Nếu là Premium của khách thì luồng PMS cần dữ liệu membership từ CP. ✅ 2026-11-25: PQ-01 đóng theo cách hiểu gói của provider |
| O3 | Booking qua PMS thanh toán ở đâu | PQ-13 (đã chốt phía PP: `PARTNER_COLLECTED`) | PP gửi kết quả cho CP (PQ-39); chiều CP → Squad 10 do CP chốt (PQ-41) |
| O4 | Lễ tân huỷ sau khi tiền đã release | PQ-37 | = P3 |

## 6. Ghi chú về vault PP (CP §8)

| Ghi chú của CP | PP xử lý |
|---|---|
| D04 vẫn trên nhánh `feature/bach/design-d04`, chưa có PR | Đúng; các sửa đổi hôm nay cũng nằm trên nhánh này. Mở PR khi team review xong |
| D16 còn ghi "squad system design" | ✅ Sửa D16 index thành "Squad Data Model", ghi rõ không làm squad system design (CP K32) |
| D03 viết `providerType`, D04 và contract viết `provider_category` / `ProviderCategory` | ✅ D03 và ma trận D01 đổi sang `providerCategory`; D01 A06 ghi chú tên trong contract |
| Note PP gọi repo contract `8knights-squad-room-scanner-api-contract`, GitHub nay là `squad-9-room-scanner-api-contract` | Remote local vẫn trỏ tên cũ (GitHub tự chuyển hướng). Giữ tên cũ trong các note cũ; khi người dùng xác nhận đổi tên thì sửa đồng loạt |

## 7. Tài liệu PP đã sửa cùng đợt

| Tài liệu | Thay đổi |
|---|---|
| [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale\|D04 Rationale]] | R5 (URL công khai), R13 (phương án A + sequence mới), R13a (trade-off), R14 (cả squad Excalidraw), §4 phê duyệt |
| [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale\|D02/D03 Rationale]] | SD11 |
| [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines\|State Machines]] | SM-08 T2, T4, T6, T7 mới; SM-09 T2, T4, T8, sơ đồ; SM-10 T1; SM-11 |
| [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/01-d04-data-model-handoff\|HO-M1-03 Handoff]] | "Gửi team CP" thêm cột CP trả lời; việc tiếp theo |
| [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions\|ERD Conventions]] | B10, quy tắc object key |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough\|D03]] | R9, bảng `object_storage`, luồng booking + escrow, `providerCategory` |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough\|D04 Walkthrough]], field guide 01, 02, 03, 06 | Object key / URL công khai; escrow giữ tới check-in |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/terms/01-escrow-vs-direct-payment\|Terms Escrow]] | Luồng 4.2, vòng đời 4.4, luật huỷ, bảng so sánh |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d16-squad-design-data-model/00-index\|D16 Index]] | Phạm vi Squad Data Model, cách gộp |
| [[technical-documents/c4/01-context-provider-portal\|C4 L1]], [[technical-documents/devops/00-index\|DevOps registry]] | URL ảnh công khai, biến R2 mới |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix\|Dependency Matrix]] | Dòng D04 |

Đã sửa 2026-11-29: ghi chú "presigned GET URL" trên các file ERD Excalidraw đổi thành URL công khai ở hình ERD v0.2.1 (Tran Dinh Hai vẽ 2026-11-29, nhánh `feature/hai/d04-erd-fixes-S1-19`, chờ Bách review). Chưa sửa: repo contract (theo P4, chờ đưa vào PR #3 - PQ-09).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/03-cp-team|Chốt cùng team CP]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/05-d04-decision-analysis|Phân tích D04]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Data Model per Service Rationale]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index|HO-M1-03]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index|HO-M1-01 API Contract]]
