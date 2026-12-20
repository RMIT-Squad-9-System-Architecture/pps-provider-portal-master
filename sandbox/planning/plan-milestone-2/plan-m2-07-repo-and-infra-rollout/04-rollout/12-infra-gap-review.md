---
id: PLAN-M2-07-04-12
tags: [planning, milestone-2, deployment, review, infra, pps]
aliases: [Rà soát infra PLAN-M2-07, Infra gap review M2]
created: 2026-12-18
updated: 2026-12-18
---
# 🔍 Rà soát infra còn thiếu (2026-12-18)

> [!abstract] TL;DR
> Người dùng 2026-12-18: PLAN-M2-07 phải dựng xong infra. Claude so thiết kế với code trên `main`, Compose deploy, `.secrets` (chỉ xem biến có giá trị hay không) và broker Kafka đang chạy.
>
> S0 → S8 đã đủ phần chạy được. Còn **5 nhóm** chưa dựng, tách thành bước mới:
> - **S9** kho ảnh R2;
> - **S10** topic Kafka;
> - **S11** secret và cấu hình bảo mật nội bộ;
> - **S12** dịch vụ ngoài (SMTP, PayPal, Google);
> - **S13** an toàn backup và việc trước demo.
>
> Cần chốt 4 câu: PQ-819 → PQ-822. Guide S9 đã viết. Guide S10 → S13 viết khi bắt đầu từng bước.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/11-guide-s9-r2-images|11 Guide S9 R2]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/13-guide-s10-kafka-topics|13 Guide S10]]

## 1. Cách rà

```mermaid
flowchart LR
    D["Thiết kế<br/>registry, SDD 01, 02<br/>D06, catalog Kafka<br/>D15 V1, D19"] --> X{"So từng mục"}
    C["Code main<br/>9 service: biến đọc"] --> X
    E["Deploy<br/>compose, env.example<br/>.secrets có giá trị?"] --> X
    L["Đang chạy<br/>topic trên Kafka Máy 4"] --> X
    X --> G["5 nhóm thiếu<br/>S9 → S13"]
    style X fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style G fill:#1F618D,stroke:#154360,color:#ffffff
```

Không in giá trị secret nào. Không đăng nhập Cloudflare, Google, PayPal: phần nằm ở các tài khoản đó ghi là "chưa kiểm được".

## 2. Đã đủ (không cần làm thêm)

15 PostgreSQL, 4 Redis TLS, Elasticsearch, user chỉ đọc; Kafka broker và user `pp`, 6 user CP; Eureka 2 peer, Gateway, Edge, Caddy và chứng chỉ; DNS 7 tên; CI/CD và GHCR; Datadog 6 agent; backup PostgreSQL lên R2; PMS skeleton; xem DB bằng pgAdmin. Bằng chứng ở tracker S0 → S8 và [#251](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/251).

## 3. Còn thiếu

### S9. Kho ảnh R2 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/11-guide-s9-r2-images|Guide S9]])

| Thiếu | Bằng chứng | Chặn |
|---|---|---|
| Bucket ảnh deploy và local, 4 token, URL công khai | `ENV_M1` có bucket nhưng key trống; Account chưa có biến R2 | #173 logo, #187 ảnh phòng |
| Compose Máy 1 truyền sai tên biến key Catalogue | Compose `R2_ACCESS_KEY_ID`, code đọc `R2_CATALOGUE_ACCESS_KEY_ID` | Như trên |
| URL công khai cần zone ở Cloudflare | DNS đang ở Namecheap BasicDNS | **PQ-819** |

### S10. Topic Kafka

| Thiếu | Bằng chứng | Chặn |
|---|---|---|
| Broker chưa có topic nghiệp vụ nào | `kafka-topics --list` trên Máy 4 (2026-12-18): chỉ có `__consumer_offsets`, `pp.healthcheck`; `auto.create.topics.enable=false` | Mọi event, request giữa service và với CP |
| PP phải tạo **38 topic** | 14 topic `pp.*` và 14 `.dlt` theo [[technical-documents/external-systems/01-pp-kafka-message-catalog\|Kafka catalog]] §1 (3 partition; 5 topic compact, còn lại delete 7 ngày hoặc 48 giờ); 10 topic `rs.*` có cột "Bên tạo" là PP theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §2 | |
| 12 topic `rs.*` do CP tạo | D06 §2 | Việc của CP (Lam); PP chỉ báo danh sách |
| Broker không bật authorizer: user nào đăng nhập được cũng đọc, ghi mọi topic | `server.properties` không có `authorizer.class.name`; D06 §8 đề xuất ACL theo topic | **PQ-821** |

Topic `pms.*` (D06 §7) chưa tạo: chờ PQ-804 chốt PMS nói chuyện bằng Kafka hay HTTP.

### S11. Secret và cấu hình bảo mật nội bộ

| Thiếu | Bằng chứng | Chặn |
|---|---|---|
| Khóa token `JWE_ENC_KEYS`, `JWE_ACTIVE_KID`, `JWT_SIGNING_PRIVATE_KEY`, `JWT_VERIFY_PUBLIC_KEYS` | Account đã đọc `JWE_*` (mặc định rỗng), Compose không truyền; `gen-secrets.sh` chưa sinh | Đăng nhập, mọi API cần token |
| Token Revocation Store chỉ có user `default` toàn quyền, Gateway dùng user này | Registry: Account ghi, Gateway chỉ đọc `revoked:*`, hai user khác nhau | Ai có mật khẩu của Gateway cũng ghi, xóa được danh sách token thu hồi |
| Chính sách đuổi key của Redis lệch SDD | Máy 6: cả 4 Redis `allkeys-lru`. [[technical-documents/sdd/02-data-storage\|SDD 02]]: Revocation `noeviction`, 3 kho còn lại `volatile-lru` | Hết bộ nhớ thì Redis có thể đuổi `revoked:*`: token đã thu hồi lại dùng được |
| `GATEWAY_SERVICE_SECRET_CATALOGUE`, `_BOOKING`; `PARTNER_CP_KEY_HASHES` | Registry bắt buộc, chưa có ở env nào | Route partner CP → PP |
| User Flyway tách khỏi user ứng dụng (`PP_DB_*_MIGRATION_*`) | Registry bắt buộc; Máy 6 mỗi database một user, Flyway đang chạy bằng user ứng dụng (`flyway_schema_history` có ở 7 database) | **PQ-822**: tách bây giờ khi bảng còn rỗng thì rẻ nhất |

### S12. Dịch vụ ngoài

| Thiếu | Bằng chứng | Chặn |
|---|---|---|
| SMTP: chưa chọn nhà cung cấp | `ENV_M1`, `ENV_M2`: `SMTP_HOST` là giá trị giữ chỗ `smtp.invalid`, user và mật khẩu trống; registry "chờ chọn nhà cung cấp" | Email kích hoạt [#165](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/165), thông báo. **PQ-820** |
| SPF, DKIM, DMARC cho `roomscanner.me` | [[technical-documents/devops/02-domain-strategy\|Domain Strategy]] §5: không gửi mail khi chưa có | Như trên |
| PayPal Sandbox app | Booking đọc `PAYPAL_CLIENT_ID`, `PAYPAL_CLIENT_SECRET` (mặc định rỗng), Compose không truyền | Escrow |
| Google OAuth client | Registry `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`; chưa có client, code chưa đọc | Đăng nhập Google |

### S13. Backup an toàn và việc trước demo (D15 V1)

| Thiếu | Bằng chứng | Chặn |
|---|---|---|
| Bucket lock 8 ngày trên `pp-db-backups` | Chưa kiểm được (Cloudflare). Lock không quá 14 ngày thì vẫn hợp với `rclone sync` | Lộ key backup thì kẻ khác xóa được bản sao |
| Cảnh báo khi bản backup mới nhất quá 26 giờ | 5 monitor Datadog (Guide S7 §7) không có monitor này | Backup hỏng mà không ai biết |
| Snapshot đĩa Máy 6 trước ngày demo | Chưa có người làm, chưa có mốc | Mất dữ liệu demo |
| D15 ghi lifecycle 8 ngày, thực tế giữ 14 ngày (S2-9) | Guide S2 bước 8 | Không chặn. Ghi lại sai khác; **không** thêm lifecycle vì nó sẽ đánh nhau với `rclone sync` |

Những việc đã theo dõi ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt|Technical Debt]] (TD-02, TD-03, TD-04, TD-05) và PQ-804 không lặp lại ở đây.

## 4. Thứ tự đề xuất

```mermaid
flowchart LR
    S9["S9 R2<br/>#173, #187"] --> S11["S11 Secret<br/>đăng nhập"] --> S12["S12 SMTP, PayPal<br/>Google"] --> S10["S10 Topic<br/>Kafka"] --> S13["S13 Backup<br/>trước demo"]
    style S9 fill:#1F618D,stroke:#154360,color:#ffffff
    style S13 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

S9 đi trước vì người dùng hỏi trước và guide đã sẵn sàng. Thứ tự các bước sau có thể đổi theo feature nào lên `main` trước. Mỗi bước vẫn làm từng cái một, chờ người dùng đồng ý.

## 5. Câu hỏi cần chốt

| PQ | Câu hỏi | Đề xuất |
|---|---|---|
| PQ-819 | URL công khai của bucket ảnh | Chuyển nameserver sang Cloudflare Free, bản ghi DNS only; `img-pp`, `logo-pp` (Guide S9 §3) |
| PQ-820 | Nhà cung cấp SMTP cho deploy | ✅ Chốt 2026-12-19: Resend. Đề xuất cũ: chọn dịch vụ có gói miễn phí và cho xác thực domain (SPF, DKIM); chốt khi bắt đầu S12 |
| PQ-821 | Bật ACL Kafka bây giờ hay ghi nợ | ⏸ Ghi nợ TD-06 (2026-12-19). Đề xuất: ghi nợ (TD), làm sau khi topic hai bên ổn định và CP đồng ý: bật authorizer trên broker chung dễ làm CP mất kết nối |
| PQ-822 | Tách user Flyway khỏi user ứng dụng | ✅ Chốt 2026-12-19: tách ngay ở S11, khi bảng còn rỗng; để muộn thì phải đổi owner từng bảng |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking|Plan Status Tracking]] (S9 → S13)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/02-pending-questions/01-open-questions|Open Questions]] (PQ-819 → PQ-822)
- [[technical-documents/devops/00-index|DevOps registry]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD 01 Edge, security]] · [[technical-documents/sdd/02-data-storage|SDD 02 Data storage]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]
