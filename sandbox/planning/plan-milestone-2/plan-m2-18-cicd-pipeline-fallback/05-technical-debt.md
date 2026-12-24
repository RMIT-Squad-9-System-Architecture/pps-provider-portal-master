---
id: PLAN-M2-18-05
tags: [planning, milestone-2, technical-debt, cicd, pps]
aliases: [Technical Debt PLAN-M2-18, Nợ kỹ thuật runner]
created: 2026-12-23
updated: 2026-12-23
---
# 🧾 Technical Debt - PLAN-M2-18

> [!abstract] TL;DR
> Những việc **cố ý hoãn** để có CI chạy lại sớm, kèm lý do, rủi ro nếu để lâu và lúc phải trả. Mã **TD-1801** trở đi. Trả xong thì đổi trạng thái ở đây và ở [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/04-plan-status-tracking|Plan Status Tracking]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/00-index|PLAN-M2-18]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/04-plan-status-tracking|04 Plan Status Tracking]]

## 1. Danh sách

| ID | Nợ | Vì sao hoãn | Rủi ro nếu để lâu | Trả khi | Ai | Trạng thái |
|---|---|---|---|---|---|---|
| TD-1801 | Chỉ một runner: job 13 repo xếp hàng; Máy 3 hỏng là mất CI (khi hết quota). Runner thứ hai trên Máy 5 (`shared-m5-pms`, còn 4 GB RAM) | Máy 5 dùng chung với team khác, cần hỏi trước; một runner đủ để CI chạy lại ngay | Gần hạn nộp nhiều PR cùng lúc thì chờ lâu; Máy 3 hỏng trong lúc hết quota thì không merge được | Nếu R6 đo một vòng PR → deploy quá 30 phút, hoặc trước tuần cuối của M2 | Luong Chi Bach | ⏸ |
| TD-1802 | Runner ARM64 của GitHub đang ở dạng *public preview* | Không có lựa chọn ARM64 khác; runner chạy ổn trên Oracle Linux 9 | Bản cập nhật tự động có thể đổi hành vi hoặc làm service không chạy (xem Runbook §2) | Xem lại khi GitHub đưa ARM64 lên bản chính thức, hoặc khi gặp lỗi sau cập nhật | Luong Chi Bach | ⏸ |
| TD-1803 | User `ghrunner` ở nhóm `docker`, tương đương root trên Máy 3; job có secret deploy | Testcontainers và build image cần Docker; chạy Docker rootless trên Máy 3 tốn công cấu hình | Ai sửa được workflow của repo PP thì điều khiển được Máy 3 | Nếu có thành viên ngoài team PP được quyền ghi repo PP; hoặc trước khi đổi repo PP sang public (khi đó phải gỡ runner) | Luong Chi Bach | ⏸ |
| TD-1804 | Không có branch protection (gói Free): merge vẫn bấm được khi CI đỏ hoặc không chạy | Gói Team không xin được (PLAN-M2-07 P1-07) | Code chưa test vào `main` và được deploy | Giữ quy ước "CI xanh mới merge"; trả nếu org lên gói Team | Cả team | ⏸ |

Trạng thái: ⏸ Hoãn · 🟡 Đang trả · ✅ Đã trả · ⚫ Bỏ (ghi lý do).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/01-problem-and-design#5. Rủi ro và cách giảm|Rủi ro và cách giảm]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt|Technical Debt PLAN-M2-07]]
