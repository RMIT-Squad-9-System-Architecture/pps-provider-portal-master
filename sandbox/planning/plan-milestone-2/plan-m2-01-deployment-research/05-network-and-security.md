---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, network, security, pps]
aliases: [Deployment Network, Mạng và bảo mật deploy]
status: Đề xuất
created: 2026-11-24
updated: 2026-11-25
---
# 🔐 Mạng và bảo mật

> [!abstract] Tóm tắt
> Mỗi tài khoản một VPC custom mode, nối hình sao qua tài khoản C; mọi luồng nội bộ dùng **IP nội bộ** (đã chốt 2026-11-25). Từ internet chỉ vào được frontend và Gateway. Phần bổ sung so với tài liệu nguồn: đường **ra** internet của các máy không có IP public, luồng Gateway → Redis revocation, **domain bắt buộc cho Google SSO**, và SMTP không được dùng port 25.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|🏠 PLAN-M2-01]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity|Placement]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/06-kubernetes-bonus|Kubernetes]]

> [!warning] Hạ tầng đã đổi sang Oracle (2026-12-13)
> VPC peering, SSH qua IAP, Cloud NAT là của GCP; cách nối 10 VM đã chốt Tailscale (PQ-125, 2026-12-14). Ma trận luồng vẫn dùng làm danh sách cổng cần mở. Xem [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|§10 Hạ tầng Oracle]].

## 1. VPC và peering

| Quy tắc | Căn cứ |
|---|---|
| VPC **custom mode**, dải IP không trùng (10.10/10.20/10.30) | Hai VPC auto mode không peer được; subnet trùng dải thì peering lỗi ([VPC Network Peering](https://docs.cloud.google.com/vpc/docs/vpc-peering)) |
| Peering A-C và B-C (nối được cả project khác organization); chủ **cả hai** project đều tạo kết nối | Không bắc cầu: A và B không thấy nhau, đúng ý đồ kiến trúc |
| Mỗi project tự mở firewall cho dải IP của bên kia | Peering không trao đổi luật firewall |
| Dùng IP nội bộ, không dùng DNS nội bộ của Compute Engine; áp dụng cho Kafka, Service Discovery và chuỗi kết nối DB | Tên nội bộ không phân giải được qua peering |
| Dự phòng: Tailscale trên mọi máy | Nếu trial không cho tạo peering; thử ở GĐ1 |

Peering thứ ba A-B **chỉ** thêm khi làm k3s ([[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/06-kubernetes-bonus#3. Mạng cho cluster|Kubernetes §3]]). Nếu squad đối tác vào Máy 5 bằng peering thì dải IP của họ cũng không được trùng ba dải trên (PQ-115).

## 2. Ma trận luồng (góc nhìn PP)

Port là giá trị mặc định của công nghệ; port service chốt ở GĐ2 và khai báo vào [[technical-documents/devops/00-index|DevOps registry]].

| # | Từ | Tới | Giao thức / port | Mục đích | Phạm vi mở |
|---|---|---|---|---|---|
| N1 | Internet | Máy 3 | HTTPS 443 (80 chuyển hướng) | Tải frontend | Công khai |
| N2 | Internet | Máy 4 Gateway | HTTPS 443 | REST của FE (SPA chạy trong trình duyệt, DR-21) và partner REST | Công khai |
| N3 | Máy 4 Gateway | Máy 1, 2 | HTTPS (CA nội bộ, D15 V5), port service | Định tuyến theo Eureka (BE-U05, U06) | Chỉ từ IP Máy 4 |
| N4 | Máy 1, 2 | Máy 4 Eureka | 8761 HTTPS + credential | Đăng ký, heartbeat | Chỉ subnet backend |
| N5 | Máy 1, 2 | Máy 4 Kafka | 9093 `SASL_SSL` (CP K78) | `pp.*`, `rs.*`, topic PMS | Chỉ subnet backend |
| N6 | Máy 1, 2 | Máy 6 | 5411 - 5425 (15 PostgreSQL), 6381 - 6384 (4 Redis), 9200 TLS (Elasticsearch, chỉ Search) - port là đề xuất của D05 §2, chốt ở DevOps registry | DB, Redis, Elasticsearch của chính service; mỗi kho một credential | Chỉ Máy 1, 2; không mở internet |
| N7 | **Máy 4 Gateway** | **Máy 6** Token Revocation Store | Redis, user chỉ đọc | Từ chối token đã thu hồi (D03 R7, PP-LOGIN-M03) | Chỉ IP Máy 4, chỉ port Redis đó |
| N8 | Máy 5 PMS | Máy 4 Kafka | 9093 `SASL_SSL` | BE-U09 | Chỉ IP Máy 5 |
| N9 | Squad đối tác; Máy 5 ra Kafka của squad đối tác (PM4) | Máy 5 / Kafka | Theo PQ-114, PQ-115 | PMS liên squad | Danh sách IP + xác thực |
| N10 | Máy 1, 2, 4, 5, 6 | Internet (chiều ra) | 443, 587 hoặc 465 | PayPal, Google, R2 (ảnh và backup `pp-db-backups`), API Cloud Monitoring và Cloud Logging, SMTP, pull image | Chỉ chiều ra; Máy 1, 2, 6 đi qua Cloud NAT (D15 V8) |
| N11 | Thành viên qua IAP | Mọi máy | SSH 22 | Quản trị (`gcloud compute ssh --tunnel-through-iap`) | Chỉ dải IAP `35.235.240.0/20`; Máy 1, 2, 6 không có IP công khai (D15) |
| N12 | Máy 3 nginx | Máy 4 Gateway | HTTP(S) qua peering | Chỉ khi chọn cách (b) của PQ-118 | Chỉ IP Máy 3 |

```mermaid
flowchart LR
    I["Internet"] --> F["Máy 3 Frontend"]
    I --> G["Máy 4 Gateway"]
    G --> BE["Máy 1, 2"]
    G -- "N7 chỉ đọc" --> RV["Máy 6<br/>Revocation Redis"]
    BE --> DB["Máy 6 DB + Redis"]
    BE <--> K["Máy 4 Kafka"]
    PMS["Máy 5 PMS"] <--> K
    BE -- "N10 chiều ra" --> X["PayPal, Google, R2, SMTP, Cloud API"]
    style I fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style G fill:#1F618D,stroke:#154360,color:#ffffff
    style K fill:#935116,stroke:#6E2C00,color:#ffffff
    style RV fill:#6C3483,stroke:#4A235A,color:#ffffff
    style DB fill:#6C3483,stroke:#4A235A,color:#ffffff
```

## 3. Đường ra internet (DR-06)

Máy không có IP ngoài thì không tự ra internet được, trong khi Account cần SMTP, Google, R2; Booking và PMS Integration cần PayPal; mọi máy cần pull image.

| Cách | Ưu | Nhược |
|---|---|---|
| Gán IP ngoài tạm thời, firewall chặn mọi chiều vào | Đơn giản, $0.005/giờ mỗi IP | Máy có địa chỉ công khai, phụ thuộc firewall đúng |
| Cloud NAT cho subnet | Không có IP công khai trên máy backend | Thêm chi phí và cấu hình; giá chưa kiểm chứng |

Đề xuất: Cloud NAT nếu kiểm tra giá ở GĐ1 thấy chấp nhận được, nếu không thì IP ngoài + chặn chiều vào (PQ-107). SMTP: GCP chặn port 25 ra ngoài, **465 và 587 dùng được** ([Compute Engine](https://docs.cloud.google.com/compute/docs/tutorials/sending-mail)) - ảnh hưởng email kích hoạt PP-REG-S03.

## 4. Domain và HTTPS (DR-08)

- Google SSO không nhận redirect URI là IP thô, phải HTTPS và domain thuộc public suffix list ([Google OAuth](https://developers.google.com/identity/protocols/oauth2/web-server)). Vì PP-REG-U01, PP-LOGIN-U01 cần SSO trên môi trường deploy nên **domain là bắt buộc**, không chỉ là cách giảm rủi ro IP đổi.
- R2 cũng cần domain công khai cho bucket ảnh (registry `R2_*_PUBLIC_URL`). Một domain đặt ở Cloudflare dùng được cho cả hai.
- Đề xuất subdomain: `app-pp.<domain>`, `app-cp.<domain>` (Máy 3), `api-pp.<domain>`, `api-cp.<domain>` hoặc `api.<domain>` (Máy 4), `img.<domain>` (R2). Cùng domain gốc giúp cookie refresh token cùng site; CORS vẫn phải cấu hình ở Gateway.
- Hai Gateway chung IP Máy 4 cùng cần 443 thì dùng Edge Proxy chia theo hostname (✅ PQ-110, CP K76, K77). Contract đang có hai biến `PP_GATEWAY_URL` và `CP_GATEWAY_URL`.

### Đường frontend → Gateway (DR-21)

Tài liệu nguồn ghi "Frontend và backend của mỗi team gọi vào máy 4 qua VPC peering". Với React SPA, mã chạy trong **trình duyệt** nên không đi qua peering, trừ khi nginx trên Máy 3 làm proxy.

| Cách | Ưu | Nhược |
|---|---|---|
| (a) Trình duyệt gọi thẳng `api-*.<domain>` | Đơn giản; Gateway thấy IP thật cho rate limit; khớp câu "từ internet chỉ mở frontend và Gateway" | Phải cấu hình CORS và cookie cùng site |
| (b) nginx Máy 3 chuyển `/api` tới IP nội bộ Máy 4 | Cùng origin, không cần CORS; khớp câu "qua VPC peering" | Gateway phải đọc `X-Forwarded-For`; mọi request thêm một chặng qua Máy 3 |

Giả định đang dùng: (a), chốt ở PQ-118 cùng D07.

## 5. Docker và đăng ký service

| Quy tắc | Lý do |
|---|---|
| Eureka đăng ký IP nội bộ của VM + port đã map, không dùng 172.x | Gateway ở máy khác không gọi được IP Docker |
| Kafka `advertised.listeners` = IP nội bộ Máy 4, không dùng `localhost` hay tên container; thêm listener riêng nếu squad đối tác cần vào | Client nhận địa chỉ này để kết nối lại |
| Build `docker buildx --platform linux/amd64` | Tránh `exec format error` khi build trên máy Arm |
| IP tĩnh, gắn domain, cho Máy 3, Máy 4 | IP ngoài đổi sau stop/start |
| Kafka SASL/SCRAM + ACL theo subsystem, quota cho CP | Contract `00-conventions.md`, BE-U04, D03 |

## 6. Secret

| Nhóm | Ví dụ | Cách giữ |
|---|---|---|
| Đã có trong registry | `R2_*_SECRET_ACCESS_KEY` | File `.env` trên VM, quyền đọc hạn chế, không commit |
| Sẽ thêm ở GĐ3 | Mật khẩu DB từng service, credential Eureka, user SASL Kafka, khóa JWE, PayPal, Google, SMTP, token pull image | Khai báo **tên** vào registry trước; giá trị không vào Git |

Repository chỉ được public trong 24 giờ trước hạn nộp (TW-E02), nên secret từng commit sẽ lộ kèm lịch sử: cần quét secret toàn bộ lịch sử Git trước khi public (T11).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/00-index|D07 Edge, Security & Resilience]]
- [[technical-documents/devops/00-index|DevOps Documentation]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/08-risks-and-drills|Risks & Drills]]
