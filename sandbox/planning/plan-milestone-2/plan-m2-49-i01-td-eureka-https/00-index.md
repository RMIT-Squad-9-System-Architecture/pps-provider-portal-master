---
id: PLAN-M2-49
tags: [moc, planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
aliases: [PLAN-M2-49, TD-M2-I1-09 Eureka HTTPS]
domain: I01
status: Draft
created: 2027-01-01
updated: 2027-01-02
---
# 🧾 PLAN-M2-49 - TD-M2-I1-09 Eureka dùng HTTPS (Mục lục)

> [!abstract] Phạm vi
> Service và Gateway nói chuyện với Eureka bằng HTTPS thay cho HTTP. Đây là nơi duy nhất giữ chi tiết của nợ TD-M2-I1-09; các note khác chỉ link về đây.

**PIC:** Luong Chi Bach, nhận từ Tran Nhat Minh 31/12 · **Hạn:** 03/01 23:59 · **Reviewer:** Tran Nhat Minh hoặc Tran Dinh Hai · **Issue:** [#311](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/311) (chung với các nợ khác của I01)

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/01-design\|Design]] | Vấn đề, cách chuyển, kết quả đã kiểm, rủi ro |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/00-index\|Rollout]] | 6 bước, cách kiểm và quay lại |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/04-pending-questions/00-index\|Pending Questions]] | PQ-4901, PQ-4902 đã chốt |

## 📊 Trạng thái

⚪ Specs xong 01/01, PQ đã chốt 02/01, chưa làm. Code của Tran Nhat Minh đã có ở [pps-deploy#29](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/29) và [pps-discovery-service#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/6), chưa merge. Chưa đổi gì trên server. Có PR mới thì thêm `02-pr-review/`.

02/01: đã báo Tran Nhat Minh là nợ này chuyển sang Luong Chi Bach và đừng push thêm vào hai PR trên ([comment ở #311](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/311#issuecomment-8287205455)).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/08-technical-debt|Sổ nợ I01]]: TD-M2-I1-09 · [[sandbox/planning/plan-milestone-2/plan-m2-34-inf-td-11-internal-https/00-index|PLAN-M2-34 INF-TD-11]]: làm ngay sau nợ này
