---
id: PLAN-M2-05
tags: [planning, milestone-2, squad-meeting, slides, agent-workflow, pps]
aliases: [Squad Meeting Slides Plan, Kế hoạch slide squad meeting 09/12]
status: In Progress
created: 2026-12-09
updated: 2026-12-09
---
# 🎤 Squad Meeting Slides Plan (2026-12-09)

> [!abstract] Tóm tắt
> Hai bộ slide HTML cho squad meeting 2026-12-09, 8PM, Microsoft Teams. Bản rút gọn theo yêu cầu người dùng (2026-12-09): **Deck 1** (9 slide) chỉ trình bày trực quan repos, cây folder, cấu trúc repo master, `00-index.md` làm mục lục, mô hình `sandbox/`, quy trình làm việc với agent và bước tiếp theo cho Squad 4 (biên bản mục 4.1, 4.2). **Deck 2** (4 slide) chỉ show Gantt v3, zoom vào phần đồng bộ PMS tuần đầu, rồi luồng integrate PMS (biên bản mục 4.4, 4.5 và PLAN-M2-03). Visual theo PLAN-M1-03; chữ trên slide bằng tiếng Việt (PQ-601). Slide đã sinh và kiểm bằng Chrome; còn điền `[TO FILL]` sau họp.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-05-squad-meeting-slides/00-index|PLAN-M2-05]] · [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]]

## 📦 Output

| Đầu ra | Link |
|---|---|
| Mục lục bài trình bày | [[documents/presentations/m2-squad-meeting-2026-12-09/00-index\|Squad Meeting 2026-12-09]] |
| Deck 1 | [agentic-workflow-onboarding.html](../../../../documents/presentations/m2-squad-meeting-2026-12-09/agentic-workflow-onboarding.html) |
| Deck 2 | [squad-planning.html](../../../../documents/presentations/m2-squad-meeting-2026-12-09/squad-planning.html) |

## 1. Mục tiêu và nguồn

| Deck | Mục tiêu | Nguồn duy nhất |
|---|---|---|
| 1 Agentic workflow onboarding | Squad 4 hiểu các repo, cách dùng agent trong repo master, cài Obsidian để đọc tài liệu; gửi GitHub account | [[pps-provider-portal-master/meeting-minutes/sprint-3-07-12-2026/01-2026-12-09-squad-meeting-squad-4-onboarding\|Biên bản khung 09/12]] mục 4.1 → 4.3, bản vẽ `assets/01` → `04`; AGENTS.md §2, §3 |
| 2 Squad planning | Ba squad hiểu lịch 5 tuần, cách làm async, phụ thuộc chặn và luồng integrate PMS tuần này; chốt PQ-302, PQ-306 và lịch chung | [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/01-squad-milestone-plan\|PLAN-M2-03]] §1 → §8, sổ PQ của PLAN-M2-03; biên bản mục 4.4, 4.5, 5, 6 |

Slide không thêm điều nguồn chưa có. PLAN-M2-03 đang là bản nháp nên deck 2 ghi rõ "Draft · dates proposed". PLAN-M2-03 đổi thì rà lại deck 2 trước khi trình bày lại.

## 2. Ràng buộc visual (theo PLAN-M1-03 §2, §4)

| # | Ràng buộc | Cách kiểm |
|---|---|---|
| R1 | Không em dash (U+2014), en dash (U+2013) | Đếm ký tự trên hai file HTML: 0 |
| R2 | Nền `#0B1E3F`, chữ trắng, phụ `#C9D6EE`, nhấn `#FF3355`, font Inter 400/600/800 | Token CSS copy nguyên từ deck M1 |
| R3 | Ít chữ, nhiều sơ đồ SVG inline; mỗi slide một tiêu đề | Rà bằng ảnh chụp |
| R4 | Element hiện dần theo `data-step`; `←` lùi; `F` toàn màn hình; `#n` mở slide n | Engine copy từ deck M1 |
| R5 | Logo RMIT ở slide tiêu đề và góc mỗi slide; slide mở section và nhãn section ở góc | Rà bằng ảnh chụp |
| R6 | Không bịa tên, ngày, owner; chỗ thiếu ghi `[TO FILL]` | Rà với biên bản và PLAN-M2-03 |
| R7 | File tự chứa, chỉ tải Inter từ Google Fonts; SVG nguồn copy vào `assets/`, không sửa bản gốc | Mở trực tiếp bằng Chrome |

## 3. Dàn ý

### 3.1. Deck 1: Agentic workflow onboarding (9 slide)

| # | Slide | Hình |
|---|---|---|
| 1 | Tiêu đề | Logo RMIT |
| 2 | Four master repos, one organization | Organization → 4 repo, Squad 4 vào `pms-master` (cần GitHub account) |
| 3 | Docs in master, code in codebase/ | Cây folder local: vault cha, các repo master, `AGENTS.md`, `obsidian-skills/`, `codebase/` git-ignored |
| 4 | Every master repo has the same shape | `AGENTS.md` (hub) → Requirements, Rules, Decisions, Outputs, Tracking, Code |
| 5 | 00-index.md: mục lục của mọi folder | Chuỗi index từ gốc tới folder plan (`00-index.md` → `sandbox/` → `planning/` → `plan-milestone-2/` → `plan-m2-05-<slug>/`), mỗi index link ⬆ index cha; khung một `00-index.md` (frontmatter `moc`, H1, abstract, điều hướng, bảng Danh sách, Liên kết kiến thức); quy tắc thêm, đổi tên, xóa note thì cập nhật index folder và index cha (AGENTS §2, §3) |
| 6 | sandbox/: plan nào cũng truy vết được | Cây `sandbox/` (planning, handoffs, `NN-pending-questions/`, `status-tracking.md`, ví dụ PLAN-M2-03, HO-M1-12); vòng PLAN → PQ → Đầu ra → HO, tất cả ghi vào `status-tracking.md`; 5 trạng thái; mã không tái sử dụng (AGENTS §3c) |
| 7 | Quy trình làm việc với agent | 1 Tag `@AGENTS.md` + skills → 2 Đọc context (AGENTS, clarifications, forum, sổ PQ; §6.1 bước 3, 4) → 3 Tạo plan riêng trong `sandbox/` (PLAN-Mn-NN, §3c) → Plan được duyệt? (Chưa: sửa plan, chốt PQ) → 4 Thực hiện trên nhánh `feature/<tên>/...` → 5 Tạo PR, review → 6 Merge tài liệu vào `main` → Cần đổi rule? (Có: cập nhật AGENTS.md, rule và bảng folder) → Xong: status-tracking, handoff (§6.1 bước 6 → 8). Thay sơ đồ cũ (Tag → Read → Trace → Work) theo góp ý người dùng 2026-12-09 |
| 8 | Bước tiếp theo cho Squad 4 | (1) Gửi danh sách họ tên + GitHub username → Squad 9 add vào organization và `pms-master`; (2) Cử một người PIC cho PMS integration → làm việc với Squad 9 (input PMS, review PR đổi contract). Chưa ghi tên người, Squad 4 tự cử |
| 9 | Hỏi đáp | |

### 3.2. Deck 2: Squad planning (4 slide)

| # | Slide | Hình | Nguồn |
|---|---|---|---|
| 1 | Tiêu đề | Logo RMIT, nhãn "Draft · dates proposed" | |
| 2 | Milestone 2 trên một trang | Gantt v3 đầy đủ; bước 1 khoanh vùng "Đồng bộ chung cả 3 squad" tuần T1; bước 2 zoom vào vùng đó (kickoff, review contract, đánh giá design change, chốt v1.0) | PLAN-M2-03 §1, §3 |
| 3 | Squad 4 → Squad 9 → Squad 4 → Squad 10 | Luồng 6 bước theo 3 làn squad | Biên bản 4.5 |
| 4 | Hỏi đáp | | |

Bản đầy đủ trước khi rút gọn (20 + 28 slide) có thêm: action GitHub account, AGENTS hub, trace, Obsidian setup; timeline, bảng 3 squad × 5 tuần, nguyên tắc async, phụ thuộc chặn, cổng, contract-first, việc cần chốt, rủi ro. Người dùng bỏ vì quá nhiều; nội dung đó vẫn nằm trong biên bản và PLAN-M2-03.

## 4. Trạng thái các bước

| Bước | Việc | Trạng thái |
|---|---|---|
| 1 | Đọc biên bản khung, PLAN-M2-03, deck M1 | 🟢 2026-12-09 |
| 2 | Tạo `documents/presentations/m2-squad-meeting-2026-12-09/`, copy logo và SVG | 🟢 2026-12-09 |
| 3 | Sinh hai deck HTML | 🟢 2026-12-09 |
| 4 | Kiểm bản đầy đủ: chụp 48 slide bằng Chrome headless, sửa đường kẻ bị cắt (dash 1200), nhãn đè mũi tên, vạch tolerance đè chữ T5; R1 = 0 | 🟢 2026-12-09 |
| 5 | `00-index.md` cho folder output, cập nhật `documents/presentations/00-index.md` | 🟢 2026-12-09 |
| 5b | Rút gọn theo người dùng: deck 1 còn 6 slide, deck 2 còn 4 slide (Gantt + zoom + luồng PMS); kiểm lại bằng Chrome | 🟢 2026-12-09 |
| 5c | Thêm slide mô hình `sandbox/` vào deck 1 (7 slide); dịch toàn bộ chữ trên hai deck sang tiếng Việt (PQ-601); kiểm lại bằng Chrome | 🟢 2026-12-09 |
| 5d | Vẽ lại slide quy trình agent theo AGENTS §3c, §6.1 (plan riêng → duyệt → thực hiện → PR → merge → cập nhật AGENTS.md nếu đổi rule); thêm slide `00-index.md` làm mục lục (deck 1 thành 8 slide); kiểm lại bằng Chrome | 🟢 2026-12-09 |
| 5e | Thêm slide "Bước tiếp theo cho Squad 4" (GitHub username, PIC PMS integration) trước Hỏi đáp; deck 1 thành 9 slide; kiểm lại bằng Chrome | 🟢 2026-12-09 |
| 6 | Sau họp: nếu Gantt v3 hoặc luồng PMS đổi (PLAN-M2-03, biên bản 4.5) thì copy lại SVG và sửa slide | ⚪ Chờ họp |
| 7 | Đổi plan sang 🟢, cập nhật status-tracking | ⚪ Sau bước 6 |

## 5. Lưu ý

- Slide không ghi tên GitHub organization: biên bản ghi `8Knights-Squad-System-Architecture`, link PR gần đây dùng `RMIT-Squad-9-System-Architecture`.
- Không làm script nói (người dùng không yêu cầu); PQ-602 đóng 2026-12-19: không làm.
- Câu hỏi còn mở: [[sandbox/planning/plan-milestone-2/plan-m2-05-squad-meeting-slides/02-pending-questions/00-index|Pending Questions]].

## 🔗 Liên kết kiến thức
- [[pps-provider-portal-master/meeting-minutes/sprint-3-07-12-2026/01-2026-12-09-squad-meeting-squad-4-onboarding|Squad Meeting - Onboarding Squad 4 - 2026-12-09]]
- [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/01-squad-milestone-plan|PLAN-M2-03 Squad Milestone Plan]]
- [[sandbox/planning/plan-milestone-1/plan-m1-03-progress-meeting-slides/01-progress-meeting-slides-plan|PLAN-M1-03 Progress Meeting Slides Plan]]
- [[documents/presentations/m2-squad-meeting-2026-12-09/00-index|Squad Meeting 2026-12-09 (slides)]]
