---
id: PLAN-M2-33
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
aliases: [INF-TD-05 Design]
status: Done
created: 2026-12-27
updated: 2026-12-29
---
# 📐 PLAN-M2-33 - Design

> [!abstract] TL;DR
> Giữ nguyên gói và 6 agent, không trả tiền. Chỉ thêm giới hạn 1 triệu dòng log một ngày.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-33-inf-td-05-datadog-plan/00-index|PLAN-M2-33]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-33-inf-td-05-datadog-plan/03-rollout/00-index|Rollout]]

## 1. Vì sao có nợ này

Mỗi máy chạy một chương trình nhỏ gọi là agent. Agent gửi số đo của máy và log của service lên Datadog. Lúc cài ngày 17/12, nhóm lo hai chuyện:

1. **Mất số đo.** Nhóm tưởng đang dùng thử. Hết dùng thử thì về gói Free chỉ cho 5 máy, trong khi mình có 6, nên sẽ có máy ngừng gửi.
2. **Log tăng quá nhiều.** Một service lỗi có thể ghi hàng triệu dòng, mà lúc đó chưa đặt giới hạn nào.

## 2. Thấy gì trên Datadog

**Gói.** Không còn bản dùng thử. Đây là [gói sinh viên](https://studentpack.datadoghq.com/), Luong Chi Bach đăng ký qua GitHub Student Pack. Gói này miễn phí tối đa 2 năm khi còn là sinh viên, cho mỗi tháng 10 máy, 50 container, 500 GB log.

**Máy.** Có 10 máy đang gửi:

| Nhóm | Máy | Số lượng |
|---|---|---|
| PP và máy chung | `pp-m1-services`, `pp-m2-services`, `pp-m3-frontend`, `shared-m4-gateway`, `shared-m5-pms`, `pp-m6-db` | 6 |
| CP | `cp-m2-services`, `cp-db`, `cp-bach`, `sad-instance` | 4 |

**Log.** Từ 21/12 mỗi ngày có khoảng 310.000 tới 430.000 dòng. Riêng ngày 28/12 có 383.070 dòng:

| Service | Số dòng | Tỉ lệ |
|---|---|---|
| `cp-discovery-server` | 218.680 | 57% |
| `kafka-native` | 37.720 | 10% |
| `pps-discovery-service` | 35.600 | 9% |
| `nginx` | 35.200 | 9% |
| Còn lại | 55.870 | 15% |

`cp-discovery-server` ghi nhiều vì báo lỗi `401` liên tục.

## 3. Quyết định

| Chọn | Vì sao |
|---|---|
| Giữ đủ 6 agent, không nâng gói, không nhập thẻ | Vẫn nằm trong mức 10 máy |
| Tối đa 1 triệu dòng log một ngày | Hơn gấp đôi ngày nhiều nhất, nên không cắt log bình thường; chỉ chặn khi có service ghi quá mức |
| Cảnh báo ở 80%, tức 800.000 dòng | Biết trước khi chạm giới hạn |
| Giữ log 15 ngày, không rút ngắn như guide cũ | Đợt test và sửa lỗi 06/01 → 08/01 cần xem lại log |

## 4. Rủi ro

| Nếu | Thì | Làm gì |
|---|---|---|
| Log chạm 1 triệu dòng trong ngày | Log mới của cả PP và CP không tìm được trên Datadog tới 21:00. Service vẫn chạy bình thường | Xem log trên máy: `ssh m1 docker logs -f pps-m1-booking-1` |
| Có người cài agent lên máy thứ 11 | Vượt mức gói sinh viên, Datadog có thể liên hệ | Không cài thêm máy; cần thì gỡ một máy khác trước |
| Luong Chi Bach không còn là sinh viên, hoặc hết 2 năm | Datadog có thể ngừng gói miễn phí | Xem lại gói trước lúc đó |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-33-inf-td-05-datadog-plan/00-index|PLAN-M2-33]]
