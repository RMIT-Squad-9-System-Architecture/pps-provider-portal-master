---
id: PLAN-M2-48
tags: [moc, planning, milestone-2, sprint-6, search, pps]
aliases: [PLAN-M2-48, S6-04, S6-06]
domain: I03
status: Draft
created: 2026-12-31
updated: 2026-12-31
---

# 🔎 PLAN-M2-48 - S6-04, S6-06 Search: tìm ANY và cache (Mục lục)

> [!abstract] Phạm vi
> S6-04 cho khách tìm phòng bằng một câu tự do 🎁. S6-06 nhớ sẵn kết quả tìm trong Redis để trả lời nhanh hơn. Cả hai chỉ sửa Search.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21]]

**PIC:** Luong Chi Bach · **Hạn trên board:** 04/01 23:59 · **Ước tính trên board:** 8 h (mỗi việc 4 h) · **Reviewer:** Tran Dinh Hai hoặc Tran Nhat Minh · **Issue:** [#317](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/317), user story M2-06.4 [#194](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/194) và M2-06.6 [#196](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/196)

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design\|Design]] | Hai tính năng chạy thế nào, còn thiếu gì, điều kiện xong |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/04-pending-questions/00-index\|Pending Questions (Mục lục)]] | Câu chờ chốt |

Có PR thì thêm `02-pr-review/`, lúc deploy thì thêm `03-rollout/`, theo mẫu PLAN-M2-29.

## 🧭 Design Source

Theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]] §7.3 đến §7.8 (tìm `ANY`) và §8 (cache). Không đổi contract.

## 📊 Trạng thái

⚪ Specs xong 31/12, PQ-4801 đến PQ-4803 đã chốt. Chưa code.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/00-index|HO-M2-48]]: giải thích các quyết định và vì sao chọn các con số
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/00-index|PLAN-M2-13 Properties & Search]]
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/08-technical-debt|Sổ nợ I03]]: TD-I03-07, TD-I03-09
- [[sandbox/planning/plan-milestone-2/plan-m2-24-t03-test-properties/00-index|PLAN-M2-24 T03 Test Properties & Search]]: bước 7 và 8
