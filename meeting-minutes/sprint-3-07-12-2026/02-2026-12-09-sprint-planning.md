---
tags: [meeting-minutes, pps, sprint-planning, pms, devops]
aliases: [Sprint 3 Planning 2026-12-09, Sprint 3 Planning]
date: 2026-12-09
time: "[CẦN ĐIỀN]"
meeting-type: Sprint Planning
channel: "[CẦN ĐIỀN]"
milestone: Milestone-2
sprint: Sprint 3
facilitator: Luong Chi Bach
note-taker: Luong Chi Bach
github-board-uploaded: true
---
# 📝 Sprint 3 Planning - 2026-12-09

> [!abstract] Tóm tắt
> Chọn task cho Sprint 3 (tuần T1 của PLAN-M2-03) và giao người. Anh Minh là PIC tích hợp PMS: chốt design và contract với các squad trước 9h sáng 13/12. Bách làm bộ branding (hạn 13h 10/12), chốt git flow develop → main (tài liệu xong 23h30 09/12), khởi tạo codebase và repo GitHub (hạn 21h 12/12). Anh Minh lo tài khoản cloud (hạn 13/12). Anh Hải lo CI/CD GitHub Actions (hạn 9h 13/12) và domain (hạn 21h 12/12).

**Điều hướng:** [[pps-provider-portal-master/meeting-minutes/sprint-3-07-12-2026/00-index|🏃 Sprint 3]] · [[pps-provider-portal-master/meeting-minutes/00-index|🏠 Meeting Minutes]] · ← Prev [[pps-provider-portal-master/meeting-minutes/sprint-3-07-12-2026/01-2026-12-09-squad-meeting-squad-4-onboarding|Squad Meeting - Onboarding Squad 4 - 2026-12-09]]

## 1. Thông tin cuộc họp

| Hạng mục | Nội dung |
|---|---|
| Ngày / giờ | 2026-12-09, [CẦN ĐIỀN: HH:mm-HH:mm] |
| Loại họp | Sprint Planning (Sprint 3) |
| Kênh | [CẦN ĐIỀN] |
| Có mặt | [CẦN ĐIỀN: xác nhận] 1. Luong Chi Bach (s4029308)<br>2. Tran Nhat Minh (s3977767)<br>3. Tran Dinh Hai (s4041605) |
| Vắng (lý do) | [CẦN ĐIỀN] |
| Chủ trì / Thư ký | Luong Chi Bach (s4029308) / Luong Chi Bach (s4029308) |

## 2. Agenda

1. Tích hợp PMS: chốt design và contract với các squad (1.1)
2. Bộ branding (1.2)
3. Git flow develop → main (1.3)
4. Khởi tạo infra: codebase và repo GitHub, tài khoản cloud, CI/CD, domain (1.4)

## 3. Stand-up: Did / Do / Blocks

Không (buổi Sprint Planning, không phải stand-up).

## 4. Nội dung thảo luận

Ghi raw theo nội dung ghi nhận trong buổi họp:

```text
1-Brief task tuàn này
1.1-Anh Minh PIC vụ PMS Integraitons trong tuần anfy phải chốt trước thứ y (12/12) để bước vào implementations
DOD:
- Update lại hết toàn bộ design và finalize với các nhốm khác về design PMS.
- Tất cả các squad liên quan phải đồng bộ design.
-chốt contract
-quy trình (bách gửi lại hình ảnh sau)
-deadline 9h sáng 13/12
____

- lấy design walkthrough là source of truth về khía cạnh design.

_____________________
1.2. tạo bộ branding. (Deadline: 13h 10/12/2026)
- output: .svg bộ branding
- gửi cho team cps và team squad khác.

____________________
1.3. Chốt git flow
- develop.
- main.
mọi branch nhập vào develop sau đó nhập từ develop lên main.
- develop thì check từ dev xong merge lại dev.
-acpt test + load test + integration ở thằng develop
- pick lên main = production. --> regression test.
 -update tài liệu (23h30 09/12).

____________________
1.4. Khởi tạo infra:
- codebase + git hub repos (tạo rule không merge main). (bách deadline: 9h tối thứ 7)
- cloud service accounts. (Anh Minh Deadline: 13/12 Setup Account + Cần huy động anh em gửi thẻ tín dụng. tạo froupchat + tin nhắn tự hủy)
- ci/cd github actions. (depend vào codebase) (anh hải)
____
CI/CD: Bách specify DOD.
Deadline: 9h sáng chủ nhật. tuần này

_____
- domain. (mua hoặc đăng ký educational accounts) (Thứ 7 9h tối)

nghiên cứu phương án
ưu tiên github educational free

DOD:
đối với môi trường dev: có tên miền riêng.
đối với môi trường main (release): có tên miền riêng.

__________________________________________
nếu là backend: pps-<domain>-service
nếu là frontend pps-<name>-client.
_____
trong repo tạo account pools cho mock account.
```

> [!note] Bổ sung sau họp (người dùng xác nhận 2026-12-09)
> - Bộ branding (1.2) và git flow (1.3): **Luong Chi Bach** phụ trách.
> - Domain: **Tran Dinh Hai** phụ trách.
> - CI/CD và Domain tách thành hai issue mới trong Sprint 3 (S3-17, S3-18).
> - Viết DoD cho CI/CD tính là một task riêng (S3-19), giao Luong Chi Bach.
> - Ngày quy đổi: thứ 7 = 12/12/2026, chủ nhật = 13/12/2026.

## 5. Quyết định

| # | Quyết định | Người đề xuất | Trạng thái | Rationale liên quan |
|---|---|---|---|---|
| 1 | Anh Minh là PIC tích hợp PMS tuần này; chốt design và contract với các squad trước 9h sáng 13/12 để bắt đầu implementation | N/A | Đã chốt | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index\|D18]] |
| 2 | Plan Design Walkthrough của Milestone 1 (PLAN-M1-02, thư mục `sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/`) là source of truth về mặt design: implement hệ thống và mọi task tiếp theo phải lấy walkthrough làm chuẩn; cần đổi design thì cập nhật walkthrough (kèm rationale) trước khi code | N/A | Đã chốt | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index\|PLAN-M1-02]] |
| 3 | Branding xuất `.svg`, gửi cho team CP và các squad khác | N/A | Đã chốt | - |
| 4 | Git flow hai nhánh `develop` và `main`: mọi nhánh merge vào `develop`, rồi từ `develop` lên `main`. Acceptance test, load test, integration test chạy ở `develop`; lên `main` = production, chạy regression test | N/A | Đã chốt | [CẦN ĐIỀN: rationale git flow] |
| 5 | Repo GitHub có rule không cho merge thẳng vào `main` | N/A | Đã chốt | - |
| 6 | Đặt tên repo: backend `pps-<domain>-service`, frontend `pps-<name>-client` | N/A | Đã chốt | - |
| 7 | Trong repo tạo account pool cho mock account | N/A | Đã chốt | - |
| 8 | Domain: nghiên cứu phương án, ưu tiên GitHub Education (miễn phí); môi trường dev và môi trường main (release) mỗi bên có tên miền riêng | N/A | Đã chốt | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index\|PLAN-M2-01]] |
| 9 | Tài khoản cloud: lập group chat dùng tin nhắn tự hủy để anh em gửi thông tin thẻ tín dụng | N/A | Đã chốt | - |

## 6. Action items

| # | Việc cần làm | Người phụ trách | Deadline | Effort | GitHub task |
|---|---|---|---|---|---|
| 1 | Cập nhật toàn bộ design PMS, finalize với các squad, đồng bộ design giữa các squad, chốt contract | Tran Nhat Minh | 2026-12-13, 09:00 | [CẦN ĐIỀN] | [#236](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/236) (S3-09), [#238](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/238) (S3-11) |
| 2 | Gửi lại hình ảnh quy trình tích hợp PMS | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [#236](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/236) (S3-09) |
| 3 | Tạo bộ branding `.svg`, gửi team CP và các squad khác | Luong Chi Bach | 2026-12-10, 13:00 | [CẦN ĐIỀN] | [#228](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/228) (S3-01) |
| 4 | Chốt git flow develop → main, cập nhật tài liệu | Luong Chi Bach | 2026-12-09, 23:30 | [CẦN ĐIỀN] | [#233](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/233) (S3-06) |
| 5 | Khởi tạo codebase và repo GitHub (rule không merge `main`, đặt tên theo quyết định 6, account pool mock) | Luong Chi Bach | 2026-12-12, 21:00 | [CẦN ĐIỀN] | [#229](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/229) (S3-02), [#231](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/231) (S3-04) |
| 6 | Setup tài khoản cloud service, lập group chat tin nhắn tự hủy để gom thẻ tín dụng | Tran Nhat Minh | 2026-12-13 | [CẦN ĐIỀN] | [#234](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/234) (S3-07) |
| 7 | CI/CD GitHub Actions (phụ thuộc codebase và DoD ở action 9) | Tran Dinh Hai | 2026-12-13, 09:00 | [CẦN ĐIỀN] | [#245](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/245) (S3-17) |
| 8 | Domain: nghiên cứu, ưu tiên GitHub Education; dev và main có tên miền riêng | Tran Dinh Hai | 2026-12-12, 21:00 | [CẦN ĐIỀN] | [#246](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/246) (S3-18) |
| 9 | Viết DoD cho CI/CD (task riêng, chặn action 7) | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [#248](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/248) (S3-19) |

## 7. Blockers cần escalate

- Chốt design PMS (action 1) phụ thuộc Squad 10 và Squad 4 phản hồi trước 9h sáng 13/12.
- CI/CD (action 7) phụ thuộc codebase (action 5) và DoD (action 9) xong trước.

## 8. Hậu kiểm

- [x] Upload biên bản lên GitHub Project Board trong vòng 24 giờ (TW-S04), đổi `github-board-uploaded: true` - [#247](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/247) (cột Documentation)
- [x] Tạo/cập nhật GitHub task cho mọi action item (assignee, deadline, effort) - gán người và deadline cho #228, #229, #231, #233, #234, #236, #238; tạo #245 (S3-17), #246 (S3-18), #248 (S3-19); effort còn `[CẦN ĐIỀN]`
- [ ] Ghi rationale vào `design-rationales/` nếu có quyết định kỹ thuật - git flow (quyết định 4)
- [x] Thêm biên bản vào [[pps-provider-portal-master/meeting-minutes/sprint-3-07-12-2026/00-index|Sprint 3 index]] và [[pps-provider-portal-master/meeting-minutes/00-index|Meeting Minutes index]]

## 🔗 Liên kết kiến thức
- [[pps-provider-portal-master/meeting-minutes/sprint-3-07-12-2026/00-index|Sprint 3 - Meeting Minutes]]
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/03-sprint-3-backlog|PLAN-M2-04 Sprint 3 Backlog]]
- [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/01-squad-milestone-plan|PLAN-M2-03 Squad Milestone Plan]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]]
- [[communications-chanel/01-communication-channels|Communication Channels]]
