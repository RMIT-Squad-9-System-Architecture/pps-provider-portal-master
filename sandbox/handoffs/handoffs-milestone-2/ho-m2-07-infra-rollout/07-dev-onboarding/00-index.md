---
id: HO-M2-07-07
tags: [moc, handoffs, milestone-2, onboarding, developer-guide, devops, pps]
aliases: [Dev Onboarding M2, Manual onboarding dev, Developer Guide PP]
created: 2026-12-19
updated: 2026-12-19
---
# 🧑‍💻 HO-M2-07 07 - Manual onboarding cho dev (Sprint Planning kế tiếp)

> [!abstract] TL;DR
> Hạ tầng PP đã chạy xong (PLAN-M2-07, 2026-12-19). Bộ manual này để Luong Chi Bach hướng dẫn anh em dev ở buổi Sprint Planning kế tiếp, mỗi người tự setup trong khoảng một buổi:
> 1. cài laptop, clone repo, giữ secret ở `.local/` (Git ignore) của repo `pps-provider-portal-master`;
> 2. đọc log service trên Datadog;
> 3. xem database bằng pgAdmin qua tunnel;
> 4. đi một vòng code → PR → CI → merge → deploy;
> 5. vài quy tắc không được làm sai.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/00-index|HO-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| # | Note | Dev làm gì | Thời gian |
|---|---|---|---|
| 01 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/01-setup-laptop-and-secrets\|Laptop, repo, secret `.local/`]] | Cài công cụ, clone 11 repo, bật hook, tạo `.local/` | 45 phút (lần đầu build lâu hơn) |
| 02 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/02-datadog-logs\|Đọc log trên Datadog]] | Đăng nhập, lọc log service, Live Tail | 10 phút |
| 03 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/03-database-pgadmin\|Xem database bằng pgAdmin]] | Chạy script cài một lần. Mỗi lần xem: nhấp đúp **PPS DB tunnel** (chạy `db-tunnel.sh`, giữ cửa sổ mở) → mở pgAdmin → xem xong đóng tunnel | 15 phút |
| 04 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow\|Code → PR → CI → deploy]] | Đặt tên nhánh, đọc CI, biết merge là deploy | 15 phút |
| 05 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/05-rules-and-faq\|Quy tắc, địa chỉ, hỏi đáp]] | Đọc một lượt | 10 phút |

## 🗓️ Kịch bản buổi họp (khoảng 60 phút)

```mermaid
flowchart LR
    A["5' Bức tranh chung<br/>§ dưới"] --> B["20' Note 01<br/>mỗi người làm theo"]
    B --> C["10' Note 04<br/>demo một PR"]
    C --> D["10' Note 02<br/>mở Datadog chung"]
    D --> E["10' Note 03<br/>ai có SSH thì thử"]
    E --> F["5' Note 05<br/>quy tắc, hỏi đáp"]
    style B fill:#1F618D,stroke:#154360,color:#ffffff
```

Build image lần đầu mất vài phút một service: cho anh em chạy `docker compose build` ở nhà trước buổi họp nếu được.

## 🧭 Bức tranh chung (nói trong 5 phút)

| Câu hỏi                      | Trả lời ngắn                                                                                                 |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Code chạy ở đâu?             | Laptop: Docker Compose (`pps-deploy/local`). Server: 6 máy Oracle; một môi trường duy nhất chạy nhánh `main` |
| Đưa code lên server thế nào? | Merge PR vào `main` → CI build image → **tự deploy**. Không ai SSH vào máy để sửa tay                        |
| Xem service chạy ra sao?     | Datadog: log, CPU, RAM, cảnh báo                                                                             |
| Xem dữ liệu?                 | pgAdmin trên laptop, user chỉ đọc, qua tunnel SSH                                                            |
| Secret ở đâu?                | Env pool (file Excel Luong Chi Bach chia sẻ) → chép vào `.local/` trên laptop. **Không bao giờ** lên git     |
| Địa chỉ                      | Web `https://app-pp.roomscanner.me`, API `https://api-pp.roomscanner.me`                                     |

## ✅ Việc Luong Chi Bach làm trước buổi họp

| # | Việc | Vì sao |
|---|---|---|
| 1 | Chia sẻ env pool `pps-env-pool-main.xlsx` (bản mới nhất ở máy Bach) và account pool cho từng dev, chỉ quyền xem | Dev lấy IP, mật khẩu chỉ đọc, tài khoản Datadog |
| 2 | Kiểm mỗi dev có quyền trong organization GitHub `RMIT-Squad-9-System-Architecture` | Repo private, không có quyền thì không clone được |
| 3 | Kiểm mỗi dev có tài khoản SSH ít nhất một máy PP. Hiện có: Máy 1 `bach`, `minh`; Máy 6 `bachluong`, `hai`, `minh` | Tunnel xem database cần SSH. Dev mới: nhờ Tran Dinh Hai (Máy 1, 2, 3) hoặc anh Ngọc (Máy 4, 5, 6) thêm user, nạp public key |
| 4 | Datadog: mời từng dev bằng **Invite** (role Read Only) thay vì dùng chung một login | Dùng chung mật khẩu thì không biết ai làm gì, đổi mật khẩu là cả team mất truy cập. Xem note 02 |
| 5 | Sửa email Datadog trong account pool: đang ghi `chibachluong@gmail.cpm` (có vẻ gõ nhầm `.com`) | Dev chép sai thì không đăng nhập được |

## 💡 Gợi ý thêm (Claude nhớ ra khi rà)

| Việc | Ở đâu |
|---|---|
| Dev làm feature đăng nhập, token: định dạng khóa JWK, ai giữ khóa nào | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/06-token-keys/00-index\|HO-M2-07 06]] |
| Dev thêm biến môi trường mới cho service: phải báo infra để thêm vào Compose, env pool, `ENV_M*` | Note 04 §5 |
| Dev thêm topic Kafka `pp.*`: thêm vào `topics.txt` trong cùng PR feature (S10 đã bỏ khỏi rollout, làm theo feature) | Note 04 §6 |
| Gửi mail thật: Resend gói Free 100 mail/ngày, ở local dùng Mailpit | Note 05 |
| Nợ đang chờ dev nhận: TD-07 PayPal Sandbox (dev escrow Booking), TD-08 trang `/privacy` (dev frontend) | [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt\|Technical Debt]] |
| Test đăng nhập, đăng xuất thật trên server (S11-7) chờ #166, #160, #168 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking\|Tracker]] |

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/00-index|DevOps registry]] (tên biến, ai giữ)
- [[technical-documents/devops/01-local-environment|Local Environment]]
- [[technical-documents/devops/03-database-access|Database Access]]
- [[technical-documents/git-flow/00-index|Git Flow]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/09-guide-s7-datadog|Guide S7 Datadog]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup|Thiết lập `.local/` (bản đầy đủ)]]
