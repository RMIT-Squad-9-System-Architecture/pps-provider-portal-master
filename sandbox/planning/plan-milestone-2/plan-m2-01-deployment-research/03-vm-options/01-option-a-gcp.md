---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, gcp, vm, pps]
aliases: [Option A GCP, Phương án A thuần GCP]
status: Đã chốt
created: 2026-11-24
updated: 2026-11-28
---
# ☁️ Phương án A - thuần GCP

> [!abstract] Tóm tắt
> **Đã chốt 2026-11-25** (tài liệu nguồn, dòng "Quyết định"; PQ-104). 10 VM trên **3 tài khoản GCP Free Trial**, region asia-southeast1 (Singapore), chạy Docker Compose. Không tài khoản nào vượt 8 vCPU nên không nâng lên tài khoản trả phí. Máy dùng chung (4, 5) ở tài khoản C; C dư 4 vCPU và đó là **toàn bộ** chỗ dư của squad.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/00-index|🏠 VM Options]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/02-option-b-aws-gcp|Option B]]

> [!warning] Hạ tầng đã đổi sang Oracle (2026-12-13)
> Phương án A không còn dùng từ 2026-12-13 (PQ-121). Xem [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|§10 Hạ tầng Oracle]].

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Phân bổ máy]] |
| 2 | [[#2. Cấu hình từng máy]] |
| 3 | [[#3. Tài khoản]] |
| 4 | [[#4. Chi phí và lịch chạy]] |
| 5 | [[#5. Phạm vi đã chốt]] |

## 1. Phân bổ máy

Squad dùng 10 máy: mỗi team 4 máy riêng (2 backend, frontend, DB) và 2 máy chung. Mức tối thiểu của đề là 8 máy; hai máy DB là phần thêm mà đề cho phép.

```mermaid
flowchart TB
    subgraph A["Tài khoản A - team CP - 10.10.0.0/24 - 8 vCPU"]
        A1["Máy 1 Backend A"]
        A2["Máy 2 Backend B"]
        A3["Máy 3 Frontend"]
        A6["Máy 6 DB/cache"]
    end
    subgraph C["Tài khoản C - dùng chung - 10.30.0.0/24 - 4 vCPU"]
        C4["Máy 4 Kafka + Gateway + Discovery"]
        C5["Máy 5 PMS"]
    end
    subgraph B["Tài khoản B - team PP - 10.20.0.0/24 - 8 vCPU"]
        B1["Máy 1 Backend A"]
        B2["Máy 2 Backend B"]
        B3["Máy 3 Frontend"]
        B6["Máy 6 DB/cache"]
    end
    A -- "VPC peering A-C" --- C
    B -- "VPC peering B-C" --- C
    P["Squad đối tác"] -. "chỉ Máy 5 - xem DR-04" .-> C5
    style A fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style B fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style C fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style C4 fill:#1F618D,stroke:#154360,color:#ffffff
    style C5 fill:#1F618D,stroke:#154360,color:#ffffff
```

Hai máy backend của một team dùng chung Máy 6 của team đó, nên tắt một máy backend không mất dữ liệu. Backend gọi Máy 4 qua VPC peering; đường frontend → Gateway xem DR-21 (PQ-118).

## 2. Cấu hình từng máy

| Máy | Vai trò | Loại máy | vCPU / RAM | Thành phần | Nhận kết nối từ internet |
|---|---|---|---|---|---|
| 1 (mỗi team) | Backend A | e2-standard-2 | 2 / 8 GB | Một nhóm service theo bounded context + bản chính của login và booking | Không |
| 2 (mỗi team) | Backend B | e2-standard-2 | 2 / 8 GB | Nhóm service còn lại + bản sao của login và booking | Không |
| 3 (mỗi team) | Frontend | e2-small | 2 / 2 GB | Bản build frontend trên nginx | 80, 443 |
| 6 (mỗi team) | DB/cache | e2-standard-2 | 2 / 8 GB | DB riêng mỗi service, các shard, các Redis (DR-02, DR-13) | Không |
| 4 (chung) | Hạ tầng | e2-standard-2 | 2 / 8 GB | Kafka (KRaft), API Gateway, Service Discovery; k3s server nếu làm Kubernetes | 443 (Gateway) |
| 5 (chung) | PMS | e2-medium | 2 / 4 GB | PMS và DB/cache của nó | Theo thỏa thuận với squad đối tác |

- Máy 1, 2 dùng 8 GB cho an toàn; 4 GB không đủ theo [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity#2. Ngân sách RAM|ngân sách RAM]].
- "Nhận kết nối từ internet: Không" chỉ nói chiều **vào**; các máy vẫn cần đi ra ngoài (PayPal, Google, SMTP, R2, pull image) - DR-06.
- **Search** cũng chạy trên cả Máy 1 và 2 của PP (chốt 2026-11-28; DR-01, PQ-117). Phân bổ service PP cụ thể: [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity|Placement]].

## 3. Tài khoản

| Tài khoản | Chủ tài khoản | Máy | vCPU | Dải IP subnet |
|---|---|---|---|---|
| A | Một thành viên CP - `[CẦN ĐIỀN]` (PQ-111) | Máy 1, 2, 3, 6 của CP | 8 | 10.10.0.0/24 |
| B | Một thành viên PP - `[CẦN ĐIỀN]` (PQ-105) | Máy 1, 2, 3, 6 của PP | 8 | 10.20.0.0/24 |
| C | Một thành viên bất kỳ - `[CẦN ĐIỀN]` (PQ-105) | Máy 4, Máy 5 | 4 (dư 4) | 10.30.0.0/24 |

- **Giới hạn trial:** mỗi Free Trial chỉ chạy tối đa 8 core cùng lúc ([điều khoản Free Trial](https://cloud.google.com/terms/free-trial)) và **không xin tăng quota được** khi còn là trial ([Free Trial docs](https://docs.cloud.google.com/free/docs/free-cloud-features)). Thiếu quota thì chỉ có cách chuyển máy (DR-11).
- **Điều kiện đăng ký:** chủ tài khoản chưa từng trả tiền cho Google Cloud, Google Maps Platform, Firebase và chưa từng đăng ký Free Trial (DR-23). Ba chủ tài khoản là **ba người khác nhau**, tự đăng ký bằng danh tính và thẻ của mình; không lập nhiều tài khoản, không dùng chung thẻ.
- **Quyền truy cập:** chủ tài khoản thêm thành viên qua IAM (ví dụ Compute Admin), không chia sẻ mật khẩu.
- **Peering:** nối được cả project khác organization; hình sao A-C và B-C, không bắc cầu nên A và B chỉ gặp nhau qua Kafka và Gateway trên C. Chủ **cả hai** tài khoản đều tạo kết nối phía mình. Nếu làm Kubernetes chung cluster thì thêm peering A-B.
- **Dự phòng mạng:** trial không cho tạo peering thì nối các máy bằng Tailscale.
- **Squad đối tác vào Máy 5:** endpoint có xác thực + danh sách IP được phép, hoặc peering, hoặc Tailscale, theo thỏa thuận hai squad (PQ-115).

### Ngân sách 4 vCPU dư ở C (DR-19)

| Muốn dùng cho | vCPU | Khi nào |
|---|---|---|
| Chuyển một máy frontend hoặc DB của A hay B sang C | 2 mỗi máy | GĐ1 thấy thiếu quota |
| Nâng Máy 4 lên e2-standard-4 | +2 | Làm k3s ở GĐ6 (DR-15) |

Tổng chỉ đủ **hai lượt** 2 vCPU. Nếu cả A và B cùng phải chuyển một máy thì hết chỗ nâng Máy 4 và GĐ6 nghiêng về no-go. Chuyển Máy 6 sang C thì N6, N7 trong [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/05-network-and-security#2. Ma trận luồng (góc nhìn PP)|ma trận luồng]] phải sửa theo dải IP của C.

## 4. Chi phí và lịch chạy

| Tài khoản | Chi phí/giờ | 24/7 từ 15/12 tới M2 (~700 giờ) | Theo lịch (~426 giờ) |
|---|---|---|---|
| A hoặc B (backend 8 GB, **đã chọn**) | ~$0.27 | ~$188 | ~$114 |
| A hoặc B (backend 4 GB, không chọn) | ~$0.18 | ~$128 | ~$78 |
| C | ~$0.12 | ~$86 | ~$52 |

- **Lịch bật/tắt:** tới 05/01 chỉ bật khi làm việc; từ 06/01 chạy 24/7 tới khi xong phỏng vấn.
- **Cảnh báo ngân sách:** $150, $240, $300, đặt ngay khi tạo tài khoản.
- **Hạn credit:** $300, 90 ngày kể từ lúc đăng ký. Đăng ký 05/12 thì còn tới khoảng 05/03/2027; không đăng ký sớm hơn vì đồng hồ 90 ngày chạy ngay.
- **Không nâng lên tài khoản trả phí:** Free Trial kết thúc (hết 90 ngày **hoặc** hết $300) thì tài nguyên dừng, không phát sinh phí. Dữ liệu bị đánh dấu xóa và chỉ lấy lại được nếu nâng cấp trong 30 ngày ([Free Trial docs](https://docs.cloud.google.com/free/docs/free-cloud-features)), nên seed data phải nằm trên GitHub.
- Chạy 24/7 ngay từ 25/11 sẽ vượt $300 ở A/B (~1194 giờ ≈ $320), nên cần lịch bật/tắt.
- Con số chưa gồm ổ đĩa và IP ngoài; chi tiết và đệm sau 13/01 ở [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/03-comparison-and-cost#2. Chi phí tính lại|Comparison §2]].

## 5. Phạm vi đã chốt

| Hạng mục | Trạng thái |
|---|---|
| Phương án A, 3 tài khoản, 10 VM, region Singapore, loại máy từng VM | ✅ Chốt 2026-11-25 |
| Máy 6 riêng cho DB/cache mỗi team | ✅ Chốt cùng phương án A; hỏi thầy xác nhận (PQ-103) không chặn. ✅ Mọi DB, Redis, Elasticsearch của team trên Máy 6 (PQ-119 (d), 2026-11-25) |
| Dải IP, VPC custom mode, peering hình sao A-C, B-C, IP nội bộ | ✅ Chốt 2026-11-25 |
| Docker Compose trước, k3s sau khi Compose ổn | ✅ Chốt 2026-11-25; điều kiện go/no-go chi tiết còn PQ-109 |
| Login và Booking chạy trên cả hai máy | ✅ Chốt 2026-11-25 |
| Search chạy trên cả hai máy | ✅ Chốt 2026-11-28 (PQ-117) |
| Tên chủ tài khoản, domain, CP xác nhận, Gateway/Discovery trên Máy 4 | ❓ PQ-105, PQ-106, PQ-111 (PQ-110 ✅) |
| Bên host Máy 5, đường Kafka liên squad | ❓ PQ-113, PQ-114 |

> [!warning] Chốt phương án không phải cho phép tạo tài nguyên
> Đăng ký tài khoản, tạo VM, mua domain, mở port vẫn cần người dùng đồng ý từng lần (AGENTS §3f.5) và phải qua GĐ0.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/05-network-and-security|Network & Security]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/07-source-review|Source Review]]
- [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Deployment Hosting Rationale]]
- [VPC Network Peering](https://docs.cloud.google.com/vpc/docs/vpc-peering)
- [Free Trial và Free Tier của Google Cloud](https://docs.cloud.google.com/free/docs/free-cloud-features)
- [Giá e2-standard-2 asia-southeast1 (holori)](https://calculator.holori.com/gcp/vm/e2-standard-2/asia-southeast1) · [Giá e2-medium](https://gcloud-compute.com/e2-medium.html)
