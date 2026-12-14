---
id: HO-M2-01-06-BACH-04
tags: [handoffs, milestone-2, tls, pki, runbook, pps]
aliases: [CA nội bộ PP runbook]
created: 2026-12-15
updated: 2026-12-15
---
# 🔐 CA nội bộ PP: ký chứng chỉ cho máy (Luong Chi Bach)

> [!abstract] TL;DR
> CA nội bộ PP ký chứng chỉ TLS cho Máy 6 (PostgreSQL `verify-full`, Redis, Elasticsearch) và Máy 4 (Kafka `SASL_SSL`). Chứng chỉ CA (công khai) ở env pool `PP_INTERNAL_CA_CERT`. **Khóa CA không ở repo**: Tran Dinh Hai giao riêng cho Luong Chi Bach ngày 2026-12-15.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/00-index|bach/]] · ← [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/03-machine-4-shared|03 Máy 4]]

## 1. Thông tin CA

| Mục | Giá trị |
|---|---|
| Subject | `CN=PP Internal CA, OU=Provider Portal, O=RoomScanner Squad 9` |
| Thuật toán | EC P-256 |
| Hết hạn | 2028-01-18 |
| Chứng chỉ CA | Env pool `PP_INTERNAL_CA_CERT`; CP cũng dùng để tin Kafka |
| Khóa CA | Chỉ người giữ (Luong Chi Bach từ 2026-12-15) |

## 2. Quy tắc giữ khóa

- Lưu khóa trong file chỉ chủ đọc được trên máy cá nhân, xóa tin nhắn đã nhận.
- Không copy khóa lên VM, không đưa vào repo, GitHub Secrets hay env pool. Ký trên máy cá nhân, chỉ copy chứng chỉ đã ký lên VM.
- Lộ khóa: tạo CA mới, ký lại mọi chứng chỉ, thay `PP_INTERNAL_CA_CERT`, báo CP.

## 3. Ký chứng chỉ cho một máy

SAN phải có IP Tailscale của máy, vì service kết nối bằng IP.

```bash
openssl req -new -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes \
  -keyout <máy>.key -out <máy>.csr -subj "/CN=<máy>"
openssl x509 -req -in <máy>.csr -CA pp-internal-ca.crt -CAkey pp-internal-ca.key \
  -CAcreateserial -days 400 -sha256 -out <máy>.crt \
  -extfile <(printf "subjectAltName=IP:<IP Tailscale>,DNS:<máy>\nextendedKeyUsage=serverAuth")
openssl verify -CAfile pp-internal-ca.crt <máy>.crt   # phải ra OK
```

| Máy | SAN cần có |
|---|---|
| `pp-m6-db` | IP Tailscale Máy 6, `DNS:pp-m6-db` |
| `shared-m4-gateway` | IP Tailscale Máy 4, `DNS:kafka.roomscanner.me`, IP public nếu client nối từ ngoài |
| Máy 1, 2 PP (nếu service bật TLS nội bộ) | **TBD** |

## 🔗 Liên kết kiến thức
- [[design-rationales/architecture-design-rationales/11-deployment-view-rationale|Rationale 11 (D15 V5: TLS của PP)]]
- [[technical-documents/devops/00-index|DevOps registry (`PP_INTERNAL_CA_CERT`, `PP_TLS_*`)]]
