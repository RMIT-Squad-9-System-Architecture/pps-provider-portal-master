---
id: HO-M2-01-06
tags: [moc, handoffs, milestone-2, deployment, devops, runbook, pps]
aliases: [Team Runbooks M2, Việc hạ tầng theo người]
created: 2026-12-15
updated: 2026-12-15
---
# 🧰 HO-M2-01 06 - Runbook hạ tầng M2 theo người - Mục lục

> [!abstract] Phạm vi
> Context hạ tầng M2 chung cho cả team PP và việc còn lại của từng người, viết để người mới hoặc session agent mới đọc là làm được. Mỗi người một folder. Chỗ nào chưa chốt ghi **TBD** kèm người chốt. Không có IP, khóa hay mật khẩu: lấy ở env pool hoặc `tailscale status`.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/05-machine-access-guide|05 Tra cứu máy]]

> [!warning] Quy tắc khi sửa folder này
> - Không ghi IP public, IP Tailscale, khóa, auth key, mật khẩu vào repo (repo sẽ public, TW-E02).
> - Việc xong: đổi trạng thái trong bảng, ghi ngày; không xóa dòng.
> - Chốt một mục TBD: thay chữ TBD bằng giá trị, ghi ai chốt và ngày.

## 📚 Danh sách

| # | Tài liệu | Nội dung |
|---|---|---|
| 01 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/01-common-context\|Context chung]] | Hạ tầng M2 trong một trang: 10 máy, mạng, quy tắc deploy, quy ước trên máy, env pool, ai làm gì, danh sách TBD |
| 02 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/02-command-cheatsheet\|Cheatsheet lệnh]] | SSH, Docker, Tailscale copy-paste; chỉ dùng alias `m1` → `m6`, không có IP |
| 03 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup\|Setup secret cục bộ]] | Giữ IP, secret trong `.local/` (gitignore), `Include` vào `~/.ssh/config`, bật hook pre-commit. **Người mới làm bước này trước** |
| bach | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/00-index\|Luong Chi Bach]] | CI/CD, dựng Máy 6 PP, dựng phần chung Máy 4, ký chứng chỉ bằng CA nội bộ |
| minh | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/minh/00-index\|Tran Nhat Minh]] | Máy 5 dùng chung: Shared PMS |
| hai | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/hai/00-index\|Tran Dinh Hai]] | Tailnet, 4 VM tài khoản PP, Console, chi phí |

## 🧭 Thứ tự đọc

```mermaid
flowchart LR
    C["01 Context chung"] --> L["03 Setup .local/<br/>+ 02 Cheatsheet"]
    L --> B["bach/<br/>CI/CD, Máy 6, Máy 4"]
    L --> M["minh/<br/>Máy 5 PMS"]
    L --> H["hai/<br/>tailnet, Console, chi phí"]
    B -. "chứng chỉ TLS<br/>(CA nội bộ)" .-> M
    style C fill:#1F618D,stroke:#154360,color:#ffffff
    style B fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style M fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style H fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff|HO-M2-01 Oracle Infrastructure Handoff]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/05-machine-access-guide|05 Tra cứu máy và cách truy cập]]
- [[technical-documents/devops/00-index|DevOps registry]]
