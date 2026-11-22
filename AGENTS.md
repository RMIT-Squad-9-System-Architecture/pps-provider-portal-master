---
tags: [project-rules, pps]
aliases: [PPS Project Rules, PPS Agent Instructions]
---
# PPS Provider Portal — Project Rules

> [!abstract] Phạm vi
> Quy định cấu trúc, trạng thái dự án và cách làm việc trong repository master của PPS Provider Portal. Các quy định này áp dụng cho mọi contributor và mọi tác nhân tự động.

**Điều hướng:** [[00-index|🏠 Project Index]] · [[pps-provider-portal-master/obsidian-skills/obsidian-skills/00-index|Obsidian Skills]]

## 1. Trạng thái dự án

| Hạng mục | Trạng thái hiện tại |
|---|---|
| Milestone 1 | Active |
| Milestone 2 | N/A |
| Repository ứng dụng | Chưa clone; `codebase/` đang để trống và được Git ignore |
| DevOps variable registry | Chưa khai báo biến triển khai; cập nhật tại `technical-documents/devops/` trước khi cấu hình deploy |
| Cấp độ mục tiêu | **Ultimo** cho mọi mảng (người dùng quyết định 2026-11-21) — xem §3b và [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale\|rationale]] |

Chỉ cập nhật trạng thái khi có bằng chứng trong tài liệu hoặc xác nhận của người dùng. Không tự suy diễn tiến độ, quyết định đã duyệt, đóng góp thành viên hay trạng thái triển khai.

## 2. Cấu trúc thư mục và trách nhiệm

| Thư mục                                        | Trách nhiệm                                                                                                                                                                                                                                                                                                                                                                           |
| ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `assignment-requirements/`                     | Lưu yêu cầu assignment và nguồn chính thức. Phải tuân thủ nghiêm ngặt; ưu tiên tối đa hóa điểm theo rubric tại `milestone-1/01-milestone-1-overview.md`. Không sửa nội dung PDF nguồn.                                                                                                                                                                                                |
| `assignment-requirements/clarifications/`     | Lưu từng lượt hỏi – đáp làm rõ yêu cầu với giảng viên (câu hỏi, câu trả lời nguyên văn, cách hiểu đã chốt, tác động). **Bắt buộc đọc trước mỗi phiên làm việc** — xem §3d.                                                                                                                                                                                                                  |
| `c4-rules/`                                    | Bộ quy tắc bắt buộc khi thiết kế, vẽ, review và giải thích sơ đồ C4 (nguồn: CTER AI Harness `domains/system-architecture.md` và `skills/c4/`, cùng quy ước riêng của dự án về Excalidraw và multi-instance). Ưu tiên cao hơn `knowledge/` và sơ đồ cũ.                                                                                                                                |
| `communications-chanel/`                       | Trình bày cách nhóm/squad liên lạc (kênh, mục đích, quy ước). Dùng làm insight cho report, teamwork evidence và Project Charter; cập nhật khi nhóm đổi kênh hoặc cách phối hợp. Không lưu nội dung tin nhắn riêng tư.                                                                                                                                                                 |
| `codebase/`                                    | Chứa các repository ứng dụng sẽ được clone vào sau này. Thư mục này bị ignore toàn bộ; không đưa mã ứng dụng vào repository master.                                                                                                                                                                                                                                                   |
| `design-rationales/`                           | Lưu các quyết định/đề xuất thiết kế kỹ thuật. Mọi prompt thể hiện ý định thay đổi kỹ thuật phải được ghi lại tại đây; phân biệt rõ đề xuất với quyết định đã duyệt.                                                                                                                                                                                                                   |
| `documents/`                                   | Lưu tài liệu phi kỹ thuật của dự án, ví dụ branding và tài liệu stakeholder.                                                                                                                                                                                                                                                                                                          |
| `group-contract/`                              | Lưu nội quy, cam kết và quy trình phối hợp của dự án.                                                                                                                                                                                                                                                                                                                                 |
| `group-contract/pool/`                         | Theo dõi điểm/đóng góp từng thành viên cùng tiêu chí và bằng chứng; không tự chấm hoặc ghi điểm nếu chưa có căn cứ/xác nhận.                                                                                                                                                                                                                                                          |
| `knowledge/`                                   | Lưu kiến thức vận dụng cần tham khảo, đánh giá và cân nhắc trong dự án.                                                                                                                                                                                                                                                                                                               |
| `meeting-minutes/`                             | Lưu biên bản họp dạng Markdown raw. Giữ nguyên nội dung ghi nhận; chỉ bổ sung cấu trúc metadata/điều hướng cần thiết theo Obsidian Skills.                                                                                                                                                                                                                                            |
| `obsidian-skills/`                             | Chuẩn tài liệu bắt buộc. Mọi tài liệu viết hoặc chỉnh sửa trong dự án phải strictly follow các quy định tại đây.                                                                                                                                                                                                                                                                      |
| `sandbox/`                                     | Lưu planning theo dự án/task và handoffs. Mỗi plan/handoff là **một folder có mã định danh** và có dòng trong `sandbox/status-tracking.md` — xem §3c. Handoff có thể ngắn gọn, nhưng phải liên kết tới tài liệu liên quan; khi tạo rationale mới, thêm liên kết tới rationale trong handoff thích hợp.                                                                                                                                                                                            |
| `technical-documents/`                         | Lưu tài liệu kỹ thuật, kiến trúc, SRS/technical updates và các thay đổi kỹ thuật. Mọi thay đổi code/thiết kế kỹ thuật phải cập nhật tài liệu liên quan tại đây.                                                                                                                                                                                                                       |
| `technical-documents/devops/`                  | Registry các biến/cấu hình kiểm soát build, environment và deploy. Với mỗi biến cần ghi tên, mục đích, môi trường/phạm vi, bắt buộc hay tùy chọn, nguồn/owner, quy tắc giá trị và có phải secret hay không. Không commit giá trị secret.                                                                                                                                              |
| `templates/`                                   | Lưu các mẫu tài liệu dùng cho công việc dự án; bổ sung mẫu khi có nhu cầu thực tế, không tạo placeholder. Mẫu biên bản họp nằm tại `templates/01-meeting-minutes/`.                                                                                                                                                                                                                   |
| `templates/03-team-charters/`                  | Mẫu Project Charter chính thức của khóa học (`ProjectCharterTemplate.docx` + `.pdf`). Không sửa file mẫu. Khi được yêu cầu điền: soạn bản nháp Markdown trước tại `group-contract/01-project-charter-milestone-1.md` (theo chuẩn obsidian-skills, thêm vào `group-contract/00-index.md`), sau đó người dùng tự chuyển sang file `.docx` final. Chưa điền khi người dùng chưa yêu cầu. |
| `templates/04-milestone-1-contribution-forms/` | Mẫu Contribution Declaration chính thức (`TeamworkContribution.xlsx`: task × thành viên, Assigned Tasks / Target Date / Date Completed). Không sửa file mẫu; chỉ điền bản copy bằng dữ liệu có bằng chứng từ GitHub Project Board, biên bản họp và `group-contract/pool/`.                                                                                                            |

Mọi thư mục dùng để chứa tài liệu Markdown phải có `00-index.md` làm mục lục. Thư mục chỉ chứa code, PDF hoặc media không bắt buộc có index; các thư mục nội dung hiện chưa có tài liệu vẫn chỉ có index, không tạo placeholder.

## 3. Quy tắc bắt buộc khi viết tài liệu

**Strictly follow `obsidian-skills/` khi tạo hoặc chỉnh sửa bất kỳ tài liệu nào trong dự án — không có ngoại lệ.** Trước khi viết, đọc `obsidian-skills/04-vault-conventions.md`; nếu dùng Mermaid hoặc chart, đồng thời làm theo `03-mermaid-guidelines.md`, `01-obsidian-charts.md` và/hoặc `02-obsidian-chartsview.md`.

- Note nội dung phải theo thứ tự: frontmatter, một H1, callout `[!abstract]` tóm tắt, điều hướng, nội dung, và `## 🔗 Liên kết kiến thức`.
- `00-index.md` là mục lục, không phải note nội dung: có frontmatter `tags: [moc, ...]`, H1, abstract, link lên index cha và bảng danh sách các note/thư mục con.
- Dùng wikilink đường dẫn đầy đủ theo quy ước vault; cập nhật index của thư mục và index cha khi thêm, đổi tên hoặc xóa tài liệu.
- Mermaid phải tương thích với Obsidian và đảm bảo tương phản chữ/nền theo guidelines. Chart phải khai báo đúng cú pháp plugin; radar dùng thang 1–5 và `beginAtZero: true`.
- Biên bản họp giữ nội dung raw; không diễn giải lại quyết định hay phát biểu. Có thể thêm frontmatter, tiêu đề, abstract và điều hướng để đáp ứng chuẩn.
- **Biên bản họp mới bắt buộc tạo từ `templates/01-meeting-minutes/01-meeting-minutes-template.md`** — giữ đủ các mục của mẫu (stand-up phải có did/do/blocks cho từng thành viên theo TW-S04); mục nào không có nội dung thì ghi "Không", không xóa mục. Đặt tên file `NN-YYYY-MM-DD-<loai-hop>.md` và thêm vào `meeting-minutes/00-index.md`.
- **Biên bản họp chia folder theo sprint** (1 sprint = 1 tuần): mọi biên bản đặt trong `meeting-minutes/sprint-N-DD-MM-YYYY/`, với `N` là số sprint và `DD-MM-YYYY` là ngày bắt đầu sprint (ngày Sprint Planning), ví dụ `meeting-minutes/sprint-1-22-11-2026/`. Không đặt biên bản trực tiếp ở `meeting-minutes/`.
  - Mỗi folder sprint có `00-index.md` (MOC) liệt kê biên bản của sprint đó, link ⬆ lên `meeting-minutes/00-index.md`; `meeting-minutes/00-index.md` liệt kê từng folder sprint, không liệt kê trực tiếp từng biên bản.
  - `NN` trong tên file đánh số lại từ `01` trong mỗi folder sprint, theo thứ tự thời gian.
  - Điều hướng của biên bản trỏ về index sprint và Meeting Minutes; tạo folder sprint mới khi có buổi Sprint Planning của sprint mới.
- Khi viết report, Project Charter hoặc tài liệu teamwork có nhắc tới cách nhóm phối hợp, đối chiếu và trích dẫn `communications-chanel/`; nếu thực tế khác tài liệu, hỏi người dùng trước khi cập nhật.
- **Project Charter** (M1-D02, TW-E04; thiếu bị phạt 2 điểm theo P4): giữ đúng cấu trúc `templates/03-team-charters/ProjectCharterTemplate.pdf` (General Project Information → Project Details: Vision, Success Metrics, Risks, Milestones, Team Rules → Approval Signatures). Nội dung charter viết bằng tiếng Anh để chuyển thẳng sang `.docx`; phần khung Obsidian và ghi chú viết tiếng Việt. Trường chưa có căn cứ ghi `[CẦN ĐIỀN: ...]`, không tự bịa tên thành viên, PM, lecturer hay ngày.
- **Contribution Declaration** (TW-S09, TW-E01, P2): điền theo `templates/04-milestone-1-contribution-forms/TeamworkContribution.xlsx`; mỗi thành viên phải có deliverable/feedback cho đủ 5 nhóm việc của TW-S07 và kèm bằng chứng GitHub. Không tự ghi đóng góp khi chưa có bằng chứng/xác nhận.

## 3b. Cấp độ mục tiêu: luôn thiết kế theo Ultimo

**Mọi thiết kế, sơ đồ, data model, API contract, kế hoạch và triển khai mặc định nhắm cấp Ultimo** (cấp cao nhất trong Simplex / Medium / Ultimo), để đạt dải Excellent của rubric. Lý do và trade-off: [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale|Ultimo Target Tier Rationale]].

| Mảng | Mục tiêu Ultimo | Requirement |
|---|---|---|
| Backend | Microservices + Kafka giữa service, DB riêng mỗi service, API Gateway, Service Discovery có credential, rate limit, circuit breaker, giao tiếp PMS qua Kafka | BE-U01 → BE-U09 |
| Frontend | Headless component, giữ tầng UI / hook / service (+ state riêng) | FE-U01, FE-U02, FE-L01 → FE-L05 |
| Deployment (M2) | ≥ 5 máy/team theo phân bổ Máy 1–5, Docker hóa; Kubernetes là điểm cộng | DEP-U01 → DEP-U06 |
| Tích hợp | Kafka request/response với partner thật, correlation, resend | INT-U01 → INT-U03 |
| Teamwork | DoD dạng checkbox, < 10% task Done không hợp lệ, contract có ví dụ JSON | TW-U01 → TW-U06 |
| Tính năng PP | Mọi ID `PP-*-U*`; nhóm không có Ultimo (2.4 Phòng, 2.8 Giảm giá) thì làm cấp cao nhất có | PP SRS |

1. **Ultimo không có nghĩa là bỏ cấp dưới.** Yêu cầu Simplex/Medium **không bị thay thế** vẫn phải đáp ứng (ví dụ email kích hoạt, validate ở cả FE và BE, archive phòng). Chỉ bỏ cách làm cũ khi bản gốc ghi rõ cấp cao **thay thế** nó (JWS → JWE, thanh toán trực tiếp → escrow, REST/Socket → Kafka, N-Tier → microservices); khi đó chỉ thiết kế và demo bản thay thế.
2. Mỗi thành phần thiết kế phải trace được tới ID requirement; khi review, kiểm tra đủ ID Ultimo **và** các ID cấp dưới còn hiệu lực.
3. **Không tự hạ cấp.** Muốn hạ một mảng xuống Medium/Simplex (do thời gian, nhân lực, rủi ro M2) thì phải hỏi người dùng, sau đó ghi rationale mới và cập nhật bảng trạng thái §1.
4. Chỗ requirement mơ hồ (danh sách trong [[assignment-requirements/vi/03-provider-portal-srs-vi#Các điểm bất thường trong bản gốc|PP SRS — điểm bất thường]]) thì trước hết tra [[assignment-requirements/clarifications/00-index|Clarifications]] (§3d); nếu chưa có câu trả lời của giảng viên mới chọn cách hiểu đáp ứng mức Ultimo chặt hơn và ghi lại giả định.

## 3a. Quy tắc bắt buộc khi vẽ C4

**Mọi sơ đồ C4 (Context, Container, Component, Sequence, Deployment) phải vẽ bằng Excalidraw** theo hướng dẫn `obsidian-skills/05-excalidraw.md`, và strictly follow bộ quy tắc trong `c4-rules/` — không dùng Mermaid/PlantUML cho sơ đồ C4 chính thức.

1. Đọc theo thứ tự trước khi vẽ: `c4-rules/01-c4-modeling-rules.md` (nguồn ưu tiên cao nhất) → `02-c4-level-rules.md` → `03-excalidraw-c4-drawing.md` → `04-c4-review-and-discussion.md`.
2. Khi xung đột: `c4-rules/01` thắng các note còn lại; `c4-rules/` thắng `knowledge/`, tài liệu khóa học và sơ đồ cũ — ghi rõ convention đã dùng.
3. Luôn chạy mandatory checks **L1** (đủ Controller → Service → Domain Model ← Repository → database) và **L2** (`Discovery Service` cho microservices) trước khi hoàn thành.
4. **Container nhiều instance**: vẽ đúng N box giống nhau chồng lên nhau, lệch nhẹ (phải + xuống) để thấy là nhiều instance, box trên cùng ghi `<Name> x N`; autoscale vẽ theo số tối thiểu và ghi `Instances: min..max` (chi tiết MI-1 → MI-9 trong `c4-rules/03-excalidraw-c4-drawing.md`).
5. Lưu file `.excalidraw.md` trong `technical-documents/c4/`, kèm note giải thích (spec, traceability, design discussion 7 mục) và cập nhật index.

## 3c. Quy tắc bắt buộc cho `sandbox/`: mã định danh và status tracking

**Strictly follow — không có ngoại lệ.** Mọi plan và handoff phải có mã định danh ở **tên folder** và phải được theo dõi trong [[sandbox/status-tracking|Status Tracking]].

| Loại | Mã định danh | Tên folder | Vị trí |
|---|---|---|---|
| Plan | `PLAN-M<n>-<NN>` | `plan-m<n>-<NN>-<slug>/` | `sandbox/planning/plan-milestone-<n>/` |
| Handoff | `HO-M<n>-<NN>` | `ho-m<n>-<NN>-<slug>/` | `sandbox/handoffs/handoffs-milestone-<n>/` |

1. **Mỗi plan/handoff = một folder** mang mã định danh (ví dụ `sandbox/planning/plan-milestone-1/plan-m1-01-c4-container/`). Tên file bên trong không bắt buộc có mã, nhưng frontmatter của file chính và của `00-index.md` trong folder phải có `id: <MÃ>`. Không đặt file plan/handoff trực tiếp trong folder milestone.
2. `NN` tăng dần trong từng milestone và loại, **không tái sử dụng** kể cả khi plan/handoff bị hủy. Trước khi cấp mã mới, đọc `sandbox/status-tracking.md` để lấy số kế tiếp.
3. Mỗi folder có `00-index.md` (MOC) link ⬆ lên index milestone; index milestone liệt kê folder theo cột ID.
4. **`sandbox/status-tracking.md` là một bảng duy nhất** chứa mọi plan và handoff. Bất cứ khi nào tạo plan/handoff, đổi trạng thái, đổi owner, hoàn thành hay hủy → cập nhật dòng tương ứng **cùng đợt** với thay đổi. Có plan nào thì phải có dòng ở đây; không xóa dòng cũ.
5. Trạng thái chỉ dùng: ⚪ Draft · 🟡 In Progress · 🔴 Blocked · 🟢 Done · ⚫ Cancelled. Owner và tiến độ chỉ ghi khi có căn cứ/xác nhận (theo §1); chưa có thì `[CẦN ĐIỀN]`.
6. Plan và handoff liên quan nhau thì liên kết chéo bằng mã (cột "Liên kết liên quan" và trong nội dung note).

## 3d. Quy tắc bắt buộc: đọc và ghi `clarifications/`

**Strictly follow — không có ngoại lệ.** `assignment-requirements/clarifications/` lưu các lượt hỏi – đáp làm rõ yêu cầu với giảng viên.

1. **Mỗi phiên làm việc**, trước khi thiết kế, review, lập kế hoạch hay trả lời câu hỏi về yêu cầu: đọc [[assignment-requirements/clarifications/00-index|Clarifications]] và các note liên quan tới việc đang làm.
2. **Thứ tự ưu tiên khi diễn giải yêu cầu:** câu trả lời đã có của giảng viên trong `clarifications/` > bản gốc PDF trong `assignment-requirements/` > bản dịch `vi/` > giả định của nhóm. Nếu clarification khác bản gốc, làm theo clarification và trích dẫn mã `CL-NN` trong tài liệu/rationale liên quan.
3. Với chỗ mơ hồ (§3b.4): kiểm tra `clarifications/` trước; chỉ khi chưa có câu trả lời mới chọn cách hiểu Ultimo chặt hơn và ghi giả định — đồng thời đề xuất người dùng hỏi giảng viên.
4. Ghi mỗi lượt làm rõ thành một note `NN-YYYY-MM-DD-<chu-de>.md` với `id: CL-NN`, theo quy ước trong index của folder: câu hỏi và câu trả lời giữ **nguyên văn**, tách riêng phần "Cách hiểu đã chốt" và "Tác động". Cập nhật bảng trong `clarifications/00-index.md`.
5. Khi một clarification làm thay đổi cách hiểu yêu cầu: cập nhật tài liệu bị ảnh hưởng (`technical-documents/`, `design-rationales/`, plan trong `sandbox/`) cùng đợt và đổi trạng thái note sang 🔁 Đã áp dụng.
6. Không tự ghi câu trả lời của giảng viên khi chưa có bằng chứng từ người dùng.

## 4. Quy trình cập nhật và lưu vết

1. Với yêu cầu/ý định thay đổi kỹ thuật, tạo hoặc cập nhật rationale trong `design-rationales/`; ghi bối cảnh, quyết định/đề xuất, lựa chọn thay thế, trade-offs, tác động quality attributes và trạng thái phê duyệt.
2. Cập nhật các tài liệu liên quan trong `technical-documents/` cùng đợt với thay đổi code/thiết kế. Ghi rõ nguồn yêu cầu và liên kết rationale; không khẳng định điều chưa được xác minh.
3. Với planning hoặc giao việc, ghi kế hoạch trong `sandbox/planning/`; khi chuyển công việc/tạo rationale cần handoff trong `sandbox/handoffs/` với link tới tài liệu liên quan. Mọi plan/handoff phải có folder mang mã định danh và dòng tương ứng trong `sandbox/status-tracking.md` (§3c).
4. Trước khi deploy, cập nhật variable registry trong `technical-documents/devops/`; không đặt secret thật trong tài liệu, source code hoặc repository.
5. Đối chiếu mọi thiết kế/triển khai với yêu cầu chính thức và rubric; ưu tiên phương án có bằng chứng cho functional requirements, architecture requirements, trade-offs, teamwork và khả năng giải trình trong presentation.

## 5. Milestone Tracking

| Index | Status |
|---|---|
| Milestone-1 | Active |
| Milestone-2 | N/A |

## 🔗 Liên kết kiến thức
- [[00-index|Project Index]]
- [[pps-provider-portal-master/obsidian-skills/obsidian-skills/00-index|Obsidian Skills]]
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
- [[technical-documents/devops/00-index|DevOps Documentation]]
- [[c4-rules/00-index|C4 Rules]]
- [[communications-chanel/00-index|Communications Channel]]
- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[sandbox/status-tracking|Sandbox Status Tracking]]
- [[templates/01-meeting-minutes/01-meeting-minutes-template|Meeting Minutes Template]]
