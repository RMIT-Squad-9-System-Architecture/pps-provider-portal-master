---
id: HO-M2-02-06
tags: [handoffs, milestone-2, security, jwe, jwt, gateway, devops, pps]
aliases: [Token keys, Khóa access token]
created: 2026-12-19
updated: 2026-12-19
---
# 🗝️ HO-M2-02 06 - Khóa access token, secret Gateway

> [!abstract] TL;DR
> PLAN-M2-07 S11 Bước 3, 4 (S11-2, S11-4). Trước 2026-12-19 không môi trường nào có khóa token. [pps-deploy#22](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/22) thêm `scripts/gen-app-keys.sh` và truyền khóa vào Compose. **Định dạng mới chọn: JWK JSON một dòng**; dev làm feature token đọc theo định dạng này.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-02-infra-rollout/00-index|HO-M2-02]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-02-infra-rollout/05-redis-revocation-users/00-index|05 User Redis thu hồi token]]

## 1. Cho dev làm feature token

| Biến | Định dạng | Đọc bằng (Nimbus) |
|---|---|---|
| `JWE_ENC_KEYS` | `{"keys":[{"kty":"oct","kid":"enc-<ngày>","use":"enc","alg":"dir","enc":"A256GCM","k":"…"}]}` | `JWKSet.parse(v).getKeyByKeyId(kid)` → `OctetSequenceKey`, `DirectEncrypter`, `DirectDecrypter` |
| `JWE_ACTIVE_KID` | `enc-<ngày>` | `kid` Account dùng khi mã hóa |
| `JWT_SIGNING_PRIVATE_KEY` | JWK EC P-256 có `d`, `kid: sig-<ngày>` | `ECKey.parse(v)`, `ECDSASigner` (chỉ Account) |
| `JWT_VERIFY_PUBLIC_KEYS` | JWK Set công khai | `JWKSet.parse(v)`, chọn theo `kid` của JWT, `ECDSAVerifier` |
| `GATEWAY_SERVICE_SECRET_CATALOGUE`, `_BOOKING` | 48 ký tự | Gateway gửi trong `X-Gateway-Auth` trên route partner; service so sánh thời gian cố định |
| `PARTNER_CP_KEY_HASHES` (chỉ Gateway) | SHA-256 hex chữ thường của partner key CP; tối đa hai, cách dấu phẩy | Gateway băm key CP gửi lên, so với từng hash bằng `MessageDigest.isEqual`; sai `401`, đúng key sai endpoint `403` (SDD 01 §2) |

Luôn chọn khóa theo `kid` trong header, không lấy khóa đầu danh sách: khi xoay, danh sách có hai khóa.

## 2. Ai có gì

| Service | Biến |
|---|---|
| Account (Máy 1, 2) | 4 biến khóa |
| Gateway (Máy 4) | `JWE_ENC_KEYS`, `JWT_VERIFY_PUBLIC_KEYS`, hai `GATEWAY_SERVICE_SECRET_*` |
| Catalogue, Booking | `JWE_ENC_KEYS`, `JWT_VERIFY_PUBLIC_KEYS`, secret Gateway của mình |
| Search (CL-04), Rating, PMS Integration | `JWE_ENC_KEYS`, `JWT_VERIFY_PUBLIC_KEYS` |

## 3. Cách làm, kiểm (2026-12-19)

1. Kiểm bằng Nimbus 10.3 (bản Account dùng): đọc khóa, ký ES256, mã hóa `dir`/`A256GCM`, giải mã, kiểm chữ ký bằng JWK Set công khai. Bản script đầu ghi sai `d` (chữ ký không hợp lệ) do lọc mất dòng hex của OpenSSL; sửa, thay khóa trước khi mở PR. Khóa thật và 5 lần sinh thử đều OK.
2. `docker compose config` với `.env` đã dựng: JSON tới từng service nguyên vẹn.
3. Sau merge: `ENV_M1`, `ENV_M2`, `ENV_M4`; deploy lại Account, Gateway cùng tag. Trong container: Account đủ 4 biến; Gateway không có `JWT_SIGNING_PRIVATE_KEY`, `JWE_ACTIVE_KID`. Service khác nhận ở lần deploy tới.
4. Env pool dòng 123 → 126, 130, 131: `Đã nhập GitHub`.

## 4. Còn lại

- Partner key (S11-5, pps-deploy#23): PP tự sinh `PARTNER_CP_KEY`, đã gửi Lam 2026-12-19; key gốc chỉ ở env pool dòng 184 và `.secrets/app-keys.env`, Gateway chỉ giữ hash. Code Gateway chưa kiểm key.
- Xoay khóa đang sửa tay JWK Set; thêm `--rotate` cho `gen-app-keys.sh` khi cần.

## 🔗 Liên kết kiến thức
- [[technical-documents/sdd/01-edge-security-resilience|SDD 01]] §2, §5
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/14-guide-s11-secrets|Guide S11]] Bước 3, 4
