---
tags: [moc, planning, milestone-2, pps]
aliases: [Milestone 2 Planning]
---
# Milestone 2 Planning - Mục lục

> [!abstract] Phạm vi
> Kế hoạch thực hiện Milestone 2 theo yêu cầu assessment chính thức.

**Điều hướng:** ⬆ [[sandbox/planning/00-index|Planning]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| ID | Folder plan | Nội dung |
|---|---|---|
| PLAN-M2-01 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index\|Deployment Research]] | Nghiên cứu deploy cấp Ultimo: **phương án A (GCP, 10 VM) chốt 2026-11-25**, phân bổ service, mạng, Kubernetes, lộ trình tuyến tính GĐ0 → GĐ7, sổ câu hỏi PQ-101 trở đi |
| PLAN-M2-02 | [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/00-index\|Epic & User Story Breakdown]] | 14 Epic (10 theo service owner chốt 2026-12-03 + 4 chung) và 67 User Story có requirement ID, wave, acceptance criteria; đã log lên board (#145 → #225) |
| PLAN-M2-03 | [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/00-index\|Squad Milestone Planning]] | Kế hoạch high level 5 tuần (09/12 → 13/01, tuần cuối dự phòng và ôn thi), điều phối 3 squad đi so le, đồng bộ contract PMS theo contract-first, sổ câu hỏi PQ-301 trở đi |
| PLAN-M2-04 | [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/00-index\|Sprint Task Breakdown]] | Tuần T1 → T5 của PLAN-M2-03 thành Sprint 3 → 7; 14 Epic và 67 US gán sprint; Sprint 3 tách 16 task (#228 → #243, chưa giao người). **Đi theo PLAN-M2-03: đổi lịch thì đổi cùng đợt (AGENTS §3j)**; sổ câu hỏi PQ-401 trở đi |
| PLAN-M2-05 | [[sandbox/planning/plan-milestone-2/plan-m2-05-squad-meeting-slides/00-index\|Squad Meeting Slides 2026-12-09]] | Hai bộ slide HTML cho squad meeting 09/12: onboarding agentic workflow cho Squad 4 và squad planning M2 (theo PLAN-M2-03); visual theo PLAN-M1-03; sổ câu hỏi PQ-601 trở đi |
| PLAN-M2-06 | [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/00-index\|Git Flow Research]] | Git flow `develop` → `main`, nhánh ↔ môi trường `dev`/`prod`; output ở `technical-documents/git-flow/`; sổ câu hỏi PQ-701 trở đi |
| PLAN-M2-07 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/00-index\|Repo và Infra Rollout]] | Phần 1 (gần xong): 11 repo `pps-*`, scaffold, CI, Compose local. Phần 2 (từ 2026-12-15): đẩy infra và CI/CD lên VM Oracle, guide từng bước S0 → S6, một môi trường từ `main` |
| PLAN-M2-08 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index\|Sprint 5 Task Breakdown]] | Sprint 5 (21/12 → 29/12) chia theo **7 domain màn** (màn, backend ẩn, bảo mật, việc phục vụ CP): 57 task, 160.5 h (🔴 134 h, 🟡 26.5 h), PIC giao ở Sprint 5 Planning 2026-12-21, 50 issue #253 → #302 trên board; 🟡 In Progress |
| PLAN-M2-09 | [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/00-index\|Web app shell (khung app)]] | Khung `pps-provider-client`: shell, routing, API client, i18n, `/privacy` (Epic M2-11, xong Sprint 5); đổi số từ PLAN-M2-19 ngày 2026-12-20, mã PQ-1901 → PQ-1907 giữ nguyên |
| PLAN-M2-10 | [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/00-index\|UI Mock Screen Acceptance]] | Mock toàn bộ UI 9 màn, nghiệm thu theo màn, map màn ↔ SRS ↔ domain; đổi số từ PLAN-M2-20 ngày 2026-12-20 |
| PLAN-M2-11 | [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/00-index\|Domain I01 Auth & Profile]] | Plan của domain màn, để trống cho người làm domain tự thêm note sau khi đọc PLAN-M2-08 |
| PLAN-M2-12 | [[sandbox/planning/plan-milestone-2/plan-m2-12-i02-dashboard-notifications/00-index\|Domain I02 Tổng quan & thông báo]] | Plan của domain màn, để trống cho người làm domain tự thêm note sau khi đọc PLAN-M2-08 |
| PLAN-M2-13 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/00-index\|Domain I03 Properties & Search]] | Plan của domain màn, để trống cho người làm domain tự thêm note sau khi đọc PLAN-M2-08 |
| PLAN-M2-14 | [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/00-index\|Domain I04 Discounts]] | Plan của domain màn, để trống cho người làm domain tự thêm note sau khi đọc PLAN-M2-08 |
| PLAN-M2-15 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/00-index\|Domain I05 Bookings]] | Plan của domain màn, để trống cho người làm domain tự thêm note sau khi đọc PLAN-M2-08 |
| PLAN-M2-16 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index\|Domain I06 Ratings & Event]] | Plan của domain màn, để trống cho người làm domain tự thêm note sau khi đọc PLAN-M2-08 |
| PLAN-M2-17 | [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/00-index\|Domain I07 PMS]] | Plan của domain màn, để trống cho người làm domain tự thêm note sau khi đọc PLAN-M2-08 |
| PLAN-M2-18 | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/00-index\|CI/CD Pipeline Fallback]] | Hết phút GitHub Actions (2026-12-23): self-hosted runner trên Máy 3 cho 13 repo PP, biến `PP_RUNNER` để đổi runner, guide R0 → R7 và runbook. ✅ Xong 2026-12-24, handoff HO-M2-18 |
| PLAN-M2-21 | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index\|Sprint 6 Task Breakdown]] | Sprint 6 (28/12 → 02/01, PMS tới 07/01) theo 7 domain màn: 18 task, 7 testing task, 6 khối nợ kỹ thuật và 5 nợ PayPal TD-29NN, 134 h; 🟡 In Progress, đã lên board #309 → #333. Số 19, 20 đã dùng nên không cấp lại |
| PLAN-M2-22 | [[sandbox/planning/plan-milestone-2/plan-m2-22-t01-test-auth-profile/00-index\|T01 Test Auth & Profile]] | Setup, kết quả, lỗi của testing task T01, hạn 06/01; ⚪ mới tạo khung |
| PLAN-M2-23 | [[sandbox/planning/plan-milestone-2/plan-m2-23-t02-test-dashboard-notifications/00-index\|T02 Test Tổng quan & chuông]] | Setup, kết quả, lỗi của testing task T02, hạn 06/01; ⚪ mới tạo khung |
| PLAN-M2-24 | [[sandbox/planning/plan-milestone-2/plan-m2-24-t03-test-properties/00-index\|T03 Test Properties & Search]] | Setup, kết quả, lỗi của testing task T03, hạn 06/01; ⚪ mới tạo khung |
| PLAN-M2-25 | [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/00-index\|T04 Test Discounts]] | Setup, kết quả, lỗi của testing task T04, hạn 06/01; ⚪ mới tạo khung |
| PLAN-M2-26 | [[sandbox/planning/plan-milestone-2/plan-m2-26-t05-test-bookings/00-index\|T05 Test Bookings]] | Setup, kết quả, lỗi của testing task T05, hạn 07/01; ⚪ mới tạo khung |
| PLAN-M2-27 | [[sandbox/planning/plan-milestone-2/plan-m2-27-t06-test-ratings/00-index\|T06 Test Ratings & Event]] | Setup, kết quả, lỗi của testing task T06, hạn 07/01; ⚪ mới tạo khung |
| PLAN-M2-28 | [[sandbox/planning/plan-milestone-2/plan-m2-28-t07-test-pms/00-index\|T07 Test PMS]] | Setup, kết quả, lỗi của testing task T07, hạn 07/01; ⚪ mới tạo khung |
| PLAN-M2-29 | [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/00-index\|INF-TD-01 PayPal Sandbox]] | Luong Chi Bach làm; 🟢 đóng 29/12, nợ còn lại tách sang PLAN-M2-37 → 41 |
| PLAN-M2-30 | [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/00-index\|INF-TD-02 Quyền Kafka]] | Luong Chi Bach làm; 🟢 đóng 31/12, quyền đã khóa trên Kafka chung; giữ thứ tự rollout chung của I03-TD đến I06-TD |
| PLAN-M2-31 | [[sandbox/planning/plan-milestone-2/plan-m2-31-inf-td-03-laptop-setup/00-index\|INF-TD-03 Hải setup laptop]] | Tran Dinh Hai làm, hạn 28/12; ⚪ mới tạo khung |
| PLAN-M2-32 | [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/00-index\|INF-TD-04 Số đo lên Datadog]] | 🟢 Xong 02/01, #324 đã đóng; ba số đo đã lên dashboard |
| PLAN-M2-33 | [[sandbox/planning/plan-milestone-2/plan-m2-33-inf-td-05-datadog-plan/00-index\|INF-TD-05 Gói Datadog]] | Luong Chi Bach làm, hạn 29/12; 🟢 xong 29/12: gói sinh viên 10 máy, log tối đa 1 triệu dòng một ngày |
| PLAN-M2-34 | [[sandbox/planning/plan-milestone-2/plan-m2-34-inf-td-11-internal-https/00-index\|INF-TD-11 HTTPS từ Gateway tới service]] | Luong Chi Bach làm, hạn 05/01; ⚪ mới tạo khung |
| PLAN-M2-36 | [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/00-index\|S6-17 Dọn code]] | Luong Chi Bach làm; 🟢 đã merge và deploy 29/12. Số 35 đã dùng cho plan PMS (chuyển sang `pms-master`) |
| PLAN-M2-37 | [[sandbox/planning/plan-milestone-2/plan-m2-37-td-2901-paypal-timeout-test/00-index\|TD-2901 Test PayPal trả lời quá 5 giây]] | ⚪ Chưa làm. Tran Nhat Minh, nhận từ Luong Chi Bach 29/12; issue #339, hạn 05/01, 1 h |
| PLAN-M2-38 | [[sandbox/planning/plan-milestone-2/plan-m2-38-td-2903-manual-refund/00-index\|TD-2903 Ghi nhận trả tay cho khách squad khác]] | ⚪ Chưa làm. Tran Nhat Minh, nhận từ Luong Chi Bach 29/12; issue #340, hạn 05/01, 3 h |
| PLAN-M2-39 | [[sandbox/planning/plan-milestone-2/plan-m2-39-td-2904-paypal-webhook/00-index\|TD-2904 Nhận webhook PayPal]] | ⚪ Chưa làm. Tran Nhat Minh, nhận từ Luong Chi Bach 29/12; issue #341, không xếp lịch, chỉ làm khi cần nhanh hơn |
| PLAN-M2-40 | [[sandbox/planning/plan-milestone-2/plan-m2-40-td-2905-owner-collected-drawings/00-index\|TD-2905 Sửa hình còn tên PARTNER_COLLECTED]] | ⚪ Chưa làm. Tran Nhat Minh, nhận từ Luong Chi Bach 29/12; issue #342, hạn 05/01, 2 h |
| PLAN-M2-41 | [[sandbox/planning/plan-milestone-2/plan-m2-41-td-2906-second-review/00-index\|TD-2906 Người thứ hai đọc code thu tiền]] | ⚪ Chưa làm. Tran Nhat Minh, nhận từ Luong Chi Bach 29/12; issue #343, hạn 03/01, 2 h |
| PLAN-M2-42 | [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/00-index\|I03-TD Nợ của Properties & Search]] | 🟢 Xong 02/01, đóng issue #312. Kiểm trên `main` đạt 8 trên 9 điểm; điểm 4 (lưu trữ phòng có booking chờ duyệt) chỉ có test trong CI, chưa thử trên web. |
| PLAN-M2-43 | [[sandbox/planning/plan-milestone-2/plan-m2-43-i04-td-discounts-debt/00-index\|I04-TD Nợ của Discounts]] | 🟢 Xong 31/12: thử trên web thật đạt cả 4 điểm, đóng issue #313. |
| PLAN-M2-44 | [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/00-index\|I05-TD Nợ của Bookings]] | 🟢 Xong 31/12: Booking#14 đã merge, deploy và kiểm, đóng issue #314. Bước hủy booking chưa thử được vì web CP chưa mở nút hủy. |
| PLAN-M2-45 | [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/00-index\|I06-TD Nợ của Ratings & Event]] | 🟢 Xong 31/12: Event#10, Rating#10, deploy#33 đã merge, deploy và kiểm đạt cả 3 điểm, đóng issue #315. |
| PLAN-M2-46 | [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/00-index\|S6-11 Bật gợi ý sự kiện cho CP]] | ⚪ Đã có design và rollout, chưa làm. Luong Chi Bach làm, hạn 02/01, issue #319; chờ script của PLAN-M2-45 và PQ-4601 |
| PLAN-M2-47 | [[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/00-index\|S6-10 PayPal: chuyển tiền cho provider]] | ⚪ Specs xong, PQ đã chốt 02/01, chưa code. Luong Chi Bach làm, hạn 05/01, issue #318; hoàn tiền đã chạy, chuyển tiền chưa làm |
| PLAN-M2-48 | [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/00-index\|S6-04, S6-06 Search: tìm ANY và cache]] | ⚪ Specs xong 31/12, chưa code. Luong Chi Bach làm, hạn 04/01, issue #317; làm đủ cache và `ANY`, đủ ba mức dự phòng |
| PLAN-M2-49 | [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/00-index\|TD-M2-I1-09 Eureka dùng HTTPS]] | ⚪ Specs xong, PQ đã chốt 02/01, chưa làm. Luong Chi Bach làm, hạn 03/01, trước INF-TD-11 |
| PLAN-M2-50 | [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/00-index\|S6-07 Trừ giảm giá Premium]] | ⚪ Specs xong 02/01, chưa code. Luong Chi Bach làm, hạn 04/01, issue #318; PQ-5001, PQ-5002 đã chốt 02/01: màn Discounts chỉ nhận số nguyên 1 đến 99 |
| PLAN-M2-51 | [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/00-index\|S6-08 API trạng thái booking cho CP]] | ⚪ Specs xong 02/01, chưa code. Luong Chi Bach làm, hạn 04/01, issue #318 |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/milestone-2/01-milestone-2-overview|Milestone 2 Overview]]
