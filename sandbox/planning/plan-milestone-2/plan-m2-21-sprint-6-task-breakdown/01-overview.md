---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, overview, pps]
aliases: [PLAN-M2-21 Overview, Sprint 6 Overview]
status: In Progress
created: 2026-12-27
updated: 2026-12-31
---
# 🧭 PLAN-M2-21 Overview - Sprint 6

> [!abstract] TL;DR
> Cuối Sprint 5: I01, I03 → I06 đã lên `main`; **I07 và I02 chưa làm**. Sprint 6 làm nốt, trả hết 28 nợ (05/01) rồi mới test một đợt 06/01 → 07/01.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|🏠 PLAN-M2-21]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/00-index|Screen Domains]]

## 1. Sprint 5 đang ở đâu (27/12)

| Phần | Trạng thái | Còn thiếu |
|---|---|---|
| I01 | ✅ 18/20 task, merge và deploy 25/12 | S5-24 chuyển vào T01; S5-23 xong 31/12 cùng INF-TD-02 |
| I03, I04, I05, I06 | ✅ 26/26 task, 7 PR đã merge, deploy xanh 27/12 | Kiểm trên `main` theo [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains\|hướng dẫn chung I03 → I06]] |
| I07 | ⬜ 0/4, chưa có nhánh hay PR nghiệp vụ trên GitHub (hạn 27/12 12:00) | Cả 4 task |
| I02 | ⬜ 0/2, chưa giao | Cả 2 task |

> [!note] Nguồn trạng thái
> I03 → I06 của Sprint 5 đã merge hết và deploy xanh, kiểm trên GitHub tối 27/12.

## 2. Sprint goal

> [!important] Trả hết nợ 05/01, test xong 07/01, sửa lỗi 08/01
> Bảy domain chạy bằng API thật; search, booking, rating và PMS chạy trọn vòng với CP và Shared PMS; tắt một instance thì hệ thống vẫn chạy; mọi nợ có hạn Sprint 6 đã trả.

## 3. Lịch

Xem [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/08-gantt|Gantt]].

**Luật cắt:** tới hết 02/01 mà còn việc 🔴 (trừ S6-07, S6-08 có hạn 04/01) thì cắt việc 🟡 và 🎁 sang Sprint 7 theo thứ tự S6-04, 06 → S6-10 (phần chuyển tiền), để 06/01 vẫn bắt đầu test. Sau 09/01 chỉ sửa lỗi chặn demo (PLAN-M2-03).

## 4. Rủi ro

| Rủi ro | Cách giảm |
|---|---|
| Shared PMS chưa có nghiệp vụ, `pms-service` mới có khung | Tran Nhat Minh tự xử lý, làm thật hoặc dùng mock, có trước 04/01 (PQ-2101) |
| PayPal kẹt mã SMS (INF-TD-01) | Đã có tài khoản và key từ 28/12, code đã merge. 🟢 INF-TD-01 đóng 29/12; hoàn tiền trên server kiểm ở T05 |
| Bật ACL Kafka làm CP mất kết nối | Đặt principal trước, báo CP, bật authorizer ngoài giờ demo, có cách tắt lại |
| Bách 84.5 h, Minh 48.5 h, có Tết dương lịch | Bách khoảng 8 h mỗi ngày tới 07/01; luật cắt ở mục 3 |
| Test dồn vào 06/01 → 07/01 nên lỗi lộ muộn, chỉ còn 08/01 → 09/01 để sửa | Mỗi khối nợ vẫn phải có test tự động hoặc bằng chứng riêng trước khi merge (DoD N1) |

## 5. Không thuộc Sprint 6

M2-12.1 (đóng GĐ7), M2-14.1 → M2-14.3 (report, contribution, thuyết trình): Sprint 7, theo PLAN-M2-04.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/06-pending-questions/01-open-questions|Câu đang mở]]
