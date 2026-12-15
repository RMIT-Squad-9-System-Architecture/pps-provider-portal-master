---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, cost, comparison, pps]
aliases: [VM Options Comparison, So sánh phương án hosting]
status: Đã chốt
created: 2026-11-24
updated: 2026-11-25
---
# ⚖️ So sánh phương án và chi phí

> [!abstract] Tóm tắt
> Hồ sơ so sánh bốn phương án: A (GCP), B (AWS + GCP), C (laptop + Tailscale/ngrok), D (Oracle Always Free). **A đã được chốt 2026-11-25**; B, C, D không chọn. Chi phí dưới đây chỉ còn tính cho A: chạy theo lịch thì tài khoản A, B còn khoảng 28 ngày đệm sau hạn nộp (chưa gồm ổ đĩa và IP); tài khoản C bị chặn bởi hạn 90 ngày trước khi hết credit.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/00-index|🏠 VM Options]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/02-option-b-aws-gcp|Option B]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity|Placement]]

> [!warning] Hạ tầng đã đổi sang Oracle (2026-12-13)
> So sánh dưới đây làm trước khi có tài khoản Oracle của CP; chi phí hiện tại là 0 USD (PQ-123). Xem [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|§10 Hạ tầng Oracle]].

## 1. Bốn phương án

| Tiêu chí | A - GCP ✅ | B - AWS + GCP | C - Laptop | D - Oracle Always Free |
|---|---|---|---|---|
| Nguồn | Tài liệu nguồn | Bản 23/11 của tài liệu nguồn (bản chốt 25/11 đã bỏ) | Forum D02 §4 | Sprint 1 Planning, Action #2 |
| Tài khoản / máy | 3 GCP | 1 AWS + 2 GCP | Ít nhất 8 laptop/PC của squad (chưa rõ có đủ) | Nhiều tài khoản Oracle |
| Đủ DEP-U01 → U05 | ✅ | ✅ | ✅ về mặt chữ (PC vật lý được tính là máy) | Khó: hạn mức Arm bị báo cáo giảm còn 2 OCPU / 12 GB mỗi tài khoản, nguồn mâu thuẫn, cần kiểm tra lại |
| Chỗ dư để nâng máy | 4 vCPU ở C | 0 | Tùy laptop | Không |
| Sẵn sàng 24/7 tới phỏng vấn | ✅ | ✅ | ❌ | Máy rảnh có thể bị thu hồi |
| Mạng RMIT | HTTPS 443 bình thường, vẫn phải thử (T12) | Như A | ngrok có thể không chạy trong RMIT (Forum D02) | Như A |
| Kubernetes | Một cloud, peering đủ ba cặp | Xuyên cloud, Tailscale experimental | Khó | Arm, image phải build multi-arch |
| Chi phí tiền thật | $0 nếu không nâng cấp tài khoản | $0 | $0 | $0 |
| **Kết quả** | **Chốt 2026-11-25** | Không chọn | Không chọn; có giữ làm cứu hộ không → PQ-116 | Không chọn |

Nguồn cho D: [Oracle Always Free Resources](https://docs.oracle.com/en-us/iaas/Content/FreeTier/resourceref.htm), [InfoQ về giảm hạn mức](https://infoq.com/news/2026/07/oracle-cloud-free-tier-limits/) - hai nguồn chưa khớp, không dùng làm căn cứ.

Điểm dưới đây là **đánh giá nháp** của plan (thang 1-5, cao là tốt), lưu làm hồ sơ:

```chart
type: radar
labels: [Đáp ứng Ultimo, Chỗ dư tài nguyên, Ít phức tạp, Sẵn sàng 24/7, Dễ làm Kubernetes, Ít phụ thuộc người có thẻ]
series:
  - title: "A GCP (đã chốt)"
    data: [5, 4, 4, 5, 4, 2]
  - title: B AWS + GCP
    data: [5, 2, 3, 4, 2, 3]
  - title: C Laptop
    data: [3, 3, 2, 1, 1, 5]
  - title: D Oracle
    data: [2, 1, 2, 3, 2, 2]
width: 60%
beginAtZero: true
```

## 2. Chi phí tính lại

Đơn giá theo tài liệu nguồn (e2-standard-2 $0.0827, e2-medium $0.0404, e2-small ~$0.02 mỗi giờ), **chưa gồm** ổ đĩa và IP. "Đệm sau 13/01" = số ngày chạy 24/7 thêm tới khi hết $300 **hoặc** hết hạn 90 ngày (05/03/2027 nếu đăng ký 05/12, tức tối đa 51 ngày), lấy mốc đến trước.

| Tài khoản | $/giờ | Theo lịch 426 h | 24/7 700 h | Mỗi tuần 24/7 thêm | Đệm sau 13/01 (theo lịch / 24/7) |
|---|---|---|---|---|---|
| A, B | 0.268 | $114 | $188 | $45 | 28 ngày / 17 ngày |
| C (Máy 4 e2-standard-2) | 0.123 | $52 | $86 | $21 | 51 ngày / 51 ngày (hết hạn trước khi hết credit) |
| C (Máy 4 e2-standard-4, nếu làm k3s) | 0.206 | $88 | $144 | $35 | 42 ngày / 31 ngày |

```chart
type: bar
labels: ["A hoặc B", "C", "C + Máy 4 nâng cấp"]
series:
  - title: "Theo lịch 426 h ($)"
    data: [114, 52, 88]
  - title: "24/7 700 h ($)"
    data: [188, 86, 144]
width: 75%
beginAtZero: true
```

- Tài liệu nguồn làm tròn $187; tính lại là $188. Giá e2-medium là **trung bình các region**, không phải Singapore; đối chiếu bảng giá chính thức ở GĐ1. Dòng e2-standard-4 ước tính gấp đôi e2-standard-2.
- 426 giờ = 186 giờ (06/01 00:00 → 13/01 18:00) + 240 giờ làm việc trước đó. Con số 240 giờ là **giả định của plan** (tài liệu nguồn không ghi số giờ), theo dõi thực tế từ GĐ1.
- **Lịch phỏng vấn chưa công bố** (PQ-102): cột đệm dành cho việc này. Phỏng vấn muộn hơn khoảng 10/02 (sớm hơn khi tính cả ổ đĩa và IP) thì A và B phải quay lại bật/tắt theo lịch.
- IP ngoài: $0.005/giờ mỗi IP trên VM thường ([VPC pricing](https://cloud.google.com/vpc/pricing-announce-external-ips)) → 4 máy x 700 giờ ≈ $14 mỗi tài khoản. Giá ổ đĩa Singapore chưa kiểm chứng, đo ở GĐ1.

## 3. Khuyến nghị và kết quả

| # | Nội dung | Lý do | Trạng thái |
|---|---|---|---|
| 1 | **A** là phương án triển khai | Một cloud, một cách vận hành; C dư 4 vCPU; peering đủ cho k3s | ✅ Chốt 2026-11-25 |
| 2 | B không triển khai | GCP đầy 8/8 vCPU, thêm một nền tảng, k3s xuyên cloud experimental; bản chốt của tài liệu nguồn không còn B | ⚫ Không chọn |
| 3 | D không triển khai | Hạn mức không chắc chắn, Arm khác x86, máy rảnh có thể bị thu hồi | ⚫ Không chọn |
| 4 | Cách lùi khi A không khả thi hoặc mất một tài khoản sát demo | C dư 4 vCPU không chứa nổi 8 vCPU của A hay B (DR-20) | ❓ PQ-116 |

Quyết định được ghi ở [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Deployment Hosting Rationale]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/01-option-a-gcp|Option A]] · [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/02-option-b-aws-gcp|Option B]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
- [[meeting-minutes/sprint-1-22-11-2026/01-2026-11-22-sprint-planning|Sprint 1 Planning]]
