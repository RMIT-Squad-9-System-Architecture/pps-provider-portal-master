---
id: PLAN-M2-30
tags: [summary, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 📋 INF-TD-02 - Tóm tắt review

> [!abstract] TL;DR
> Hai agent kiểm ba vòng: một agent xem code, một agent so với spec. Tìm ra 8 lỗi 🔴 và 3 lỗi 🟡, đều đã sửa trước khi push. Vòng cuối không còn lỗi trong code. **Chưa có người duyệt.**

> [!warning] Ai viết ở folder này
> Theo AGENTS §3m chỉ reviewer được viết ở đây. Bản nháp này do Claude ghi ngày 30/12 theo yêu cầu của Luong Chi Bach. Luong Chi Bach là PIC nên không tự approve được. PR này cần **hai** người duyệt trên GitHub: Lam Dao Duc cho phần CP, và Tran Dinh Hai hoặc Tran Nhat Minh cho phần PP. Chưa comment nào được đăng lên GitHub.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/02-pr-review/00-index|PR Review]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/00-index|Rollout]]

## 1. Trạng thái

| PR | Trọng tâm | Người duyệt | Trạng thái |
|---|---|---|---|
| [pps-deploy#35](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/35) | Danh sách quyền, thứ tự bật không làm ai bị từ chối, mật khẩu riêng từng service | Lam Dao Duc; Tran Dinh Hai hoặc Tran Nhat Minh | ⚪ Chưa review |

## 2. Lỗi đã tìm và đã sửa

| Mã | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| INF02-RC-01 | 🔴 | Khi không còn tài khoản nào mở, script báo OK dù quyền bị thiếu hoặc thừa | Sửa cách đọc danh sách; test thử cả hai trường hợp |
| INF02-RC-02 | 🔴 | Cấp quyền trước khi mở cho tài khoản cũ thì cả 8 tài khoản cũ bị từ chối | `grant` dừng và nói phải chạy `open` trước |
| INF02-RC-03 | 🔴 | Tạo tài khoản trước khi khởi động lại Kafka thì không chạy được; chép file mới đè lên thì container cũ không khởi động lại được | Đổi thứ tự trong plan: để file ở thư mục tạm, tráo ngay trước khi khởi động lại |
| INF02-RC-04 | 🔴 | `audit` không xem địa chỉ, nên có thể cho đóng `pms` khi địa chỉ khai sai | `audit` so địa chỉ và nêu rõ |
| INF02-RC-05 | 🔴 | Đóng `pp` khi còn service dùng, hoặc gõ sai tên tài khoản, script vẫn báo OK | Script kiểm tên tài khoản. `close pp` cần log đủ 15 phút và không có `pp` |
| INF02-RC-06 | 🔴 | Script kiểm từ xa có thể ghi tin thử vào topic nghiệp vụ | Chỉ ghi vào `pp.healthcheck` |
| INF02-RC-07 | 🔴 | Mở lần đầu mà quên một tài khoản CP thì tài khoản đó bị từ chối ngay | `open` nêu tên tài khoản bị quên và không đổi gì |
| INF02-RC-08 | 🔴 | Plan đóng `pp` rồi mới chờ Lam 30 phút, để hở quyền tạo topic trong lúc chờ | Báo Lam trước, rồi đóng `pp` và khóa hẳn liền nhau |
| INF02-RC-09 | 🟡 | `audit` báo nhầm các việc hợp lệ | Chấp nhận quyền tạo và ghi khi tài khoản có quyền trên topic; test bắt buộc `audit` sạch |
| INF02-RC-10 | 🟡 | Test chạy ở mọi PR làm nghẽn máy CI | Tách workflow riêng, chỉ chạy khi đổi file Kafka |
| INF02-RC-11 | 🟡 | Chưa thử đường quay lại | Test thêm bước mở lại, rồi về cấu hình hôm nay |

## 3. Đã kiểm thế nào

- **Test trên Kafka tạm ở laptop** (`tests/kafka-access-test.sh`, 15 phút): chạy hết các bước ở [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design|Design]] §4 rồi quay lại cấu hình hôm nay. Máy khách giả của PP, CP, PMS đọc ghi liên tục cho tới khi đóng xong CP và `pms`: không bị từ chối lần nào. Hỏi 16 tài khoản 2880 câu "có được làm việc này không": không câu nào sai.
- **So danh sách:** 226 quyền và 14 giới hạn ghi khớp với code PP trên `main`, code CP `20bb556` và PR 74, 108, code Shared PMS, Kafka catalog và contract.
- **Kafka thật ở Máy 4, chỉ xem:** mọi group đang có đều nằm trong danh sách. Topic cũng vậy, trừ `pp.healthcheck` và hai topic nội bộ của Kafka.

> [!warning] Test này không chứng minh được gì?
> - Test so Kafka với chính `access.txt`. Nếu `access.txt` quên một dòng thì test vẫn xanh. Chỗ này dựa vào việc so với code và bước `audit` trên Kafka thật.
> - Mật khẩu thật có khớp giữa các máy không, và service thật của CP, PMS có chạy không: kiểm ở S6.

## 4. Bước tiếp theo

1. Lam Dao Duc xem sáu khối `cp-*`; một reviewer của PP xem phần còn lại.
2. Làm S6 trước, rồi mới merge. Điều kiện merge ở [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Rollout]] §4.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/02-permission-list/01-permission-list|Danh sách quyền Kafka và giải thích]]
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
