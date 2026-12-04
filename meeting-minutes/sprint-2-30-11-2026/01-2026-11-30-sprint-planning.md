---
tags: [meeting-minutes, pps, sprint-planning]
aliases: [Sprint 2 Planning 2026-11-30, Sprint 2 Planning]
date: 2026-11-30
time: "[CẦN ĐIỀN]"
meeting-type: Sprint Planning
channel: "[CẦN ĐIỀN]"
milestone: Milestone-1
sprint: Sprint 2
facilitator: Luong Chi Bach
note-taker: Luong Chi Bach
github-board-uploaded: true
---
# 📝 Sprint 2 Planning - 2026-11-30

> [!abstract] Tóm tắt
> Phần planning của buổi họp gộp 30/11 (Sprint 1 Retro + Sprint 2 Planning). Bách nhận task thiết kế luồng upload, lưu trữ và chia sẻ tham chiếu ảnh/logo (hạn 01/12 23:59) và phần report (hướng dẫn làm report trong repo, rebase, cài LaTeX). Squad data model D16 chờ CP, anh Minh giục Lam (hạn 02/12 12:00); PMS integration do anh Hải phụ trách cùng team Vinh, anh Minh hỗ trợ khi xong sớm. Phần audit Sprint 1 ghi ở [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/05-2026-11-30-sprint-retrospective|Sprint 1 Retrospective - 2026-11-30]].

**Điều hướng:** [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/00-index|🏃 Sprint 2]] · [[pps-provider-portal-master/meeting-minutes/00-index|🏠 Meeting Minutes]] · ← Prev [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/05-2026-11-30-sprint-retrospective|Sprint 1 Retrospective - 2026-11-30]]

## 1. Thông tin cuộc họp

| Hạng mục | Nội dung |
|---|---|
| Ngày / giờ | 2026-11-30, [CẦN ĐIỀN: HH:mm-HH:mm] |
| Loại họp | Sprint Planning (Sprint 2), họp gộp với Sprint 1 Retrospective |
| Kênh | [CẦN ĐIỀN] |
| Có mặt | [CẦN ĐIỀN: xác nhận] 1. Luong Chi Bach (s4029308)<br>2. Tran Nhat Minh (s3977767)<br>3. Tran Dinh Hai (s4041605) |
| Vắng (lý do) | [CẦN ĐIỀN] |
| Chủ trì / Thư ký | Luong Chi Bach (s4029308) / Luong Chi Bach (s4029308) |

## 2. Agenda

1. Task bổ sung luồng thiết kế chi tiết: upload, lưu trữ, chia sẻ tham chiếu ảnh/logo (PART 1, mục 5)
2. Report (PART 2)
3. Shared data model, đối ngoại D16 với CP (PART 3)
4. PMS integrations (PART 4)

## 3. Stand-up: Did / Do / Blocks

Không (buổi Sprint Planning, không phải stand-up).

## 4. Nội dung thảo luận

Ghi raw theo nội dung ghi nhận trong buổi họp:

5- Task bổ sung luồng thiết kế chi tiết (output cần cả diagrams excalidraw) (Bách làm) (Deadline: 01/12/2026, 23h59)
Hãy thiết kế và ghi rõ luồng upload, lưu trữ và chia sẻ tham chiếu ảnh/logo cho Provider Portal; đây là task thiết kế, không triển khai code.

Trước tiên, đọc `AGENTS.md`, requirements SRS/clarifications/forum liên quan và các tài liệu thiết kế hiện tại về frontend, C4, data model, Kafka catalog và deployment. Phân biệt rõ nội dung đã chốt, nội dung đã thiết kế và phần còn thiếu; không biến giả định thành quyết định đã duyệt.

Yêu cầu cần đáp ứng:
- PP-PROFILE-M01: upload logo provider, tự resize và nén.
- PP-ROOM-S05: hỗ trợ nhiều ảnh mỗi phòng và trả ảnh kèm chi tiết phòng khi phù hợp.
- PP-SEARCH-S03: kết quả listing có ảnh.
- Thiết kế hiện có Cloudflare R2; Account sở hữu logo, Catalogue sở hữu ảnh phòng. Database lưu metadata/object key, không lưu binary. Các field đã có gồm `logo_object_key`, `room_image.object_key`, `thumbnail_object_key`; event `ProviderChanged` đã có `logoObjectKey`. Browser tải ảnh công khai trực tiếp từ R2.

Hãy xác định và mô tả:
1. Sequence end-to-end cho upload logo, upload nhiều ảnh phòng (gồm resize/nén/thumbnail), và đọc/hiển thị ảnh.
2. Cơ chế upload phù hợp: frontend gửi file qua backend hay backend cấp pre-signed URL để frontend upload thẳng lên R2. So sánh security, performance và độ phức tạp; nếu chưa đủ căn cứ để chốt, ghi phương án đề xuất và mở Pending Question.
3. Dữ liệu lưu ở PostgreSQL và payload REST/Kafka cần truyền. Ưu tiên gửi `mediaId`, `objectKey` và metadata cần thiết; không truyền binary giữa service hoặc qua Kafka. Chỉ gửi public URL nếu có lý do và thống nhất cách tạo URL.
4. Quyền upload/xóa, giới hạn loại file/kích thước/số ảnh, xử lý lỗi upload hoặc metadata, và cách xử lý object mồ côi nếu cần.
5. Những consumer nào cần ảnh và cách họ truy cập; không giả định consumer cần binary nếu chỉ cần reference.

Giữ các ranh giới đã có: binary nằm ở R2; Account và Catalogue chỉ ghi vào bucket thuộc trách nhiệm của mình, không chia sẻ credential; frontend không chứa R2 secret; PostgreSQL giữ metadata/quan hệ nghiệp vụ. Không tự đổi requirement, ownership hoặc quyền truy cập đã chốt.

Cập nhật các tài liệu thiết kế chịu ảnh hưởng, rationale, traceability tới PP-PROFILE-M01/PP-ROOM-S05/PP-SEARCH-S03 và Pending Questions/status tracking theo quy tắc repo. Sơ đồ C4 chính thức phải theo Excalidraw và `c4-rules/`; cập nhật sơ đồ hiện có thay vì tạo bản trùng.

Đầu ra phải phân biệt rõ điều đã chốt, điều đề xuất và câu hỏi còn mở. Thiết kế hoàn tất khi developer xác định được file upload đi đâu, ai xử lý ảnh, khi nào lưu object key, service khác nhận gì, ảnh được tải thế nào và lỗi được xử lý ra sao.

Không cần đặc tả chi tiết đến từng field và mọi tình huống trong prompt đó mới được điểm. Assignment không yêu cầu dùng Claim Check hay pre-signed URL cụ thể.

Nhưng để thiết kế chứng minh đáp ứng yêu cầu, cần thể hiện tối thiểu:

- PP-PROFILE-M01: upload logo, tự resize/nén và hiển thị.
- PP-ROOM-S05: hỗ trợ nhiều ảnh cho mỗi phòng và trả ảnh khi lấy chi tiết phòng.
- PP-SEARCH-S03: kết quả listing có ảnh.
- Sơ đồ và phần giải thích phải cho thấy trách nhiệm của service, R2 và frontend, cùng cách chúng giao tiếp; rubric cũng chấm việc đáp ứng requirements và giải thích trade-off.

Vì vậy, nên mô tả luồng ở mức kiến trúc: ai nhận file, ai xử lý ảnh, ảnh được lưu ở đâu, database/service giữ reference nào, và frontend/consumer lấy ảnh ra sao. Nếu binary không truyền giữa các service, nói rõ chúng chỉ trao đổi object key/URL là đủ để làm rõ quyết định đó.

Những chi tiết như chính xác mediaId, schema JSON đầy đủ, dọn object mồ côi hay so sánh pre-signed URL với upload qua backend không mặc nhiên bắt buộc để đạt điểm—chỉ cần nếu cần để giải thích lựa chọn hoặc đáp ứng yêu cầu nhóm đã đặt ra. Điểm quan trọng là không để yêu cầu resize/nén và ảnh phòng chỉ xuất hiện như một dòng "dùng R2" mà thiếu lời giải thích kiến trúc.

Không conflict nếu task chỉ làm rõ luồng hiện tại, nhưng prompt trước có một điểm cần sửa: đừng xem "backend upload hay pre-signed URL" là hai lựa chọn chưa quyết định rồi tự chọn một cái.

Tài liệu hiện có đã quy định khá nhiều:

- D09 / Frontend Container: Profile và Property tải ảnh công khai trực tiếp từ R2; dữ liệu nghiệp vụ đi qua Gateway.
- D08 / Backend Container: Account ghi logo vào R2; Catalogue ghi ảnh phòng vào R2.
- Data model: provider_profile.logo_object_key; room_image.object_key và thumbnail_object_key. Thiết kế cũng đã nêu logo WebP 256×256, ảnh phòng WebP 1600 px và thumbnail 400 px.
- Kafka: event ProviderChanged đã có logoObjectKey.

Vì vậy, pattern lưu file ở R2, các service trao đổi object key/metadata thay vì binary phù hợp với kiến trúc hiện tại. Phần cần làm rõ thêm là sequence upload: file đi qua các thành phần nào và resize/nén diễn ra ở đâu. Nếu muốn đổi sang pre-signed URL hoặc đổi service nào xử lý ảnh, đó là thay đổi thiết kế; cần rationale và quy trình Pending Question theo AGENTS.md, không tự coi là lựa chọn đã được duyệt.

Task nên yêu cầu SA ghi lại và kiểm tra tính nhất quán của luồng hiện tại, rồi đánh dấu phần nào còn thiếu; không yêu cầu chọn lại toàn bộ kiến trúc upload.

**PART 2: REPORT (Bách phụ trách)**

Hướng dẫn mọi người cách report hoặc động trong context repository của dự án. plan report riêng và report link và dể ở trong documents/report
Cho mọi người rebase report về
Hướng dẫn mọi người cài Latex.

**PART 3: SHARED DATA MODEL (đối ngoại d16 với CPS) (giục Lam)**

**PART 4: PMS INTEGRATIONS (anh Hải phụ trách team Vinh sync vào) (Anh Hải phụ trách) (Anh Minh xong sớm thì nhảy vào hỗ trợ anh Hải)**

## 5. Quyết định

| # | Quyết định | Người đề xuất | Trạng thái | Rationale liên quan |
|---|---|---|---|---|
| 1 | Bổ sung task thiết kế luồng ảnh/logo (output có diagram Excalidraw); ghi lại và kiểm tra luồng hiện tại (R2, object key, không truyền binary), không chọn lại kiến trúc upload; đổi pre-signed URL hoặc đổi service xử lý ảnh thì phải có rationale + Pending Question | N/A | Đã chốt | Viết cùng task S2-35 |
| 2 | Bách phụ trách report: hướng dẫn làm report trong repo, plan report riêng và link đặt ở `documents/reports/`, mọi người rebase report, hướng dẫn cài LaTeX | N/A | Đã chốt | [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/00-index\|PLAN-M1-04]] |
| 3 | Squad data model D16: đối ngoại với CP, anh Minh giục Lam (hạn 02/12 12:00) | N/A | Đã chốt | Forum D06 (bản CP và PP phải giống hệt) |
| 4 | PMS integrations: anh Hải phụ trách, team Vinh sync vào; anh Minh xong sớm thì hỗ trợ anh Hải | N/A | Đã chốt | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index\|D18]] |
| 5 | **Bổ sung 2026-12-03:** chia service owner cho Milestone 2 (code). Bách: API Gateway, Account Service. PMS Integration: anh Hải + anh Minh. Còn lại chia đều: anh Minh Room Catalogue, Search, Booking (Reservation + Payment/Escrow); anh Hải Rating, Event Notification, Discovery. Ghi nhận M1 giữ nguyên theo GitHub | Luong Chi Bach | Đã chốt | [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog#3.6. Service owner cho Milestone 2 (2026-12-03)\|Sprint 2 Backlog §3.6]] |
| 6 | **Bổ sung 2026-12-03:** i18n ở Milestone 2 (triển khai `en`/`vi`/`th` trên Web App) giao Bách; design i18n M1 (S2-39, PR #125) vẫn ghi cho anh Hải | Luong Chi Bach | Đã chốt | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/02-i18n-design\|D09 i18n Design (F11)]] |

## 6. Action items

| # | Việc cần làm | Người phụ trách | Deadline | Effort | GitHub task |
|---|---|---|---|---|---|
| 1 | Thiết kế luồng upload, lưu trữ, chia sẻ tham chiếu ảnh/logo (PP-PROFILE-M01, PP-ROOM-S05, PP-SEARCH-S03), có diagram Excalidraw | Luong Chi Bach | 2026-12-01, 23:59 | [CẦN ĐIỀN] | [#111](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/111) (S2-35) |
| 2 | Hướng dẫn làm report trong repo, plan report + link ở `documents/reports/`, cho mọi người rebase report, hướng dẫn cài LaTeX | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [#112](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/112) (S2-36) |
| 3 | Shared data model D16 với CP: giục Lam | Tran Nhat Minh | 2026-12-02, 12:00 | [CẦN ĐIỀN] | [#33](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/33) (S2-04) |
| 4 | PMS integrations, sync với team Vinh | Tran Dinh Hai (hỗ trợ: Tran Nhat Minh) | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [#40](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/40) (S2-11), [#80](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/80) (S1-31) |
| 5 | (Bổ sung 2026-12-03) M2: API Gateway, Account Service, i18n | Luong Chi Bach | 2027-01-13 | [CẦN ĐIỀN] | [#145](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/145) (M2-01), [#146](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/146) (M2-02), [#147](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/147) (M2-03) |
| 6 | (Bổ sung 2026-12-03) M2: PMS Integration Service | Tran Dinh Hai + Tran Nhat Minh | 2027-01-13 | [CẦN ĐIỀN] | [#148](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/148) (M2-04) |
| 7 | (Bổ sung 2026-12-03) M2: Room Catalogue, Search, Booking (Reservation + Payment/Escrow) | Tran Nhat Minh | 2027-01-13 | [CẦN ĐIỀN] | [#149](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/149) (M2-05), [#150](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/150) (M2-06), [#151](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/151) (M2-07) |
| 8 | (Bổ sung 2026-12-03) M2: Rating, Event Notification, Discovery | Tran Dinh Hai | 2027-01-13 | [CẦN ĐIỀN] | [#152](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/152) (M2-08), [#153](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/153) (M2-09), [#154](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/154) (M2-10) |

## 7. Blockers cần escalate

- Squad data model D16 đang chờ CP (Lam). Theo Forum D06, nếu CP trễ thì report phải ghi deadline tích hợp đã giao cho CP, và biên bản stand-up ngay trước và đúng ngày deadline phải ghi bị CP block. Deadline tích hợp giao cho CP: [CẦN ĐIỀN].
- PMS integration phụ thuộc team Vinh (squad partner) sync vào.

## 8. Hậu kiểm

- [x] Upload biên bản lên GitHub Project Board trong vòng 24 giờ (TW-S04), đổi `github-board-uploaded: true` - [#114](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/114) (cột Documentation)
- [x] Tạo/cập nhật GitHub task cho mọi action item (assignee, deadline, effort) - S2-35, S2-36 (#111, #112), cập nhật #33, #40; còn thiếu deadline/effort ở các ô `[CẦN ĐIỀN]`
- [ ] Ghi rationale vào `design-rationales/` nếu có quyết định kỹ thuật - làm cùng S2-35
- [x] Thêm biên bản vào [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/00-index|Sprint 2 index]] và [[pps-provider-portal-master/meeting-minutes/00-index|Meeting Minutes index]]

## 🔗 Liên kết kiến thức
- [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/00-index|Sprint 2 - Meeting Minutes]]
- [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/05-2026-11-30-sprint-retrospective|Sprint 1 Retrospective - 2026-11-30]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog|PLAN-M1-01 Sprint 2 Backlog]]
- [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/00-index|PLAN-M1-04 M1 Report]]
- [[assignment-requirements/forum-qna/discussion-06/00-index|Forum D06]]
- [[communications-chanel/01-communication-channels|Communication Channels]]
