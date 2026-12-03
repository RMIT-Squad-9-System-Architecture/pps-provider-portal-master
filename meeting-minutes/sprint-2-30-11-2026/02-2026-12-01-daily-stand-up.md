---
tags: [meeting-minutes, pps, stand-up]
aliases: [Daily Stand-up 2026-12-01, Sprint 2 Stand-up 1]
date: 2026-12-01
time: "[CẦN ĐIỀN]"
meeting-type: Stand-up
channel: Microsoft Teams
milestone: Milestone-1
sprint: Sprint 2
facilitator: Luong Chi Bach
note-taker: Luong Chi Bach
github-board-uploaded: true
---
# 📝 Daily Stand-up #1 - 2026-12-01

> [!abstract] Tóm tắt
> Stand-up đầu tiên của Sprint 2, làm async qua post trên Teams "[SPRINT - 2] ALO ALO HÀNG NÓNG UPDATE REQUIREMENT + (DAILY 01/12/2026)". Bách giao 5 việc trong ngày: đánh giá impact của Q&A và Announcement mới lên PLAN-M1-02 (12:00), anh Hải hẹn thầy Tri Huynh 11h thứ 4 (12:00), design task i18n phía client (anh Minh, 17:00), report tiến độ integrate PMS/CPS xuống thread (13:00) và chốt design, ghi điểm đã chốt + Pending Questions đã chốt cho report (19:00). Anh Minh và anh Hải báo cáo did/do dưới thread; anh Hải gửi kèm đánh giá impact CL-04/Forum D07 và bảng đối chiếu các mục PENDING của report draft; block: không, còn 3 câu hỏi cho thầy ở buổi thứ Tư.

**Điều hướng:** [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/00-index|🏃 Sprint 2]] · [[pps-provider-portal-master/meeting-minutes/00-index|🏠 Meeting Minutes]] · ← Prev [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/01-2026-11-30-sprint-planning|Sprint 2 Planning - 2026-11-30]]

## 1. Thông tin cuộc họp

| Hạng mục | Nội dung |
|---|---|
| Ngày / giờ | 2026-12-01, [CẦN ĐIỀN: giờ đăng post] |
| Loại họp | Stand-up (daily async, Sprint 2) |
| Kênh | Microsoft Teams - post "[SPRINT - 2] ALO ALO HÀNG NÓNG UPDATE REQUIREMENT + (DAILY 01/12/2026)" (đính kèm `main.pdf`, report draft); thành viên trả lời dưới thread |
| Có mặt | 1. Luong Chi Bach (s4029308)<br>2. Tran Nhat Minh (s3977767)<br>3. Tran Dinh Hai (s3944192) |
| Vắng (lý do) | Không |
| Chủ trì / Thư ký | Luong Chi Bach (s4029308) / Luong Chi Bach (s4029308) |

## 2. Agenda

1. Q&A mới và Announcement mới nhất của thầy: có impact tới design trong PLAN-M1-02 không
2. Hẹn thầy Tri Huynh (11h trưa thứ 4)
3. Design task i18n
4. Integrate PMS và CPS, chốt và khóa design
5. Report draft: ghi điểm đã chốt trong design walkthrough, Pending Questions đã chốt

## 3. Stand-up: Did / Do / Blocks

Ghi theo nội dung thành viên trả lời dưới thread; ô chưa có nội dung báo cáo để `[CẦN ĐIỀN]`.

| Thành viên | Did (đã làm) | Do (sẽ làm) | Blocks (vướng mắc) | GitHub task |
|---|---|---|---|---|
| Luong Chi Bach | Update report draft đầu tiên (`main.pdf`) | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [#112](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/112) (S2-36), [#111](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/111) (S2-35) |
| Tran Nhat Minh | 1. Đồng bộ squad data model với CPS, sửa data model của PPS thêm 2 trường ADDED và REMOVED cho event favourite feature<br>2. Chia D08, D10 và D11 c4 diagram thành các view nhỏ hơn để enhance readability<br>3. Chỉnh sửa các annotation của các mũi tên trong C4 Diagram để loại bỏ các internal code ra khỏi description của các components và tuân thủ @obsidian-skills | 1. Tìm hiểu và cập nhật các C4 diagrams và các tài liệu regarding forum D07 của Tri Huynh gửi ngày hôm qua | None | [#33](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/33) (S2-04), PR [#122](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/122) |
| Tran Dinh Hai | 1. Tóm tắt CL-04 và Forum D07: thầy muốn gì, tình hình hiện tại, cần sửa gì, ai làm (đề xuất); Forum D08 không ảnh hưởng thiết kế<br>2. Đối chiếu xong 10 mục PENDING và các câu "proposal / awaiting" trong `main.pdf` (bản 00:09 ngày 01/12) với main, pms-master, repo CP và repo contract: đã chốt/đã đổi (report cần sửa), mới chốt trên nhánh của Bách, vẫn còn chờ thật, mới report chưa có | CL-04: D07, SDD Edge, D09/D12/D13 · Forum D07: đổi chữ ở D07 (theo bảng "Ai làm (đề xuất)") | Không ghi block. Cần hỏi thầy thứ Tư: rating tính theo branch hay theo provider (PQ-70); CP gọi qua API Gateway có tính là trực tiếp không; PQ-67 (chia view Container diagram) | [#129](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/129) (S2-38), [#130](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/130) (S2-40), PR [#125](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/125), [#126](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/126), [#128](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/128) |

## 4. Nội dung thảo luận

Ghi raw theo nội dung post:

**[SPRINT - 2] ALO ALO HÀNG NÓNG UPDATE REQUIREMENT + (DAILY 01/12/2026)**

💔💔💔 QUÁ BUỒN THẦY TRI HUYNH GỬI REQUIREMENT PHÚT CHÓT Hai Tran Dinh Neko Tran
Hiện tại trong (01/12) em cần các anh dai giúp em các phần sau nhé

1- Hôm nay em có check có một số vấn đề là QnA mới, và Announcement mới nhất của thầy có impact khá lớn tới bài/design của mình. Em cần anh em check và trả lời giúp em (hiện tại em đã load các dissussions và announcement đó vào trong repositories nhé): (Deadline: Ngay trước 12h trưa 01/12/2026)
Liệu nó có impact đến design của mình trong plan design walkthrough không? Nếu có thì 2 anh cùng nhau sửa luôn.
Nếu không thì có gì nhắn lên group chat Messenge cho em nhé.

(Em xem qua thì nó có impact nhé nhưng mà cần các anh đọc và evaluate kĩ hơn ạ)

2- Anh Hải reply hẹn thầy Tri Huynh (11h trưa Thứ 4 nhé) (Deadline: Ngay trước 12h trưa 01/12/2026)

3- Em cần update một tính năng con hàng mới đó chính là thể hiện rằng hệ thống của mình có i18n trong design. i18n chỉ đơn giản là mình có một file tổng hợp các label ví dụ vi.ts (chứa label nội dung tiếng việt) hoặc th.ts (tiếng thái, etc.) em cần một người tạo thêm một design task nhanh cho phần này và sửa các phần kéo theo nhé.
i18n thì có nhiều design patterns nhưng mà để integrate và design cho nhanh thì em gợi ý phương án chỉ xử lý ở client và đặt thông tin trong url (/th/...). hay gì đó
Con này anh Neko Tran cook nhanh cho em nhé. (Deadline: 01/12/2026 5pm)

4- Cố gắng hỗ trợ integrate PMS và CPS xong nhé còn cook nhé anh em. Để sát sao hơn mọi người report nhanh quá trình integrate đang gặp vấn đề gì xuống dưới thread post này nhé (Deadline: 1h chiều) (Gọi là daily đó) anh em cố gắng chốt design nhé. cho một hạn xong khóa design lại. Các bên còn lại muốn integrate thì phải tự sửa hệ thống của chúng nó theo.

5- Nay em update trong report draft đầu tiên hai anh xem là trong tài liệu design walk through cái gì chốt rồi thì phải note vào chốt nhé đừng chỉ đẩy delivarables lên cái gì trong report mà nó đang Pending Questions mà chốt xong rồi thì nhắn xuống đây để mai em cook report tiếp nhé (Deadline: 7h tối 01/12) (TASK NÀY LÀM SAU CÙNG TRONG NGÀY NHÉ)

main.pdf

**Trả lời dưới thread (anh Minh)**

Hôm qua:
1. Đồng bộ squad data model với CPS, sửa data model của PPS thêm 2 trường ADDED và REMOVED cho event favourite feature
2. Chia D08, D10 và D11 c4 diagram thành các view nhỏ hơn để enhance readability
3. Chỉnh sửa các annotation của các mũi tên trong C4 Diagram để loại bỏ các internal code ra khỏi description của các components và tuân thủ @obsidian-skills,

Hôm nay:
1. Tìm hiểu và cập nhật các C4 diagrams và các tài liệu regarding forum D07 của Tri Huynh gửi ngày hôm qua.

Blocker: None

**Trả lời dưới thread (anh Hải)**

Tóm tắt CL-04 và Forum D07

| | CL-04 – Tìm phòng (PP-SEARCH-S02) | Forum D07 – Sơ đồ component và phạm vi report |
|---|---|---|
| Thầy muốn gì | Tìm phòng phục vụ 2 client: CP (không cần rating, comment) và Accommodation Provider (thêm rating và comment). API với CP không đổi | (1) Hai service vẽ component diagram phải tự nói chuyện với CP và với hệ thống ngoài; đi vòng qua service khác không tính. PMS và storage ngoài (R2) là hệ thống ngoài. (2) Report M1 phải bao mọi tính năng làm ở M2 |
| Tình hình hiện tại | Chỉ CP tìm được phòng (qua Kafka). Gateway không có route cho Search, FE không có trang tìm phòng cho provider | Booking (D10) đạt 3/3. PMS Integration (D11) chỉ đạt 2/3: không nói chuyện trực tiếp với CP. Catalogue đạt 3/3 (CP gọi PP-API-01 qua Gateway, ảnh lưu R2), nhưng PQ-15 đã loại vì tưởng "không gọi hệ thống ngoài" |
| Cần sửa gì | D07, SDD Edge: route Gateway → Search · D08: cạnh Gateway → Search (bản đầy đủ và view 2) · D09/D12/D13: trang tìm phòng trong Property, dùng lại RoomCard + useHeadlessTable · D14: nhánh provider · D01, D04: dòng PP-SEARCH-S02 · Report chương 1: trích CL-04 | Vẽ mới component diagram Catalogue, thay D11 · Sửa PQ-15, Rationale 12, C4 05 · Đổi chữ "Cross-squad partner" của PMS ở D07, D08, C4 05 · Report chương 5: thay hình D11 · Toàn report: bỏ các câu "để M2" |
| Ai làm (đề xuất) | Hải: D07, SDD Edge, D09/D12/D13 · Minh: D08, D14 · Bách: D01, D04, report | Minh: sơ đồ Catalogue, PQ-15, Rationale 12, C4 05, D08 · Hải: đổi chữ ở D07 · Bách: report chương 5 |
| Đề xuất | Rating hiện lấy từ bản sao Search đang giữ; comment lấy qua route /ratings có sẵn (Rating hỏi CP). Không đổi ERD khi chưa hỏi thầy | Làm ngay theo hướng Catalogue; giữ D11 làm tài liệu thiết kế, không nộp làm sơ đồ ARCH-D02 |
| Cần hỏi thầy thứ Tư | Rating tính theo branch hay theo provider? (thầy ghi cả hai) | CP gọi qua API Gateway có tính là trực tiếp không? Nếu không, Catalogue cũng chỉ đạt 2/3, phải đổi thiết kế |

Forum D08 (thư viện UI): không ảnh hưởng thiết kế, chỉ cần trích ở rationale FE và chương 6.

Đã đối chiếu xong toàn bộ: 10 mục PENDING cùng các câu "proposal / awaiting" nằm trong chữ thường của main.pdf (bản 00:09 ngày 01/12), so với main, pms-master, repo CP và repo contract.

Đã chốt hoặc đã đổi, report cần sửa:

| # | Trang | Report đang ghi | Thực tế hiện tại |
|---|---|---|---|
| 1 | p10 | Kho ảnh R2 là "a proposal awaiting team review" | Đã chốt từ 24/11 (D03 R9). D19 §2 ghi R2, hai bucket, URL công khai đều ✅ |
| 2 | p15 | Squad ERD ở PR #126 bên CP "awaiting Bach's review and CP's conflict fix" | PR #126 bên CP đã merge lúc 10:38 sáng 01/12. Bách kiểm lại xem điểm E6 (PQ-66) có nằm trong bản merge không |
| 3 | p28 (PENDING #9, PMS) | D18-14 → D18-19 "await confirmation by Team 18" | Team 18 đã xác nhận phần lớn: K89 (phát lại outcome), K90 (khi nào BOOKING_NOT_FOUND là kết quả cuối), K91 (thời hạn 30 s + 5 s, đã merge bên CP); PMS plan §5 đã merge (pms-master PR #8, #9, #10); Lam đã approve pms-master PR #6. Còn chờ: Squad 10 (Team 20), và Team 19 đang để "Changes requested" |
| 4 | p8 (TO FILL) | "No assumption waits on the lecturer any more (PQ-01 to PQ-04 answered)" | Sai. Đang có câu hỏi thầy chưa trả lời: PQ-67 (chia view Container diagram) và PQ-70 (CL-04: rating theo branch hay provider). Hai câu này hỏi trong buổi gặp thứ Tư |
| 5 | p21–22 (PENDING #2, #3) | Sơ đồ component D11 PMS Integration là sơ đồ nộp | Theo Forum D07 phải đổi: PMS Integration không nói chuyện trực tiếp với CP. Minh đang làm sơ đồ Catalogue thay thế; chương 5 phải thay hình và đoạn giải thích |

Ghi "đã chốt" nhưng mới chốt trên nhánh của Bách, chưa có trên main:

| # | Trang | Chi tiết |
|---|---|---|
| 6 | p27 (PENDING #8), p28 | Report ghi PQ-48, PQ-52, PQ-62 "approved by the PP team 2026-11-30". Trên main, sổ PQ vẫn để cả ba mở; việc đóng chỉ nằm ở nhánh feature/bach/milestone-1-report. Quy tắc §3g.3 yêu cầu chỉ đồng bộ từ main, nên Bách cần đưa phần đóng PQ này vào main qua PR trước khi report ghi là đã duyệt |

Vẫn còn chờ thật, giữ PENDING:

| # | PENDING | Lý do |
|---|---|---|
| 7 | #1 D01 | Vẫn là bản nháp, chờ team review |
| 8 | #4 S5, S6 | Squad 10 chưa xác nhận giao thức PMS (PQ-42) |
| 9 | #5, #6, #7 (D09 v2, D12 v2, C4 07) | PR #119 merge mà không ai review. Riêng D09 sắp lên v2.1 (PR #125, i18n), nên hình C4 03 trong report sẽ đổi |
| 10 | #8, phần PQ-53 | CP chưa trả lời phần attempt, deadline, ACL |
| 11 | #10 contract PR #3 | Vẫn OPEN: CP đã approve nhưng PP chưa review. Đây là việc của bạn (dòng #7 trong hàng đợi AGENTS) |

Mới, report chưa có:

- CL-04: provider cũng tìm phòng (PR #126 bên PP). Chương 1 cần trích CL-04; chương 5 và chương 6 thêm route /search và trang tìm phòng.
- i18n: phần mở rộng của team (PR #125). Chương 6 thêm một đoạn.
- Forum D08: trích ở chương 6.

## 5. Quyết định

| # | Quyết định | Người đề xuất | Trạng thái | Rationale liên quan |
|---|---|---|---|---|
| 1 | Q&A và Announcement mới có impact tới design thì anh Hải và anh Minh cùng sửa luôn; không có impact thì nhắn lên group chat Messenger | Luong Chi Bach | Đã chốt | [[assignment-requirements/forum-qna/discussion-07/03-interpretation\|Forum D07]], [[assignment-requirements/forum-qna/discussion-08/00-index\|Forum D08]] |
| 2 | i18n: thêm design task nhanh, gợi ý chỉ xử lý ở client, ngôn ngữ đặt trong URL (`/th/...`), label gom trong file như `vi.ts`, `th.ts` | Luong Chi Bach | Đã chốt | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/02-i18n-design\|D09 i18n Design (F11)]] |
| 3 | Chốt design, đặt một hạn rồi khóa design; các bên còn lại muốn integrate thì tự sửa hệ thống của họ theo | Luong Chi Bach | Đã chốt (hạn khóa: [CẦN ĐIỀN]) | - |
| 4 | Report tiến độ integrate PMS/CPS xuống thread post (thay daily) | Luong Chi Bach | Đã chốt | - |

## 6. Action items

| # | Việc cần làm | Người phụ trách | Deadline | Effort | GitHub task |
|---|---|---|---|---|---|
| 1 | Đánh giá impact của Q&A và Announcement mới lên design PLAN-M1-02; có impact thì sửa, không thì nhắn group Messenger | Tran Dinh Hai, Tran Nhat Minh | 2026-12-01, 12:00 | [CẦN ĐIỀN] | [#129](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/129) (S2-38) |
| 2 | Reply hẹn thầy Tri Huynh (11h trưa thứ 4, 2026-12-02) | Tran Dinh Hai | 2026-12-01, 12:00 | - | Không log (email/hẹn lịch không log lên board, theo Team Meeting 2026-11-28) |
| 3 | Design task i18n (client, ngôn ngữ trong URL, file label) và sửa các phần kéo theo | Tran Nhat Minh | 2026-12-01, 17:00 | [CẦN ĐIỀN] | [#131](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/131) (S2-39) |
| 4 | Report tiến độ / vấn đề integrate PMS và CPS xuống thread post | Tran Dinh Hai, Tran Nhat Minh | 2026-12-01, 13:00 | - | [#40](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/40) (S2-11) |
| 5 | Trong PLAN-M1-02 ghi rõ cái gì đã chốt; Pending Questions nào đã chốt thì nhắn xuống thread để Bách viết report tiếp (làm sau cùng trong ngày) | Tran Dinh Hai, Tran Nhat Minh | 2026-12-01, 19:00 | [CẦN ĐIỀN] | [#130](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/130) (S2-40) |

## 7. Blockers cần escalate

- Theo Forum D06: hạn D16 giao cho CP là 2026-12-02 12:00, nên stand-up này là stand-up ngay trước deadline. Anh Minh báo đã đồng bộ squad data model với CPS, blocker: None, nên **không ghi CP block** ở stand-up này.
- Requirement mới của thầy Tri Huynh (Forum D07) đến sát hạn; cần buổi hẹn 11h thứ 4 (action item #2).
- Câu hỏi cho thầy ở buổi thứ Tư (theo báo cáo của anh Hải): PQ-70 (CL-04: rating tính theo branch hay theo provider); CP gọi qua API Gateway có tính là giao tiếp trực tiếp không (nếu không, Catalogue cũng chỉ đạt 2/3, phải đổi thiết kế); PQ-67 (chia view Container diagram).

## 8. Hậu kiểm

- [x] Upload biên bản lên GitHub Project Board trong vòng 24 giờ (TW-S04), cột Documentation - [#132](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/132)
- [x] Tạo/cập nhật GitHub task cho mọi action item (assignee, deadline, effort) - S2-38 → S2-40 (#129, #131, #130); effort còn `[CẦN ĐIỀN]`
- [x] Ghi rationale vào `design-rationales/` nếu có quyết định kỹ thuật - i18n đã ghi ở Rationale FE 02 (F11, PR #125)
- [x] Thêm biên bản vào [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/00-index|Sprint 2 index]]

## 9. Cập nhật sau họp (2026-12-01)

Phần này ghi bổ sung sau buổi họp, không sửa nội dung raw ở các mục trên.

| Mục | Cập nhật | Nguồn |
|---|---|---|
| i18n | Design i18n đã làm và merge vào `main` lúc 12:09 01/12 bởi **anh Hải** (post giao anh Minh): quyết định F11 của D09, `en`/`vi`/`th`, ngôn ngữ ở đầu URL, `en.ts`/`vi.ts`/`th.ts`, backend không đổi; C4 03 Frontend Container v2.1 thêm Locale Messages | PR [#125](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/125) |
| S2-38 (#129) | Anh Hải đã đánh giá xong: CL-04 và Forum D07 có impact (danh sách sửa và người làm đề xuất ở §4), Forum D08 không ảnh hưởng thiết kế. Phần sửa design còn đang làm | Trả lời của anh Hải (§4) |
| S2-40 (#130) | Anh Hải đã gửi bảng đối chiếu 11 mục: 5 mục đã chốt/đã đổi, 1 mục mới chốt trên nhánh của Bách, 5 mục vẫn còn chờ, cùng 3 nội dung mới report chưa có | Trả lời của anh Hải (§4) |
| Requirement mới trong repo | Forum D07 (ARCH-D02 giao tiếp trực tiếp, phạm vi report), Forum D08 (headless và thư viện UI), Clarification 03 (C4 diagram views), Clarification 04 (room search requirement) | [[assignment-requirements/forum-qna/00-index\|Forum Q&A]], [[assignment-requirements/clarifications/00-index\|Clarifications]] |

## 🔗 Liên kết kiến thức
- [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/00-index|Sprint 2 - Meeting Minutes]]
- [[pps-provider-portal-master/meeting-minutes/00-index|Meeting Minutes]]
- [[communications-chanel/01-communication-channels|Communication Channels]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog|PLAN-M1-01 Sprint 2 Backlog]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 System Design Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|PLAN-M1-02 Pending Questions]]
- [[assignment-requirements/forum-qna/discussion-06/00-index|Forum D06]]
