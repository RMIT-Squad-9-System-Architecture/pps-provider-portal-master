---
id: PLAN-M2-33
tags: [moc, planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
aliases: [PLAN-M2-33, INF-TD-05 Gói Datadog]
status: Done
created: 2026-12-27
updated: 2026-12-29
---
# 🧾 PLAN-M2-33 - INF-TD-05 Gói Datadog (Mục lục)

> [!abstract] TL;DR
> Datadog là nơi nhóm xem máy nào sắp hết RAM và đọc log của service. Nợ này lo hai chuyện: Datadog có ngừng nhận dữ liệu giữa chừng không, và log có tăng không kiểm soát không. **29/12 đã kiểm và đặt giới hạn log.** 🟢 Đã đóng 29/12.

**PIC:** Luong Chi Bach · **Hạn:** 29/12 23:59 · **Reviewer:** Tran Dinh Hai hoặc Tran Nhat Minh · **Issue:** [#325](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/325)

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]]

## 📊 Kết quả 29/12

| Câu hỏi | Trả lời |
|---|---|
| Có sắp hết dùng thử không? | Không có bản dùng thử nào đang chạy |
| Đang dùng gói nào? | Gói sinh viên của GitHub Student Pack: 10 máy, miễn phí tối đa 2 năm khi còn là sinh viên (Luong Chi Bach xác nhận 29/12) |
| 6 máy của mình có đủ chỗ không? | Đủ, nhưng đã dùng hết 10 trên 10 máy vì CP gửi chung 4 máy |
| Log có bị giới hạn chưa? | Có: 1 triệu dòng một ngày, cảnh báo ở 80% |
| Xem được log của service chưa? | Được: đã thấy log Booking của Máy 1 và Máy 2 |

## ✅ Việc cần làm

- [x] Luong Chi Bach xác nhận đã đăng ký Datadog qua GitHub Student Pack
- [ ] Báo CP: hai nhóm dùng chung giới hạn log, và `cp-discovery-server` đang ghi lỗi liên tục

Ô báo CP không chặn việc đóng nợ. INF-TD-04 không còn phải chờ nợ này.

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-33-inf-td-05-datadog-plan/01-design\|Design]] | Vì sao có nợ này, chọn cách nào, rủi ro |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-33-inf-td-05-datadog-plan/03-rollout/00-index\|Rollout]] | Đã bấm gì trên Datadog, kiểm thế nào, cách quay lại |

Không có `02-pr-review` vì việc này không sửa code.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/09-guide-s7-datadog|Guide S7 Datadog]]
