---
id: HO-M2-01-07
tags: [moc, handoffs, milestone-2, dns, cloudflare, devops, pps]
aliases: [DNS Cloudflare Migration, Chuyển DNS sang Cloudflare]
created: 2026-12-18
updated: 2026-12-18
---
# 🌐 HO-M2-01 07 - Chuyển DNS `roomscanner.me` sang Cloudflare - Mục lục

> [!abstract] Phạm vi
> Ghi lại từ đầu đến cuối, ở mức high level, việc chuyển **nơi giữ DNS** của `roomscanner.me` từ Namecheap BasicDNS sang Cloudflare gói Free ngày 2026-12-18 (PQ-819 cách A, PLAN-M2-07 S9-2). Mục đích: gắn tên miền riêng cho kho ảnh R2. Dùng để làm report và cho người sau hiểu vì sao DNS nằm ở Cloudflare dù domain mua ở Namecheap.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/07-dns-cloudflare-migration/01-overview\|Tổng quan và lý do]] | Khái niệm (nơi đăng ký, nơi giữ DNS, nameserver, DNS only), vì sao phải chuyển, ba cách đã cân nhắc, trước và sau |
| 02 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/07-dns-cloudflare-migration/02-migration-log\|Nhật ký thực hiện]] | Các bước đã làm ngày 2026-12-18, điểm vướng, cách kiểm, trạng thái |
| 03 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/07-dns-cloudflare-migration/03-risks-rollback-report\|Rủi ro, quay lui, ý cho report]] | Rủi ro và cách tránh, cách quay về Namecheap, quy tắc mới, các ý dùng trong report |

## 🧭 Thứ tự đọc

```mermaid
flowchart LR
    O["01 Tổng quan<br/>vì sao chuyển"] --> L["02 Nhật ký<br/>đã làm gì"] --> R["03 Rủi ro, quay lui<br/>ý cho report"]
    style O fill:#1F618D,stroke:#154360,color:#ffffff
    style L fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style R fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/02-domain-strategy|Domain Strategy]] (tài liệu tham chiếu chính về tên miền)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/11-guide-s9-r2-images|PLAN-M2-07 Guide S9 kho ảnh R2]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/08-guide-s0b-domain-dns|PLAN-M2-07 Guide S0b DNS (lần dựng đầu ở Namecheap)]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/02-closed-history|PQ-819 (đã chốt)]]
