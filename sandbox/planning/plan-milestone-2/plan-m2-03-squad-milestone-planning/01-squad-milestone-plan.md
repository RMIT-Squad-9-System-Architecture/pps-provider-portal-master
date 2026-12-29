---
id: PLAN-M2-03
tags: [planning, milestone-2, squad, roadmap, contract, dependency, pps]
aliases: [Squad Milestone Plan, Kế hoạch 5 tuần M2, M2 Squad Roadmap]
status: Draft
created: 2026-12-09
updated: 2026-12-29
---
# 🗓️ PLAN-M2-03 - Squad Milestone Plan (High Level)

> [!abstract] TL;DR
> Từ **09/12/2026** tới hạn **13/01/2027 18:00** có **5 tuần**. Làm việc trong **4 tuần** (T1 nền móng → T2 code xong tính năng, kể cả PMS Integration → T3 deploy và sửa regression → T4 chỉnh PMS cho Squad 4), **tuần T5 để dự phòng và ôn thi**. **Tuần đầu cả 3 squad (Squad 9, Squad 10, Squad 4) phải đồng bộ**: kickoff chung, **mỗi team đánh giá design change theo PMS (nếu có)**, rồi chốt contract PMS v1.0. Từ T2, **việc gì async được thì async**: các squad làm song song, trao đổi qua PR và cập nhật bằng văn bản, chỉ chờ nhau ở **phụ thuộc chặn** trong [[#4. Bảng phụ thuộc]]. Squad 9 phải xong trước những phần các squad khác cần (contract, mock, PMS thật, v1.1).

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/00-index|🏠 PLAN-M2-03]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/02-pending-questions/00-index|Pending Questions]]

> [!info] Mức chi tiết
> Plan này chỉ ở mức high level: mỗi tuần squad phải đạt **cái gì**. Việc chi tiết nằm ở [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/00-index|PLAN-M2-02]] (tính năng) và [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|PLAN-M2-01 Roadmap]] (deploy). Owner và ngày đều là **đề xuất**, chờ các squad xác nhận.

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Mốc thời gian 5 tuần]] |
| 2 | [[#2. Ba squad và cách làm việc]] |
| 3 | [[#3. Tuần đầu - đồng bộ cả 3 squad]] |
| 4 | [[#4. Bảng phụ thuộc]] |
| 5 | [[#5. Việc của từng squad theo tuần]] |
| 6 | [[#6. Đồng bộ contract khi chưa implement xong]] |
| 7 | [[#7. Nhịp điều phối 3 squad]] |
| 8 | [[#8. Đối chiếu PLAN-M2-01 và rủi ro]] |

## 1. Mốc thời gian 5 tuần

| Tuần | Ngày | Chủ đề | Kết quả tuần |
|---|---|---|---|
| **T1** | 09/12 → 15/12 | 🧱 Nền móng + 🤝 đồng bộ 3 squad | Có branding, repo BE và FE chạy được trên local, git flow, VM sẵn sàng; mỗi team đã đánh giá design change theo PMS; **cả 3 squad chốt contract PMS v1.0**, có mock |
| **T2** | 16/12 → 22/12 | 💻 Code xong tính năng | Toàn bộ tính năng chạy trên local, **kể cả PMS Integration** |
| **T3** | 23/12 → 29/12 | 🚀 Deploy và sửa regression | Hệ thống chạy trên cloud, có seed data, regression đã sửa |
| **T4** | 30/12 → 05/01 | 🔧 Chỉnh PMS cho Squad 4 | PMS contract v1.1 cho Squad 4 tích hợp xong, Squad 10 không bị vỡ |
| **T5** | 06/01 → 13/01 18:00 | 📚 Dự phòng và ôn thi | Đóng băng code, nộp ZIP. **Tolerance tới 09/01** cho việc trễ, sau đó chỉ sửa lỗi chặn demo |

### 1.1. Ngày thật của Squad 9 (29/12)

Bảng trên là lịch chung của ba squad, giữ nguyên. Squad 9 chạy lệch với lịch đó như sau:

| Dự kiến | Thực tế |
|---|---|
| T2 (hết 22/12): code xong mọi tính năng, gồm PMS Integration | Phần lớn tính năng xong ở Sprint 5 (21/12 → 29/12). PMS Integration dời sang Sprint 6, hạn 06/01 |
| T3 (hết 29/12): deploy và sửa regression | Tính năng của Sprint 5 đã deploy 27/12. Test một đợt 06/01 → 07/01, sửa lỗi 08/01 |
| T4 (hết 05/01): chỉnh PMS cho Squad 4 | Sprint 6 (28/12 → 08/01) làm nốt việc và trả nợ |
| T5: đóng băng 09/01, nộp 13/01 18:00 | Không đổi (Sprint 7) |

Sprint và ngày: [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/01-overview#2. Tuần và sprint|PLAN-M2-04 Overview]].

Gantt chi tiết theo từng squad, vẽ theo lịch dự kiến (Excalidraw, [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/03-gantt-m2-5-weeks-v3.excalidraw|mở bản vẽ]]):

![[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/03-gantt-m2-5-weeks-v3.excalidraw]]

> [!success] Tolerance (PQ-301 đã chốt 2026-12-09)
> Tolerance kết thúc **09/01/2027** ("09/11" là ghi nhầm): việc trễ của T4 được làm tới 09/01, sau ngày này không nhận việc mới, chỉ sửa lỗi chặn demo.

## 2. Ba squad và cách làm việc

| Squad                    | Thành phần              | Vai trò với PMS                                              | Cách làm                                                          |
| ------------------------ | ----------------------- | ------------------------------------------------------------ | ----------------------------------------------------------------- |
| **Squad 9** (squad mình) | Team 17 PP + Team 18 CP | Khởi tạo và giữ PMS (`pms-master`), owner contract           | **Xong trước** những phần squad khác phụ thuộc (D02, D04, D05, D07) |
| **Squad 10**             | Team 19 + Team 20       | Dùng PMS, đã đồng ý theo contract draft 0.1 (họp 2026-12-02) | Song song, chỉ chờ ở D04, D05, D08                                |
| **Squad 4**              | [CẦN ĐIỀN]              | Tích hợp PMS, có thể cần đổi thiết kế PMS (hạn chế)          | Song song, chỉ chờ ở D05, D07                                     |

![[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/04-squad-coordination-v2.excalidraw]]

> [!tip] Nguyên tắc: cái gì async được thì async
> 1. **Đồng bộ (sync) chỉ ở tuần đầu** (mục 3) và khi một phụ thuộc chặn có nguy cơ trễ.
> 2. **Công việc song song:** các squad không chờ nhau để bắt đầu. Mock sinh từ contract (mục 6) thay cho phần PMS chưa xong.
> 3. **Trao đổi async:** đổi contract qua PR, review trên PR, cập nhật tiến độ bằng văn bản theo mẫu, câu hỏi trên kênh chung. Không chờ họp mới quyết.
> 4. **Chỉ chờ ở phụ thuộc chặn:** liệt kê đủ trong bảng phụ thuộc (mục 4). Bên cung cấp phải xong đúng ngày cần, trễ thì báo ngay trên kênh chung.

## 3. Tuần đầu - đồng bộ cả 3 squad

Tuần đầu là tuần duy nhất **bắt buộc đồng bộ**: mọi thứ các squad dùng chung phải chốt xong trước khi tách ra làm async từ T2.

| Ngày (đề xuất) | Hình thức | Nội dung | Đầu ra |
|---|---|---|---|
| 10/12 | 🤝 Họp chung (sync), đại diện mỗi team | Kickoff: phạm vi contract v1.0, quy ước chung, lịch | Biên bản trong `meeting-minutes/` |
| 11/12 → 14/12 | 💬 Async trên PR | Review PR contract v1.0 trong `pms-master`, mỗi squad ít nhất 1 người | PR có đủ approve của 3 squad |
| 11/12 → 14/12 | 💬 Async, mỗi team | **Đánh giá design change theo PMS (nếu có):** mỗi team (17, 18, 19, 20 và các team của Squad 4) đối chiếu design M1 của mình với contract PMS v1.0, liệt kê chỗ phải đổi (API, data model, event, luồng đặt phòng) hoặc ghi "không đổi" | Danh sách design change của từng team; đổi lớn thì viết rationale trước (AGENTS §4) |
| 15/12 (G1) | 🤝 Họp chung (sync), ngắn | Chốt contract v1.0 có tính tới design change của các team, mock chạy được, xác nhận ngày của các phụ thuộc chặn | Contract v1.0 merge và đóng băng; bảng phụ thuộc được xác nhận |

**Những thứ phải thống nhất trong tuần đầu:**

| # | Hạng mục | Vì sao phải đồng bộ |
|---|---|---|
| 1 | Phạm vi **contract PMS v1.0** (REST + event) | Mọi squad code theo nó từ T2 |
| 2 | **Seed ID chung** (khách sạn, phòng, provider mẫu) | Test tích hợp giữa các squad ra cùng kết quả |
| 3 | **Quy ước PR và version** trên `pms-master` (ai review, v1.x chỉ thêm) | Đổi contract async được mà không vỡ ai |
| 4 | **Tên biến môi trường** cho URL PMS và mock | Đổi mock sang PMS thật chỉ bằng biến, không sửa code |
| 5 | **Kênh chung và mẫu cập nhật tiến độ** | Nền cho cách làm async từ T2 |
| 6 | **Ngày cần** của từng phụ thuộc chặn (mục 4) | Squad 9 biết phải xong cái gì trước, khi nào |
| 7 | **Design change theo PMS** của từng team (nếu có) | Thay đổi phát hiện sớm thì vào contract v1.0; phát hiện ở T2 trở đi thì chỉ còn đường v1.x (dạng thêm) |

Git flow và branding là việc **trong từng team**, không cần đồng bộ giữa các squad; chỉ quy ước PR trên repo chung `pms-master` là chung.

## 4. Bảng phụ thuộc

**Loại:** 🔴 **Chặn** = bên cần phải chờ bên cung cấp xong. 🟢 **Async** = làm song song được nhờ mock, draft hoặc PR.

| Mã | Việc cần | Bên cần | Phụ thuộc vào | Bên cung cấp | Cần lúc | Loại | Nếu trễ |
|---|---|---|---|---|---|---|---|
| D01 | Khởi tạo repo FE | Mỗi team | Bộ branding | Chính team đó | 10/12 | 🔴 Chặn (trong team) | Khởi tạo FE với token tạm, thay sau |
| D02 | Code tích hợp PMS | Squad 9 (PP), Squad 10, Squad 4 | Contract v1.0 + mock | Squad 9 | 15/12 (G1) | 🟢 Async | Dùng contract draft 0.1 và mock tạm tới khi v1.0 merge |
| D03 | Seed data cho test tích hợp | Mọi squad | Seed ID chung trong contract | Cả 3 squad (tuần đầu) | 15/12 | 🟢 Async | Mỗi squad dùng ID tạm, map lại khi chốt |
| D04 | Chuyển từ mock sang PMS thật | Squad 10, Squad 4 | PMS thật chạy trên môi trường chung | Squad 9 | 22/12 (G2) | 🔴 Chặn | Tiếp tục dùng mock; báo kênh chung; Squad 9 ưu tiên PMS trước tính năng khác |
| D05 | Test tích hợp trên cloud | Squad 10, Squad 4 | PMS deploy trên cloud | Squad 9 | 29/12 (G3) | 🔴 Chặn | Test với PMS chạy local của Squad 9 qua tunnel hoặc máy chung |
| D06 | Thiết kế PMS v1.1 | Squad 9 | Yêu cầu đổi của Squad 4 (hạn chế) | Squad 4 | mục tiêu 22/12 | 🟢 Async | Yêu cầu tới muộn thì gom vào v1.x sau hoặc bỏ |
| D07 | Tích hợp thật với PMS v1.1 | Squad 4 | PMS v1.1 deploy | Squad 9 | 02/01 → 03/01 | 🔴 Chặn | Squad 4 dùng mock v1.1 sinh từ spec; tích hợp thật trong tolerance tới 09/01 |
| D08 | Regression với v1.1 | Squad 10 | PMS v1.1 deploy | Squad 9 | 03/01 | 🔴 Chặn (rủi ro thấp) | v1.1 chỉ thêm nên Squad 10 vẫn chạy với hành vi v1.0 |
| D09 | Deploy GĐ3 → GĐ4 | Squad 9 | Tài khoản, domain, VM (PQ-105, PQ-106, PQ-111) | Chủ tài khoản A, B, C | 15/12 | 🔴 Chặn | Chạy skeleton trên 1 máy (GĐ2) lâu hơn; báo người dùng |
| D10 | Máy 4 chung (Kafka, Gateway, Discovery) | Team 17, Team 18 | Compose phần chung trên Máy 4 | Chủ tài khoản C, Team 18 | 23/12 | 🔴 Chặn | Mỗi team chạy Kafka local để không dừng code |
| D11 | Review PR contract | Squad 9 | Reviewer của squad bị ảnh hưởng | Squad 10, Squad 4 | trong 24 giờ (đề xuất) | 🟢 Async | Quá 24 giờ không ai review thì owner contract quyết và ghi changelog |
| D12 | Chốt contract v1.0 | Cả 3 squad | Kết quả đánh giá design change theo PMS của từng team | Mỗi team | 14/12 | 🟢 Async | Team chưa đánh giá xong thì chốt v1.0 theo phần đã có; thay đổi sau đó đi theo v1.x |

Các phụ thuộc chặn D04, D05, D07, D08 được ghi trong tên dòng của [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/03-gantt-m2-5-weeks-v3.excalidraw|Gantt v3]]; mọi việc khác trong Gantt không chờ nhau.

## 5. Việc của từng squad theo tuần

| Tuần | Squad 9 (cung cấp PMS) | Squad 10 (song song) | Squad 4 (song song) |
|---|---|---|---|
| **T1** Nền móng, đồng bộ | 1. Bộ **branding** trước tiên (màu, font, logo, token)<br/>2. Khởi tạo repo BE và FE từ branding<br/>3. Repo chạy trên local (Docker Compose)<br/>4. **Git flow** cho mỗi team (nhánh, PR, review, CI)<br/>5. Infra VM (GĐ1 → GĐ2 của PLAN-M2-01)<br/>6. **Contract v1.0 và mock**; dẫn kickoff 10/12 và chốt 15/12<br/>7. Team 17, Team 18 **đánh giá design change theo PMS** (nếu có) | Khởi tạo repo, chạy local, git flow riêng; dự kickoff; review PR contract v1.0 (async); **đánh giá design change theo PMS** (nếu có) | Khởi tạo repo, chạy local, git flow riêng; dự kickoff; review contract v1.0; **đánh giá design change theo PMS** (nếu có), từ đó gửi yêu cầu đổi PMS (async, hạn chế) |
| **T2** Code tính năng | Code xong mọi US của PLAN-M2-02, **gồm PMS Integration**; **ưu tiên PMS thật chạy được trước 22/12** (D04) | Code tính năng, tích hợp PMS qua mock | Code tính năng, tích hợp PMS qua mock; yêu cầu đổi PMS gửi trước 22/12 (mục tiêu) |
| **T3** Deploy và regression | Deploy theo PLAN-M2-01 (GĐ3 → GĐ4), CI/CD, seed data; **PMS lên cloud trước 29/12** (D05); sửa regression | Chuyển sang PMS thật (D04); deploy; test tích hợp trên cloud (D05) | Deploy; test tích hợp với PMS v1.0 trên cloud (D05) |
| **T4** Chỉnh PMS | Thiết kế lại phần PMS cho Squad 4 (rationale trước, AGENTS §4), phát hành **contract v1.1** trước 02/01, deploy lại; drill (GĐ5) | Regression với v1.1 (D08) | **Tích hợp thật với PMS v1.1** (D07), test end-to-end |
| **T5** Dự phòng | Đóng băng, sửa lỗi chặn demo, snapshot, ZIP (GĐ7); **ôn thi** | Đóng băng, ôn thi | Đóng băng, ôn thi |

### 5.1. Cổng cuối tuần

Mỗi cổng kiểm tra **bằng checklist async** (issue hoặc PR), không cần họp; chỉ cổng G1 có họp chung (mục 3). Các cổng là dòng **Cổng cuối tuần** (hình thoi) trong Gantt ở mục 1.

| Cổng | Cuối tuần | Điều kiện qua cổng (high level) |
|---|---|---|
| G1 | 15/12 | Branding có; repo BE, FE chạy local bằng một lệnh; git flow và CI chạy trên PR; VM tạo xong; mỗi team có kết quả đánh giá design change theo PMS (hoặc "không đổi"); **contract v1.0 có approve của cả 3 squad và đã merge**; mock chạy được |
| G2 | 22/12 | Mọi US trong phạm vi chạy trên local; PMS thật chạy trên môi trường chung (D04); test contract xanh |
| G3 | 29/12 | Hệ thống chạy trên cloud, PMS trên cloud (D05); seed data đủ; không còn regression mức chặn |
| G4 | 05/01 | Squad 4 chạy end-to-end với PMS v1.1; Squad 10 vẫn xanh với v1.1 |
| G5 | 09/01 | Hết tolerance: đóng băng tính năng, chỉ còn sửa lỗi chặn demo và nộp |

## 6. Đồng bộ contract khi chưa implement xong

**Vấn đề:** các squad cần gọi PMS (và nhận event) trong khi PMS hoặc service của squad khác chưa xong. Nếu chờ implement thì mọi squad bị xếp hàng nối tiếp và không kịp 4 tuần.

**Cách làm: contract-first.** Thống nhất contract trong tuần đầu, mỗi bên code theo contract, mock thay cho bên chưa xong, CI kiểm tra cả hai bên vẫn khớp contract. Nhờ vậy hầu hết phụ thuộc thành 🟢 async.

![[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/05-contract-sync-v2.excalidraw]]

| # | Quy tắc | Ý nghĩa |
|---|---|---|
| 1 | **Một nguồn duy nhất** | Contract nằm trong `pms-master` (đã chốt với Squad 10 ngày 2026-12-02). Chuyển contract draft sang file máy đọc được: OpenAPI cho REST, JSON Schema cho event Kafka, mỗi endpoint và event có ví dụ |
| 2 | **Version và đóng băng** | v1.0 đóng băng ở G1 (15/12). Sau đó chỉ thêm, không sửa hay xóa (thêm field tùy chọn, thêm endpoint) → v1.x. Thay đổi phá vỡ phải ra version mới chạy song song với bản cũ tới hết M2 |
| 3 | **Mock sinh từ spec** | Mock PMS trả dữ liệu theo ví dụ trong spec; event mẫu được phát theo schema. Bên chưa xong dùng mock, bên đã xong dùng thật, chỉ đổi URL qua biến môi trường |
| 4 | **Seed data chung** | Một bộ ID dùng chung (khách sạn, phòng, provider mẫu) trong ví dụ của spec và seed data, chốt ở tuần đầu |
| 5 | **CI kiểm tra hai phía** | Phía PMS: test response khớp spec. Phía dùng PMS: test chạy với mock. Contract đổi mà một bên chưa theo thì CI đỏ ngay, không đợi tới lúc deploy mới thấy |
| 6 | **Đổi contract qua PR (async)** | Mọi thay đổi qua PR vào `pms-master`, cần review của **mỗi squad bị ảnh hưởng** (D11), ghi changelog, báo trên kênh chung |
| 7 | **Đổi PMS cho Squad 4: tùy nhưng hạn chế** | Squad 4 tự quyết nội dung đổi, nhưng chỉ đổi khi thật cần, ưu tiên dạng thêm (v1.x), gom vào ít PR. Mốc mục tiêu **22/12** (hết T2) để Squad 9 kịp ra v1.1 trong T4, không phải hạn cứng (PQ-303 chốt 2026-12-09) |
| 8 | **Thang tích hợp** | Mock (T1, T2) → PMS thật trên môi trường chung (T2, T3) → PMS v1.1 (T4). Không squad nào tích hợp thật trước khi test với mock đã xanh |

## 7. Nhịp điều phối 3 squad

| Hoạt động | Khi nào | Hình thức | Ai | Đầu ra |
|---|---|---|---|---|
| Kickoff và chốt contract v1.0 | 10/12 và 15/12 | 🤝 Sync | Đại diện mỗi team | Biên bản, contract v1.0, bảng phụ thuộc đã xác nhận |
| Cập nhật tiến độ | Thứ Hai mỗi tuần từ T2 | 💬 Async, văn bản trên kênh chung | Đại diện mỗi team | Mẫu 3 dòng: đã qua cổng nào, phụ thuộc nào đang chặn, thay đổi contract trong tuần |
| Kiểm tra cổng | Cuối mỗi tuần | 💬 Async, checklist trên issue/PR | Mỗi squad tự đánh dấu | Qua hoặc chưa qua, lý do |
| Review PR contract | Khi có PR | 💬 Async, trong 24 giờ (đề xuất) | Mỗi squad bị ảnh hưởng | Approve hoặc góp ý trên PR |
| Họp gỡ chặn | Chỉ khi phụ thuộc chặn có nguy cơ trễ | 🤝 Sync, ngắn | Bên cần + bên cung cấp | Ngày mới hoặc cách lùi (cột "Nếu trễ" ở mục 4) |
| Owner contract PMS | Cả M2 | - | Squad 9, người cụ thể TBD (PQ-304) | Duyệt PR contract, ra version, giữ changelog |

Biên bản các buổi họp sync ghi vào `meeting-minutes/` theo AGENTS §3h.

## 8. Đối chiếu PLAN-M2-01 và rủi ro

Deploy vẫn đi theo [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|PLAN-M2-01]] (AGENTS §3f); plan này chỉ đặt các giai đoạn vào tuần.

| Tuần | Giai đoạn PLAN-M2-01 | Ghi chú |
|---|---|---|
| T1 | GĐ1, GĐ2 | Con trỏ PLAN-M2-01 ghi ngày 2026-11-29 vẫn ở GĐ0, bị chặn bởi PQ-105, PQ-106, PQ-111 (D09). Chưa gỡ thì "infra VM" ở T1 trễ theo |
| T2 | GĐ3 | |
| T3 | GĐ4 | PLAN-M2-01 đề xuất GĐ4 tới 02/01; plan này muốn xong sớm hơn, vào 29/12 (PQ-305) |
| T4 | GĐ5, GĐ6 nếu go | |
| T5 | GĐ7 | |

| Rủi ro | Ảnh hưởng | Cách giảm |
|---|---|---|
| T2 chỉ có 1 tuần để code xong mọi tính năng | Tính năng W3 và bonus không kịp | Ưu tiên wave W1 → W2 → W3 theo PLAN-M2-02; W3 trượt sang T3 nhưng không quá G3 |
| Squad 9 trễ một phụ thuộc chặn (D04, D05, D07) | Squad 10, Squad 4 phải chờ | Squad 9 ưu tiên phần PMS trước tính năng riêng; bên cần dùng cách lùi trong cột "Nếu trễ" |
| Squad 4 đổi PMS phá vỡ Squad 10 | Squad 10 bị vỡ ở T4 | Chỉ thay đổi dạng thêm trong v1.x; thay đổi phá vỡ thì ra version mới chạy song song |
| Làm async nhưng không ai đọc cập nhật | Phát hiện chặn muộn | Mẫu cập nhật cố định, có dòng "đang chặn"; trễ phụ thuộc thì gọi họp gỡ chặn ngay |
| T3 trùng kỳ nghỉ cuối năm | Ít người làm | Mỗi squad tự chốt người trực trong cập nhật tuần T2 |

## 🔗 Liên kết kiến thức
- Bản vẽ: [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/03-gantt-m2-5-weeks-v3.excalidraw|Gantt 5 tuần v3]] · [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/04-squad-coordination-v2.excalidraw|Squad Coordination v2]] · [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/05-contract-sync-v2.excalidraw|Contract Sync v2]]
- [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/02-pending-questions/00-index|PLAN-M2-03 Pending Questions]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|PLAN-M2-01 Roadmap]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/01-overview|PLAN-M2-02 Overview]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-12-d18-pms-shared-design/00-index|HO-M1-12 D18 PMS Shared Design]]
- [[assignment-requirements/milestone-2/01-milestone-2-overview|Milestone 2 Overview]]
