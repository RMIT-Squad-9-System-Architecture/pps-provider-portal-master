---
id: PLAN-M2-07-04-16
tags: [planning, milestone-2, deployment, backup, r2, datadog, demo, guide, pps]
aliases: [Guide S13 backup trước demo, Rollout S13, Backup Demo M2]
created: 2026-12-19
updated: 2026-12-19
---
# 🛟 Guide S13 - Backup an toàn và việc trước demo (D15 V1)

> [!abstract] TL;DR
> Backup database Máy 6 lên R2 đã chạy hằng ngày từ S2 (`pp-db-backups`, giữ 14 ngày bằng `rclone sync`). S13 bịt 3 chỗ hở để backup thật sự cứu được dữ liệu:
> - **bucket lock** để key backup bị lộ cũng không xóa được bản sao;
> - **cảnh báo** khi bản backup mới nhất quá 26 giờ;
> - **snapshot đĩa Máy 6** trước ngày demo.
>
> Cộng một việc giấy tờ: ghi sai khác giữa D15 và thực tế.

> [!warning] ⚫ Bỏ khỏi rollout (người dùng, 2026-12-19)
> 15 database trên Máy 6 chưa có dòng dữ liệu nào, chưa có gì để bảo vệ. Job backup hằng đêm lên R2 vẫn chạy. Mở lại guide này khi chuẩn bị dữ liệu demo.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/15-guide-s12-external-services|15 Guide S12]]

## 📍 Tiến độ (cập nhật 2026-12-19)

| Bước | Việc | Ai | Trạng thái |
|---|---|---|---|
| 1 | Bucket lock trên `pp-db-backups` | Luong Chi Bach (Cloudflare), Claude kiểm | ⚫ |
| 2 | Monitor Datadog backup quá 26 giờ | Claude, Luong Chi Bach | ⚫ |
| 3 | Snapshot đĩa Máy 6 trước demo | Chủ tài khoản Oracle của Máy 6 | ⚫ |
| 4 | Ghi sai khác D15 với thực tế | Claude | ⚫ |

Trạng thái chính thức: [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking|Plan Status Tracking]] (S13-1 → S13-4).

## 1. Backup đang chạy thế nào

```mermaid
flowchart LR
    PG["15 PostgreSQL<br/>Máy 6"] -->|"pg_dump hằng ngày"| L["Đĩa Máy 6<br/>giữ 14 ngày"]
    L -->|"rclone sync<br/>key chỉ bucket backup"| R2["R2 pp-db-backups"]
    R2 -.->|"S13-1 lock"| K["Không xóa được<br/>trong hạn khóa"]
    L -.->|"S13-2 log"| DD["Datadog monitor<br/>quá 26 giờ"]
    style R2 fill:#1F618D,stroke:#154360,color:#ffffff
```

`rclone sync` xóa trên R2 bản nào đã bị xóa ở Máy 6 (cũ hơn 14 ngày). Vì vậy:
- hạn khóa phải **ngắn hơn 14 ngày**, nếu không `rclone sync` báo lỗi khi xóa bản cũ;
- **không** thêm lifecycle rule trên bucket: nó đánh nhau với `rclone sync`.

## Bước 1: bucket lock (Cloudflare)

1. R2 → bucket `pp-db-backups` → **Settings** → **Bucket lock rules** → **Add rule**.
2. Tên `pp-backup-8d`; áp cho mọi object (prefix để trống); giữ **8 ngày** (D15 V1).
3. Lưu, gửi Claude ảnh chụp.

**Kiểm:** Claude thử xóa một bản backup mới bằng key backup: phải bị từ chối. Lần `rclone sync` kế tiếp (sau giờ backup) không báo lỗi: bản cũ hơn 14 ngày đã hết khóa.

## Bước 2: monitor Datadog "backup quá 26 giờ"

Điều kiện: log job backup Máy 6 lên Datadog (TD-05, Guide S7 §log). Khi có:

1. Datadog → **Monitors** → **New Monitor** → **Logs**.
2. Truy vấn log báo backup xong (ví dụ log của container `pg-backup-upload` trên host `pp-m6-db`; Claude chốt chuỗi theo log thật của job).
3. Điều kiện: số log **dưới 1** trong **26 giờ**; tên `PP backup Máy 6 quá 26 giờ`; báo về kênh đã dùng cho 5 monitor ở Guide S7.

Chưa có log thì tạm dùng: hằng ngày chạy `ssh m6 'cd /opt/pps/m6 && docker compose exec -T pg-backup ls -lt /backups | head -3'` trong lúc kiểm sáng (bản dump nằm ở volume `pg-backup-data`, service `pg-backup` dump, `pg-backup-upload` đẩy lên R2) (Guide theo dõi).

**Kiểm:** tắt tạm job một ngày trên bản thử hoặc dùng **Test Notifications** của monitor: thông báo tới đúng kênh.

## Bước 3: snapshot đĩa Máy 6 trước demo

1. Chốt ngày demo; làm **trước 1 ngày**, sau backup đêm.
2. Chủ tài khoản Oracle chứa Máy 6: **Compute → Instances → `pp-m6-db` → Boot volume → Create boot volume backup** (Full). Có block volume dữ liệu thì backup cả nó.
3. Đặt tên `pp-m6-db-before-demo-<ngày>`. Gói Always Free có giới hạn số bản backup volume: xóa bản cũ không dùng.

**Kiểm:** bản backup ở trạng thái **Available**; ghi ngày vào tracker.

## Bước 4: ghi sai khác D15

| D15 V1 ghi | Thực tế | Vì sao |
|---|---|---|
| Lifecycle xóa sau 8 ngày | Giữ 14 ngày bằng `rclone sync` từ Máy 6, không lifecycle | Lifecycle đánh nhau với `rclone sync`; 14 ngày đủ quay lại sau một sprint |
| Lock 8 ngày | Lock 8 ngày (Bước 1) | Khớp |

Claude ghi bảng này vào handoff HO-M2-07 và nhắc trong report.

## Lỗi thường gặp

| Lỗi | Nguyên nhân | Cách xử lý |
|---|---|---|
| `rclone sync` báo `AccessDenied` khi xóa | Hạn khóa dài hơn 14 ngày | Giảm hạn khóa về 8 ngày |
| Monitor báo sai mỗi sáng | Chuỗi log không khớp, hoặc múi giờ | Sửa truy vấn theo log thật |
| Không tạo được boot volume backup | Hết hạn mức Always Free | Xóa bản backup cũ, hoặc hỏi chủ tài khoản |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/03-guide-s2-m6-database|Guide S2 Máy 6]] (job backup, bước 8)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/09-guide-s7-datadog|Guide S7 Datadog]] (5 monitor, log)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt|Technical Debt]] (TD-05)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/12-infra-gap-review|Rà soát infra]] §3 S13
