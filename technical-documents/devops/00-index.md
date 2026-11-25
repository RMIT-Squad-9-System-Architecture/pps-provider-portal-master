---
tags: [moc, technical-documents, devops, pps]
aliases: [DevOps and Deployment Configuration]
---
# DevOps — Mục lục

> [!abstract] Phạm vi
> Nơi lưu quy trình build/deploy và registry các biến kiểm soát triển khai. Chỉ ghi biến đã xác định từ thiết kế hoặc cấu hình thực tế; không bịa tên/giá trị và không lưu secrets.

**Điều hướng:** ⬆ [[technical-documents/00-index|Technical Documents]]

## 📚 Danh sách

Chưa có quy trình deploy nào được xác nhận. Registry bên dưới mới có biến của kho ảnh Cloudflare R2 (đề xuất).

| # | Tài liệu | Nội dung |
|---|---|---|

## 📋 Deploy variable registry

Trước lần deploy đầu tiên, khai báo từng biến bằng các trường sau:

| Variable | Purpose | Environment/scope | Required | Source/owner | Value constraints/default | Secret? | Change impact |
|---|---|---|---|---|---|---|---|
| `R2_ENDPOINT` | Endpoint S3 API của Cloudflare R2 | Catalogue Service, Account Service; mọi môi trường | Bắt buộc | Tài khoản Cloudflare của team | `https://<account-id>.r2.cloudflarestorage.com`; đổi sang S3/MinIO chỉ cần đổi biến này | Không | Đổi nhà cung cấp kho ảnh |
| `R2_ROOM_IMAGES_BUCKET` | Bucket ảnh phòng, chỉ Catalogue ghi | Catalogue Service | Bắt buộc | Catalogue owner | Mặc định `pp-room-images`; dev dùng `pp-room-images-dev` | Không | Mất liên kết ảnh cũ nếu đổi mà không chép object |
| `R2_PROVIDER_LOGOS_BUCKET` | Bucket logo provider, chỉ Account ghi | Account Service | Bắt buộc | Account owner | Mặc định `pp-provider-logos`; dev dùng `pp-provider-logos-dev` | Không | Như trên |
| `R2_CATALOGUE_ACCESS_KEY_ID` / `R2_CATALOGUE_SECRET_ACCESS_KEY` | Credential R2 của Catalogue, chỉ có quyền trên bucket ảnh phòng | Catalogue Service | Bắt buộc | Cloudflare dashboard (API token theo bucket) | Không dùng chung với service khác (BE-U03) | **Có** | Xoay khóa cần redeploy Catalogue |
| `R2_ACCOUNT_ACCESS_KEY_ID` / `R2_ACCOUNT_SECRET_ACCESS_KEY` | Credential R2 của Account, chỉ có quyền trên bucket logo | Account Service | Bắt buộc | Cloudflare dashboard (API token theo bucket) | Không dùng chung với service khác | **Có** | Xoay khóa cần redeploy Account |
| `R2_ROOM_IMAGES_PUBLIC_URL` / `R2_PROVIDER_LOGOS_PUBLIC_URL` | Base URL công khai của hai bucket; URL ảnh trả cho FE và CP = base URL + object key | Catalogue Service / Account Service | Bắt buộc | Cloudflare dashboard (bật public access hoặc custom domain cho bucket) | `https://<domain>`, không có dấu `/` cuối; dev dùng domain của bucket `-dev` | Không | Thay `R2_SIGNED_URL_TTL` (bỏ 2026-11-24 theo CP P1: URL không hết hạn để CP cache được). Đổi domain thì URL CP đã cache sẽ hỏng - giữ domain cũ hoạt động khi chuyển |

Các dòng trên đến từ thiết kế **đề xuất** [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|SD11]] (2026-11-24), chưa có cấu hình thực tế; chốt lại khi team duyệt D03 và tạo tài khoản R2 ở M2. Không thêm dòng nếu biến chưa được xác nhận từ thiết kế hoặc cấu hình thực tế.

## 🔐 Quy tắc secrets

- Chỉ ghi tên secret, mục đích, nguồn quản lý và cách cấp quyền; không ghi giá trị thật.
- Giá trị nhạy cảm phải nằm trong secret manager hoặc cơ chế bảo vệ của nền tảng deploy.
- Không commit `.env` chứa credentials; chỉ tạo ví dụ cấu hình khi có yêu cầu và không dùng secret thật.

## 🔗 Liên kết kiến thức
- [[technical-documents/00-index|Technical Documents]]
- [[design-rationales/00-index|Design Rationales]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]] - lộ trình deploy GĐ0 → GĐ7; khai báo biến ở đây trước GĐ3
- [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Deployment Hosting Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Service Decomposition]]