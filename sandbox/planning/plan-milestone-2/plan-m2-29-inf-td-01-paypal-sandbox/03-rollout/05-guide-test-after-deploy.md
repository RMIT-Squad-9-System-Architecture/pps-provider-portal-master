---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-28
updated: 2026-12-29
---
# PLAN-M2-29 - INF-TD-01 - Guide test PayPal sau khi deploy

> [!abstract] TL;DR
> Đặt một phòng trên Customer Portal (CP), trả bằng **tiền giả** của PayPal Sandbox, hủy đơn ở Provider Portal (PP), rồi mở PayPal xem tiền đã quay về chưa. Mất khoảng 15 phút, **không tốn tiền thật**.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/03-verify-on-main|Kiểm trên main]]

Bắt đầu được từ lúc Booking#7 đã deploy xong. Làm lại một lần sau khi deploy Booking#10.

## 1. Chuẩn bị

| Cần có | Lấy ở đâu |
|---|---|
| Tài khoản khách giả (**Personal**): email, mật khẩu | `developer.paypal.com` → Testing Tools → Sandbox Accounts |
| Tài khoản nhận tiền giả (**Business**) gắn với app `pp-escrow` | Cùng chỗ trên |
| Tài khoản provider trên PP, là chủ của phòng sẽ đặt | Phòng của ai thì chỉ người đó thấy đơn |
| CP xác nhận: đang dùng PayPal **Sandbox**, cùng app `pp-escrow` | Hỏi nhóm CP. Khác tài khoản thì PayPal sẽ từ chối hoàn tiền |

> [!warning] Chỉ dùng tiền giả
> Trước khi bấm trả tiền, thanh địa chỉ phải có `sandbox.paypal.com`. Nếu là `www.paypal.com` thì dừng lại. Không đăng nhập PayPal thật, không nhập thẻ thật.

## 2. Kiểm server đã nhận key

Actions của `pps-deploy` phải xanh. Sau đó chạy trong Git Bash:

```bash
for m in m1 m2; do echo "== $m"; ssh $m 'docker logs $(docker ps -qf name=booking) 2>&1 | grep -iE "paypal|refunds"'; done
```

| Thấy ở cả hai máy | Làm gì |
|---|---|
| `Refunds go to https://api-m.sandbox.paypal.com` | Có key, làm tiếp mục 3 |
| `PAYPAL_CLIENT_ID or PAYPAL_CLIENT_SECRET is not set` | Dừng. Làm lại [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/01-config-and-secrets\|Cấu hình và secret]] rồi deploy lại Booking |

Dòng đầu chỉ cho biết **có** key. Key đúng hay sai thì mục 3 mới biết.

## 3. Đặt phòng, hủy, xem tiền về

| # | Ở đâu | Làm | Phải thấy |
|---|---|---|---|
| 1 | CP | Đặt một phòng, trả bằng tài khoản **Personal**. Ghi lại số tiền | CP báo đã trả tiền |
| 2 | PP, `https://app-pp.roomscanner.me`, màn **Bookings** | Mở đơn vừa đặt ở danh sách **Chờ duyệt** | Trạng thái tiền: **Đang giữ trong ký quỹ** |
| 3 | PP | Bấm **Từ chối**, ghi lý do, bấm **Hủy đặt phòng** | Đơn chuyển sang **Đã hủy**, trạng thái tiền: **Đang hoàn tiền** |
| 4 | PP | Chờ khoảng 10 giây. Chưa đổi thì đóng rồi mở lại đơn, vì màn hình chỉ tự cập nhật trong 10 giây đầu | **Đã hoàn tiền cho khách** |
| 5 | `www.sandbox.paypal.com`, tài khoản **Business** | Mở danh sách giao dịch | Một giao dịch hoàn **đúng số tiền** ở bước 1 |
| 6 | CP | Mở lại đơn | CP cho khách biết đã hoàn tiền |

**Bước 5 là bước quyết định**, vì đó là PayPal xác nhận chứ không phải PP tự nói.

Đừng thử bằng booking mẫu: PayPal không có giao dịch của chúng.

## 4. Nếu không ra như trên

Chạy lại lệnh ở mục 2 để đọc log.

| Thấy | Nguyên nhân | Làm gì |
|---|---|---|
| Bước 2 không có đơn | Đăng nhập nhầm provider, hoặc tin của CP chưa tới | Kiểm chủ phòng, rồi hỏi CP đã nhận câu trả lời nào |
| Kẹt **Đang hoàn tiền**, log `PayPal rejects the keys` | Key sai | Sửa key, deploy lại. Khoản đó tự được gửi tiếp |
| Kẹt **Đang hoàn tiền**, log `No result of PayPal for ...` | PayPal chưa cho kết quả | Chờ, Booking tự hỏi lại khoảng mỗi phút |
| Kẹt **Đang hoàn tiền**, log `Circuit breaker paypal: ...` | PayPal lỗi nhiều lần, đang tạm ngừng gọi | Chờ rồi xem lại |
| **Hoàn tiền thất bại** kèm lý do | PayPal từ chối, hay gặp khi CP thu bằng tài khoản khác | Đọc lý do, hỏi CP về app, sửa xong bấm **Gửi lại hoàn tiền** |

Booking không chạy được sau khi deploy: làm theo [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/04-rollback|Rollback]].

## 5. Chưa test được trên server

| Luồng | Đang chờ |
|---|---|
| Khách của squad khác trả tiền qua link của PP | S6-16, S6-14 gọi tới code mới, và đặt `PP_PMS_RETURN_ORIGINS_SQUAD_10` trên server |
| Provider trả phí PMS 200 USD một năm | S5-54 gọi tới code mới |

Với PMS Integration hiện chỉ kiểm được là đã nhận key. Phải thấy `Payments go to https://api-m.sandbox.paypal.com`:

```bash
ssh m2 'docker logs $(docker ps -qf name=pms-integration) 2>&1 | grep -iE "paypal|payments"'
```

## 6. Ghi kết quả

Điền sau khi test. Đủ bước 1 tới 5 đạt thì có bằng chứng để đóng INF-TD-01. Không chụp key hay mật khẩu vào ảnh.

| Lần | Ngày | Người test | Mã booking | Số tiền | Mã giao dịch hoàn ở PayPal | Kết quả |
|---|---|---|---|---|---|---|
| Sau Booking#7 | | | | | | ⬜ |
| Sau Booking#10 | | | | | | ⬜ |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/02-deploy|Deploy]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-11-refund-flow-for-readers|QA-11 Lần theo code hoàn tiền]]
