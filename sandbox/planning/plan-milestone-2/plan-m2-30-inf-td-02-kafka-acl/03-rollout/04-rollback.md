---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# ↩️ INF-TD-02 - Rollback

> [!abstract] TL;DR
> Lỗi quyền thì mở lại broker trước, tìm nguyên nhân sau, vì CP và PMS dùng chung.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/03-verify-on-main|Kiểm trên main]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/05-working-rules|Quy tắc làm code]]

| Tình huống | Làm |
|---|---|
| Một tài khoản thiếu một quyền | Cấp thêm đúng quyền đó. Có hiệu lực ngay, không khởi động lại |
| Sau khi `close`, một tài khoản bị từ chối nhiều chỗ | `open` lại tài khoản đó, có hiệu lực ngay. Khởi động lại service nào đã ngừng đọc |
| Sau nấc 2, CP hoặc PMS mất kết nối | `open` lại tài khoản đó trước, không cần khởi động lại Kafka. Vẫn lỗi thì đặt `KAFKA_ALLOW_UNLISTED=true`, khởi động lại Kafka, báo Lam |
| Sau nấc 1 vẫn lỗi | Trả lại bản sao lưu của `compose.yaml`, `.env` và `kafka/` (không có bộ kiểm quyền), khởi động lại. Quyền đã cấp nằm yên, không có tác dụng |
| Một service không đăng nhập được bằng tài khoản mới | Kiểm mật khẩu trong `ENV_M1`, `ENV_M2` có khớp Máy 4 không. Cần chạy lại ngay thì revert PR phân quyền (PR thứ 8) và deploy lại service. Đã `close pp` thì phải `open pp` trước; đã xóa tài khoản `pp` thì không làm cách này được |
| Service nghiệp vụ lỗi do code mới | Deploy lại tag cũ theo plan của khối nợ đó. Catalogue quay lại trước Booking |

Không xóa volume `kafka-data`: trong đó có tin của cả PP, CP, PMS và các tài khoản.

Rollback từng khối nợ: [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/03-rollback|I03-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/03-rollout/03-rollback|I05-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/03-rollout/03-rollback|I06-TD]].
