---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, aws, gcp, vm, pps]
aliases: [Option B AWS GCP, Phương án B kết hợp AWS và GCP]
status: Không chọn
created: 2026-11-24
updated: 2026-11-25
---
# 🔀 Phương án B - AWS + GCP (không chọn)

> [!abstract] Tóm tắt
> Hai máy frontend chạy trên một tài khoản **AWS Free plan sẵn có**, 8 máy còn lại trên **2 tài khoản GCP**. Vai trò từng máy giữ nguyên như phương án A. Chỉ cần 2 người có thẻ GCP, nhưng cả hai tài khoản GCP đầy đúng 8 vCPU, không còn chỗ nâng máy. **Không chọn** từ 2026-11-25; giữ lại làm hồ sơ lựa chọn thay thế.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/00-index|🏠 VM Options]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/01-option-a-gcp|Option A]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/03-comparison-and-cost|Comparison]]

> [!warning] Hạ tầng đã đổi sang Oracle (2026-12-13)
> Phương án B vẫn không chọn; hạ tầng chọn là Oracle (PQ-121). Xem [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|§10 Hạ tầng Oracle]].

> [!warning] Hồ sơ, không triển khai
> Phương án A đã chốt 2026-11-25 (PQ-104) và bản chốt của tài liệu nguồn không còn phương án B. Mọi chỗ ghi "tài liệu nguồn" trong note này là **bản 23/11**. Không dùng note này để cấu hình. Muốn mở lại B phải hỏi người dùng và sửa [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|rationale]] (liên quan PQ-116).

## 1. Phân bổ máy

```mermaid
flowchart TB
    subgraph W["AWS Free plan"]
        W1["Máy 3 Frontend CP"]
        W2["Máy 3 Frontend PP"]
    end
    subgraph A["GCP A - CP"]
        A1["Máy 1, 2 Backend CP"]
        A6["Máy 6 DB CP"]
        A5["Máy 5 PMS (chung)"]
    end
    subgraph B["GCP B - PP"]
        B1["Máy 1, 2 Backend PP"]
        B6["Máy 6 DB PP"]
        B4["Máy 4 Kafka + Gateway + Discovery (chung)"]
    end
    BR["Trình duyệt"] --> W
    BR -- "HTTPS public" --> B4
    A -- "VPC peering A-B" --- B
    style W fill:#f4ecf7,stroke:#6C3483,color:#1a1a1a
    style A fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style B fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style B4 fill:#1F618D,stroke:#154360,color:#ffffff
    style A5 fill:#1F618D,stroke:#154360,color:#ffffff
```

Frontend trên AWS chỉ giao file tĩnh; trình duyệt gọi Gateway qua HTTPS public. Mọi luồng backend, DB, Kafka, PMS nằm trong GCP.

## 2. Cấu hình từng máy

| Máy | Vai trò | Nơi chạy | Loại máy | vCPU / RAM | Nhận kết nối từ internet |
|---|---|---|---|---|---|
| 1 (mỗi team) | Backend A | GCP A (CP), GCP B (PP) | e2-standard-2 | 2 / 8 GB | Không |
| 2 (mỗi team) | Backend B | GCP A (CP), GCP B (PP) | e2-standard-2 | 2 / 8 GB | Không |
| 3 (mỗi team) | Frontend | AWS | t3.small | 2 / 2 GB | 80, 443 |
| 6 (mỗi team) | DB/cache | GCP A (CP), GCP B (PP) | e2-standard-2 | 2 / 8 GB | Không |
| 4 (chung) | Kafka, Gateway, Discovery | GCP B | e2-standard-2 | 2 / 8 GB | 443 |
| 5 (chung) | PMS và DB/cache | GCP A | e2-medium | 2 / 4 GB | Theo thỏa thuận với squad đối tác |

## 3. Tài khoản

| Tài khoản | Chủ tài khoản | Máy | vCPU |
|---|---|---|---|
| AWS (Free plan) | Bách (theo tài liệu nguồn) | Máy 3 của CP và PP | 4 |
| GCP A | Một thành viên CP - `[CẦN ĐIỀN]` | Máy 1, 2, 6 của CP + Máy 5 | 8 |
| GCP B | Một thành viên PP - `[CẦN ĐIỀN]` | Máy 1, 2, 6 của PP + Máy 4 | 8 |

- **Cần thêm chỗ trên GCP:** chuyển Máy 5 sang AWS `c7i-flex.large` (4 GB, cần thêm credit AWS từ các hoạt động), hoặc mở tài khoản GCP thứ ba (quay về A).
- **Hết credit AWS:** image frontend đã có trong registry, dựng lại trên GCP (ước tính của tài liệu nguồn: chưa tới một giờ).

## 4. Chi phí

| Tài khoản | Chi phí/giờ | Theo lịch (~426 giờ) | 24/7 từ 15/12 (~700 giờ) |
|---|---|---|---|
| AWS | ~$0.053 | ~$23 | ~$37 |
| GCP A | ~$0.29 | ~$123 | ~$202 |
| GCP B | ~$0.33 | ~$141 | ~$232 |

AWS: tài liệu nguồn ghi ~$65 vì tính chạy 24/7 tới M2 (~1230 giờ). Tài liệu nguồn ghi GCP B khoảng $275 khi chạy 24/7 từ giữa tháng 12; con số đó ứng với ~831 giờ (tới khoảng 18/01), không phải ~700 giờ như phương án A - DR-09.

## 5. So với phương án A

| Được | Mất |
|---|---|
| Tận dụng EC2 sẵn có | GCP A và B dùng đúng 8 vCPU, không nâng được Máy 4 |
| Chỉ cần 2 người có thẻ GCP | Thêm một nền tảng phải vận hành |
| Frontend không cần mạng riêng giữa hai cloud | CORS và HTTPS ở hai đầu; Kubernetes phải trải hai cloud (tính năng Tailscale của k3s còn **experimental**) |

## 6. Rủi ro và mạng riêng của B

Chuyển từ note Risks & Drills và Network & Security để giữ hồ sơ; ngừng theo dõi từ 2026-11-25.

| Rủi ro | Ảnh hưởng | Giảm thiểu đã cân nhắc |
|---|---|---|
| AWS Free plan hết credit / hết 6 tháng (DR-10) | Frontend ngừng | Kiểm tra ngày hết hạn; image sẵn để dựng trên GCP |
| Quota vCPU AWS thấp | Không đủ 2 t3.small | Kiểm tra Service Quotas, xin tăng sớm |
| GCP A, B đầy 8 vCPU | Không nâng được Máy 4 | Chuyển Máy 5 sang AWS hoặc quay về A |
| Cluster k3s xuyên cloud không ổn định | Mất điểm cộng hoặc hỏng bản deploy | Lùi về k3s trên 8 máy GCP |
| Mất một tài khoản GCP | Mất 4 máy gồm một máy chung | Dựng lại từ GitHub |

Mạng nếu dùng B: một kết nối peering A-B, firewall mở hai phía; AWS dùng security group chỉ mở 80/443 (và SSH cho thành viên), Elastic IP cho Máy 3; AWS không cần đường riêng vào GCP vì trình duyệt gọi thẳng Gateway.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/06-kubernetes-bonus|Kubernetes Bonus]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/07-source-review|Source Review]]
- [EC2 Free Tier usage](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-free-tier-usage.html)
- [AWS Free Tier: $200 credit, 6 tháng](https://aws.amazon.com/about-aws/whats-new/2025/07/aws-free-tier-credits-month-free-plan/)
- [Giá t3.small tham khảo (doit)](https://www.doit.com/compute/spot/ap-southeast-1/t3.2xlarge)
