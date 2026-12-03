---
tags: [group-contract, project-charter, milestone-1, pps]
aliases: [Project Charter M1, Project Charter Team 17]
date: 2026-12-02
status: draft
---
# 📜 Project Charter - Milestone 1 (Squad 9, Team 17)

> [!abstract] Tóm tắt
> Bản nháp Markdown của Project Charter (M1-D02, TW-E04; thiếu bị phạt 2 điểm theo P4), theo đúng cấu trúc `templates/03-team-charters/ProjectCharterTemplate.pdf`. Nội dung charter viết tiếng Anh để chuyển thẳng sang `.docx`; bản đã điền nằm ở `submissions/milestone-1/ProjectCharter-Squad9-Team17.docx`. Nguồn: biên bản họp, AGENTS.md §1, §3b, §3f, kênh liên lạc. Ô chưa có căn cứ ghi `[TO FILL: ...]`.

**Điều hướng:** ⬆ [[group-contract/00-index|Group Contract]] · [[AGENTS|Project Rules and State]]

> [!warning] Còn phải xác nhận trước khi nộp
> 1. Project Manager (đại diện team): biên bản cho thấy Luong Chi Bach chủ trì và làm thư ký mọi buổi họp, nhưng chưa có quyết định chính thức.
> 2. Group A hay B của Squad 9.
> 3. Họ tên đầy đủ của giảng viên Tri Huynh.
> 4. Thời gian phản hồi tối đa (đề xuất 24 giờ, chưa có trong biên bản).
> 5. Chữ ký của ba thành viên trên file `.docx`.

## 1. General Project Information

| Field | Value |
|---|---|
| Project name | RoomScanner - Provider Portal (PPS) |
| Squad name | Squad 9 - RoomScanner (Group [TO FILL: A or B]) |
| Team code | Team 17 - Provider Portal (partner team: Team 18 - Customer Portal) |
| Project manager | [TO FILL: team representative; Luong Chi Bach facilitates all sprint meetings] |
| Team members | Luong Chi Bach (s4029308) · Tran Nhat Minh (s3977767) · Tran Dinh Hai (s3944192) |
| Stakeholders | Lecturers: Trinh Tuan Dat; [TO FILL: full name of Tri Huynh]. Partner teams: Team 18 (Customer Portal, Squad 9); Squad 10 (Teams 19, 20) for the shared PMS |
| Expected start date | 22 November 2026 (Sprint 1 Planning) |
| Expected date of completion | 13 January 2027, 18:00 (Milestone 2 deadline) |
| Date of document | 2 December 2026 |

## 2. Project Details

### 2.1. Vision

- **Features and user benefits.** A Provider Portal where accommodation providers in Vietnam and Thailand register (email activation and Google sign-in), manage their profile and logo, branches, rooms and room images, discounts and the PMS subscription; approve customer bookings; receive payments through escrow; see ratings; and announce events to customers who favourited them. The portal serves the Customer Portal of our squad through a search and booking API and publishes rooms to the shared Property Management System (PMS) used by both squads. Bonus features (escrow, event announcements, full-text search) are included.
- **Backend architecture (Ultimo).** Seven microservices with a database per service (PostgreSQL split by country), Redis and Elasticsearch; Kafka between services and with the Customer Portal and PMS (request/response with correlation and resend); an API Gateway with authentication, rate limiting and circuit breakers; a Discovery Service with per-service credentials; encrypted tokens (JWE) revoked on logout.
- **Frontend architecture (Ultimo).** React, TypeScript and Vite with Redux Toolkit; headless components and clear UI / hook / service / state layers so screens can be reused and restyled without touching logic.
- **Deployment.** Docker containers on Google Cloud across at least five machines per team (backend x 2, frontend, database and cache), sharing Kafka, the API Gateway and the Discovery Service with the Customer Portal team, plus a shared PMS machine; Docker Compose first, Kubernetes (k3s) as a stretch goal.
- **Design properties.** Maintainable, extensible, resilient, scalable, secure and performant; every design element traces back to a requirement ID.

### 2.2. Success Metrics

- 100% of Ultimo requirement IDs, and the lower-level IDs they do not replace, are traced to a service, entity and diagram in the traceability matrix.
- The full C4 diagram set required by the brief is delivered in Excalidraw and reviewed by at least one other member.
- The squad data model is identical in the Customer Portal and Provider Portal submissions; the API contract (with JSON examples) and the PMS contract are agreed by all partner teams.
- At least two stand-ups per week, each with did / do / blocks for every member, uploaded to the GitHub Project within 24 hours; one retrospective per sprint.
- Every task is a GitHub issue with an assignee, reviewer, due date and Definition of Done checklist; fewer than 10% of Done tasks fail their checklist; every change reaches `main` through a reviewed pull request.
- Milestone 2: the system runs on at least five machines, integrates with the Customer Portal and PMS through Kafka, and passes the planned failure drills.

### 2.3. Risks

- **Small team and tight timeline:** three members cover data model, architecture, UX/UI, report and development. Mitigation: work split into weekly batches with deadlines and reviewers.
- **Dependency on partner teams:** squad data model and API contract depend on Team 18; the PMS depends on Squad 10. Mitigation: integration deadlines recorded in stand-up minutes, a mock partner when a partner is late.
- **Ambiguous requirements:** mitigated by asking the lecturer and recording each answer as a clarification before designing.
- **Cloud limits:** free-trial accounts cap CPU (8 vCPU per account) and the database machine is a single point of failure. Mitigation: measured capacity budget, nightly off-site backups.
- **New technology:** Kafka, Kubernetes and Elasticsearch are new to some members. Mitigation: early practice tasks and knowledge notes in the repository.
- **Inconsistent documents** when several designs change at once. Mitigation: one source document per decision, pending questions in one register, review before merge.

### 2.4. Milestones

- **Sprint 1 (22 Nov - 29 Nov 2026):** set up the GitHub Project board and repositories; clarify requirements with the lecturer; choose the two countries; draft the first design (service decomposition, database per service, Kafka topics); data model v1; storage, messaging, edge security and frontend architecture designs; backend and frontend container diagrams.
- **Sprint 2 (30 Nov - 4 Dec 2026):** squad data model agreed with Team 18; backend and frontend component diagrams, feature-flow sequences, deployment view, quality-attribute justification and shared PMS design; close pending questions; write, review and submit the Milestone 1 report by Thursday 4 December 18:00.
- **Sprints 3 onward (Dec 2026 - 13 Jan 2027):** set up Google Cloud and the shared machines; implement the microservices and the frontend; integrate with the Customer Portal and PMS through Kafka; deploy on at least five machines; run failure drills; submit Milestone 2.

### 2.5. Team Rules

- **Communication.** Microsoft Teams for meetings, stand-ups and task assignment; the team Messenger group for technical discussion and reviews; the squad Messenger group for integration with Team 18. One sprint lasts one week, with Sprint Planning and a Retrospective at the end of each week.
- **Stand-ups.** At least two stand-ups per week, recording did / do / blocks for each member, uploaded to the GitHub Project (Documentation column) within 24 hours. Blocks caused by partner teams are written in the minutes on and before the agreed deadline.
- **Project board.** Every task is a GitHub issue on the GitHub Project with an assignee, reviewer, due date and effort; status is updated as soon as work starts or finishes. Work happens on `feature/<name>/...` branches and reaches `main` only through a pull request reviewed by another member.
- **Response time.** Members reply to team requests within [TO FILL: proposed 24 hours], except non-working days.
- **Countermeasure.** If a member misses a task or deadline, the team assigns a smaller task to be finished within 48 hours; if it is still not delivered at the required quality, the team informs the Course Coordinator as soon as possible.

## 3. Approval Signatures

By signing below, each member commits to the objectives, rules, and guidelines outlined in this Project Charter.

| Member 1 | Member 2 | Member 3 |
|---|---|---|
| Luong Chi Bach (s4029308) | Tran Nhat Minh (s3977767) | Tran Dinh Hai (s3944192) |
| [TO FILL: signature] | [TO FILL: signature] | [TO FILL: signature] |

## 🔗 Liên kết kiến thức
- [[group-contract/00-index|Group Contract]]
- [[communications-chanel/01-communication-channels|Communication Channels]]
- [[meeting-minutes/00-index|Meeting Minutes]]
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
- [[submissions/00-index|Submissions]]
