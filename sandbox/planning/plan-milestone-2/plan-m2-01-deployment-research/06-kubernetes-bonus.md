---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, kubernetes, k3s, pps]
aliases: [Kubernetes Bonus, DEP-U06 k3s]
status: Đề xuất
created: 2026-11-24
updated: 2026-11-25
---
# ☸️ Kubernetes - điểm cộng DEP-U06

> [!abstract] Tóm tắt
> Kubernetes chỉ là **điểm cộng** (DEP-U06), phần bắt buộc không phụ thuộc vào nó. **Đã chốt 2026-11-25:** chỉ chuyển sang k3s khi bản Docker Compose trên 10 VM đã chạy ổn, không kịp thì bỏ qua. Thiết kế là một cluster k3s trong GCP, cần thêm peering A-B và nhiều khả năng phải nâng Máy 4. Điều kiện go/no-go chi tiết còn chờ PQ-109.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|🏠 PLAN-M2-01]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/05-network-and-security|Network]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/07-source-review|Source Review]]

> [!warning] Hạ tầng đã đổi sang Oracle (2026-12-13)
> k3s vẫn là điểm cộng sau Compose; node là ARM, mạng Tailscale (PQ-125). Xem [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|§10 Hạ tầng Oracle]].

## 1. Điều kiện go / no-go

Quyết ở cuối GĐ5 (mốc đề xuất 06/01). Thiếu một điều kiện thì **no-go** (PQ-109).

| # | Điều kiện | Bằng chứng |
|---|---|---|
| 1 | T01 → T11 đã đạt trên Compose | Issue drill đã đóng |
| 2 | Đã có findings của S1-05 và manifest thử với mock service | `knowledge/` hoặc `technical-documents/devops/` |
| 3 | Máy 4 đủ RAM cho k3s server (đề xuất PQ-110 + k3s ~6.9/8 GB), hoặc C còn 2 vCPU dư để nâng e2-standard-4 (DR-15, DR-19) | Bảng RAM đo ở GĐ2, ảnh quota C ở GĐ1, [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity#2. Ngân sách RAM\|ngân sách]] |
| 4 | CP đồng ý thêm peering A-B (chạm project A) | Ghi trong issue hoặc biên bản |
| 5 | Quay lại Compose được trong một lệnh | Runbook đã thử |
| 6 | Người làm giải thích được (M2-P01: mỗi thành viên phải trả lời) | Diễn tập nội bộ |

## 2. Thiết kế chung

| Hạng mục | Cách làm |
|---|---|
| Cluster | Một cluster k3s cho cả squad, mỗi team một namespace |
| Server | Máy 4; các máy còn lại chạy agent |
| Giữ đúng phân bổ DEP-U | Label `machine=1..6`, `team=cp` hoặc `team=pp`; mỗi Deployment/StatefulSet dùng `nodeSelector` với **cả hai** label vì `machine=1` có ở hai team (Máy 4, 5 chỉ dùng `machine`) |
| Taint | Đặt lên Máy 3, 4, 5, 6 để pod khác không chạy lấn sang; pod **thuộc** các máy đó phải khai báo `tolerations`. `--node-taint` của k3s chỉ áp dụng lúc đăng ký node ([k3s agent](https://docs.k3s.io/cli/agent)); đổi về sau thì dùng `kubectl taint` |
| Discovery | Vẫn chạy Eureka (D03; tài liệu nguồn cho Eureka hoặc Consul) có credential để chứng minh BE-U06, không chỉ dựa vào DNS của Kubernetes |
| Ingress | Tắt Traefik (`--disable=traefik`) để Gateway là cổng vào duy nhất |
| Kafka | Ghim Máy 4. Tài liệu nguồn gợi ý operator Strimzi; Strimzi dùng `StrimziPodSet` thay StatefulSet và thêm pod operator vào Máy 4 đang sát RAM (DR-22) → đề xuất **StatefulSet thuần 1 broker** |
| DB | Ghim Máy 6 theo team, StatefulSet với persistent volume `local-path` |
| Secret | Kubernetes Secret tạo từ file ngoài Git |

Port giữa các node (theo [tài liệu k3s](https://docs.k3s.io/installation/requirements)): 6443/TCP tới server, 10250/TCP và 8472/UDP giữa mọi node, chỉ mở giữa ba dải IP nội bộ. Dải pod/service mặc định của k3s (10.42.0.0/16, 10.43.0.0/16) không trùng 10.10, 10.20, 10.30.

## 3. Mạng cho cluster

```mermaid
flowchart LR
    A["Project A - CP<br/>4 agent"] -- "peering A-C" --- C["Project C<br/>server Máy 4 + agent Máy 5"]
    B["Project B - PP<br/>4 agent"] -- "peering B-C" --- C
    A -- "peering A-B<br/>chỉ thêm khi làm k3s" --- B
    style C fill:#1F618D,stroke:#154360,color:#ffffff
    style A fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style B fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

| Điểm | Nội dung |
|---|---|
| Peering | Đủ ba cặp A-B, A-C, B-C vì peering không bắc cầu mà node nào cũng phải gọi được node khác |
| Đánh đổi | Peering A-B bỏ tính chất "A và B chỉ gặp nhau qua Kafka và Gateway"; bù bằng firewall A-B chỉ mở port của k3s (trong 6443, 10250, 8472 của tài liệu nguồn, cặp A-B không cần 6443 vì server nằm ở C) |
| Phương án lùi | Quay về Compose trên cùng 10 VM; phần bắt buộc không đổi |
| Không chọn | k3s xuyên cloud của phương án B (Tailscale, experimental) - hồ sơ ở [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/02-option-b-aws-gcp\|Option B]] |

## 4. Demo failover trong Kubernetes

Kubernetes tự khởi động lại container bị kill sau vài giây nên khó thấy circuit breaker. Vì vậy demo bằng một trong hai cách:

```mermaid
flowchart LR
    A["Scale instance chính về 0"] --> C["Gateway mở mạch,<br/>chuyển sang instance dự phòng"]
    B["kubectl cordon + drain Máy 1"] --> C
    C --> D["uncordon / scale lại<br/>→ mạch đóng, traffic quay về"]
    style C fill:#1F618D,stroke:#154360,color:#ffffff
    style D fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

Vì đã ghim bằng `nodeSelector`, pod bị drain khỏi Máy 1 sẽ ở trạng thái Pending thay vì chạy sang máy khác, đúng với mục đích demo. Muốn scale riêng instance chính về 0 thì instance chính và instance dự phòng phải là **hai Deployment khác nhau**, không phải một Deployment 2 replica.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog|PLAN-M1-01 Sprint 1 Backlog (S1-04, S1-05)]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/08-risks-and-drills|Risks & Drills]]
- [[assignment-requirements/vi/01-common-requirements-vi#6. Deployment|Common Requirements §6]]
- [Strimzi glossary - StrimziPodSet](https://github.com/strimzi/strimzi-kafka-operator/blob/main/documentation/modules/glossary/s.adoc)
