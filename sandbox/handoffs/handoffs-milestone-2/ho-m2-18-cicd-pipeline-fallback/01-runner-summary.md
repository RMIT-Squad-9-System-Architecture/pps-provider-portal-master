---
id: HO-M2-18-01
tags: [handoffs, milestone-2, cicd, github-actions, self-hosted-runner, devops, pps]
aliases: [Tóm tắt runner Máy 3, Runner Summary]
created: 2026-12-24
updated: 2026-12-24
---
# 🏃 Tóm tắt runner Máy 3

> [!abstract] TL;DR
> CI và deploy của 13 repo PP chạy trên runner tự host `pp-m3-runner` ở Máy 3 từ 2026-12-23, vì org hết phút GitHub Actions. Luồng merge → GHCR → `pps-deploy` → máy giữ nguyên PLAN-M2-07; chỉ đổi chỗ chạy job. Sau hai sửa tốc độ, một lần merge mất khoảng 4 phút, ngang runner GitHub. Máy 3 là mặc định lâu dài (PQ-1806); runner GitHub là dự phòng, đổi bằng một biến repo.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-18-cicd-pipeline-fallback/00-index|HO-M2-18]]

## 1. Vì sao đổi

| | |
|---|---|
| Sự cố | 2026-12-23: org dùng 2.009 / 2.000 phút Actions tháng 12 (gói Free, dùng chung với CP). Mọi job báo lỗi thanh toán; merge vẫn bấm được nhưng không build, không deploy |
| Lựa chọn | Runner tự host không tính phút. Máy 3 (frontend) rảnh nhất: 1 lõi, còn khoảng 4 GB RAM, 17 GB đĩa (đo 2026-12-23) |
| Quyết định | PQ-1801 → PQ-1806, Luong Chi Bach chốt 2026-12-23: Máy 3, biến repo `PP_RUNNER`, 13 repo, giới hạn nhường frontend, runner group chỉ cho repo PP, giữ Máy 3 cả sau khi quota reset |

## 2. Đang chạy ở đâu

| Thành phần | Giá trị |
|---|---|
| Runner | `pp-m3-runner`, label `self-hosted, Linux, ARM64, pp-m3`, bản 2.339.1 |
| Group | `pp-runners` (group mặc định của org, tên cũ `Default`): chỉ 13 repo PP, không repo public |
| Trên Máy 3 | User `ghrunner` (nhóm `docker`), `/opt/actions-runner`, service systemd; `MemoryMax=3G`, `CPUWeight=20`, `IOWeight=20`; `JAVA_TOOL_OPTIONS=-XX:MaxRAMPercentage=20` |
| Chọn runner | Biến repo `PP_RUNNER` ở 13 repo; không có biến thì job chạy `ubuntu-latest` |
| Dọn đĩa | `/etc/cron.hourly/pp-runner-prune`; cảnh báo đĩa dùng monitor Datadog có sẵn (75% / 85%) |

## 3. Đổi gì trong repo

| Thay đổi | Repo | Lý do |
|---|---|---|
| `runs-on` đọc `PP_RUNNER` | 13 repo | Đổi runner không cần sửa code |
| QEMU chỉ chạy khi runner không phải ARM64 | Repo có build image | Máy 3 là ARM64, build thẳng |
| Khóa SSH deploy trong thư mục tạm của job | `pps-deploy` | Runner tự host giữ home giữa các job |
| ShellCheck chạy bằng container `v0.11.0` | `pps-deploy` | Máy 3 không cài ShellCheck; `stable` (v0.12) báo lỗi mới |
| Cache build ở Docker của Máy 3, không upload lên GitHub (D10) | 11 repo có build image | Upload cache chiếm 75% thời gian build |
| PR chỉ build image khi đổi `Dockerfile`, `pom.xml`, `package*.json` (D11) | 11 repo có build image | Giảm một nửa số job xếp hàng |
| Elasticsearch trong test giới hạn heap 512 MB | `pps-search-service` (chỉ test) | Không khởi động kịp trên 1 lõi |

## 4. Tốc độ

| | Runner GitHub (trước 2026-12-23) | Máy 3 lúc đầu | Máy 3 sau D10, D11 |
|---|---|---|---|
| PR (test + build thử) | khoảng 2 phút, song song | khoảng 8 phút | 82 s |
| Build và push sau merge | 166 s | 431 s | 131 s |
| Deploy một máy | 43 s | 65 s | 41 s |

Giới hạn còn lại: một runner, mỗi lúc một job. Nhiều merge cùng lúc thì xếp hàng (TD-1801).

## 5. Việc thường ngày

| Khi | Làm |
|---|---|
| Job đứng **Queued** lâu | Xem runner: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/02-command-cheatsheet#6b. Runner CI trên Máy 3 (PLAN-M2-18)\|Cheatsheet §6b]] |
| Máy 3 hỏng, cần CI ngay | Xóa `PP_RUNNER` ở các repo cần chạy ([[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/09-runbook-switch-runner\|Runbook]]); tốn phút GitHub |
| Ổ Máy 3 cảnh báo | Script dọn chạy mỗi giờ; chạy tay theo cheatsheet |
| Đăng ký runner mới (CP hoặc máy khác) | Runner cấp org rơi vào `pp-runners`, chỉ repo PP dùng được; runner CP nên đăng ký cấp repo |

## 6. Rủi ro còn lại

| TD | Nội dung |
|---|---|
| TD-1801 | Một runner: xếp hàng; Máy 3 hỏng thì mất CI trừ khi đổi về GitHub |
| TD-1802 | Runner ARM64 của GitHub còn *public preview* |
| TD-1803 | `ghrunner` ở nhóm `docker`, tương đương root trên Máy 3 |
| TD-1804 | Gói Free không có branch protection |

Chi tiết: [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/05-technical-debt|Technical Debt PLAN-M2-18]].

## 7. Ý cho report

- Sự cố thật và cách xử lý trong ngày: hết quota → runner tự host, không đổi luồng deploy.
- Trade-off: miễn phí và build ARM64 trực tiếp, đổi lại một máy gánh thêm CI và một điểm lỗi; giới hạn CPU, RAM để giữ frontend.
- Đo rồi mới tối ưu: log cho thấy 75% thời gian là upload cache, sửa đúng chỗ đó đưa tốc độ về ngang GitHub.
- Kiểm đầu cuối: deploy, thứ tự Máy 1 → Máy 2, rollback, runner tắt rồi bật (PLAN-M2-18 R6).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/01-problem-and-design|Vấn đề và thiết kế]]
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/04-plan-status-tracking|Plan Status Tracking]] (link từng run)
- [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment D15]]
