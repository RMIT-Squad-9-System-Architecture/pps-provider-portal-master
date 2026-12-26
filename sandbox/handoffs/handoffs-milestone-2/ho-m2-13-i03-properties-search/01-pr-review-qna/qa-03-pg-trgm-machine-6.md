---
id: HO-M2-13
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I03
created: 2026-12-26
updated: 2026-12-26
---
# 💬 QA-03 - RC-01 của pps-deploy#26: pg_trgm trên Máy 6 là chuyện gì?

> [!abstract] TL;DR
> Search cần một phần mở rộng của PostgreSQL tên `pg_trgm`. Phải cài sẵn trên Máy 6, nhưng đoạn cài mới nằm trong **runbook**, chưa nằm trong **script** của repo. Bạn làm đúng runbook thì Search vẫn chạy; rủi ro là lần dựng máy sau bị quên.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-02-invalid-request-code|QA-02]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-04-one-scheduler-thread|QA-04]]

**PR:** [pps-deploy#26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26) · **Comment:** [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/04-pps-deploy-pr-26|RC-01]] · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-03-pg-trgm-machine-6.excalidraw]]

## 2. `pg_trgm` là gì?

Là phần mở rộng có sẵn của PostgreSQL, giúp tìm nhanh theo **một phần của tên**. Khách gõ "sun" thì ra "Sunrise Hotel". D05 §7 của M1 đã chọn cách này. Nó phải được **bật** trong từng database cần dùng: `search_vn` và `search_th`.

## 3. Vì sao Search không tự bật?

Máy 6 có hai loại tài khoản:

| Tài khoản | Ai dùng | Bật được `pg_trgm`? |
|---|---|---|
| Quản trị (superuser) | Script trên Máy 6 | Được |
| `search_vn_migration`, `search_th_migration` | Search, lúc khởi động | Không, vì bị giới hạn quyền cho an toàn |

## 4. Vậy PR thiếu gì?

- [Script `20-app-users.sh`](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/blob/93b73f6/machines/m6/init/20-app-users.sh) trong repo chưa có đoạn bật `pg_trgm`.
- Runbook bước 3 bảo Luong Chi Bach **tự sửa script ở máy mình** rồi chép lên Máy 6.
- Không PR nào chứa phần sửa đó, nên repo và Máy 6 sẽ khác nhau.

| Tình huống | Kết quả |
|---|---|
| Làm đúng runbook bước 3 | Search chạy. Bật một lần là ở lại trong database |
| Quên bước 3 | Search không khởi động |
| Sau này tạo lại database trống từ repo | Lại thiếu, lại phải nhớ sửa tay |

## 5. Đã thử thật

Chạy script của #26 trong container `postgres:17.12` tạm ở laptop, đúng phiên bản của Máy 6, xong đã xóa. Chưa chạy trên Máy 6.

| Thử | Kết quả |
|---|---|
| Tài khoản migration tự bật `pg_trgm` | `permission denied to create extension "pg_trgm"` |
| Thêm đoạn của runbook, chạy bằng tài khoản quản trị | Bật được |
| Tài khoản migration chạy lại lệnh của Search | Báo đã có, bỏ qua; tạo index được |

## 6. Cách sửa

| Ai | Việc |
|---|---|
| Tran Dinh Hai | Đưa đoạn ở runbook bước 3 vào cuối `20-app-users.sh` trong #26, bỏ câu "sửa tay" trong runbook, đóng TD-I03-08 |
| Luong Chi Bach | Sau khi merge #26 và **trước khi merge Search#5**: chép script lên Máy 6, chạy `scripts/create-db-users.sh m6` |

Bước thứ hai vẫn cần, vì database trên Máy 6 đã có sẵn: script chỉ tự chạy khi database còn trống.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06, bước 3]]
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/08-technical-debt|Nợ kỹ thuật I03, TD-I03-08]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 §7 Tìm kiếm]]
