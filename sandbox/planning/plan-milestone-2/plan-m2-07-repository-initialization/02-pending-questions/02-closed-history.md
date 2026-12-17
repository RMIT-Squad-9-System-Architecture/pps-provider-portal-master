---
id: PLAN-M2-07
tags: [planning, milestone-2, pending-questions, pps]
aliases: [PLAN-M2-07 Closed History]
---
# ✅ PLAN-M2-07 - Đã chốt

> [!abstract] TL;DR
> 5 câu chốt ngày 2026-12-12 bởi người dùng (PQ-804 chốt cùng ngày rồi mở lại, xem Open Questions). Cùng lúc người dùng yêu cầu thêm OpenFeign khi init backend và giao Claude init frontend theo system-branding.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/00-index|Pending Questions]]

| Mã | Câu hỏi | Kết quả | Ai chốt, ngày |
|---|---|---|---|
| PQ-818 | Mã Shared PMS để trong thư mục `pms-service/` của `pms-master` (vault tài liệu chung, **public**) hay tách repo riêng? | ✅ **Tách repo private [`pms-service`](https://github.com/RMIT-Squad-9-System-Architecture/pms-service)**, giữ lịch sử commit; `pms-master` chỉ còn tài liệu và clone code vào `codebase/pms-service` (đã Git ignore, đúng AGENTS §2 của `pms-master`), cùng mô hình vault PP. Lý do: code không public sớm hơn 24 giờ trước khi nộp (TW-E02), CI và quyền tách khỏi tài liệu, tách lúc code mới là skeleton. Image GHCR, tag `pms-v*`, `pps-deploy` (payload `repo=pms-service`) giữ nguyên; Máy 5 không phải deploy lại. Không mời collaborator: 9 outside collaborator của `pms-master` (squad đối tác) chưa vào được repo mới. Thay phần vị trí của PQ-813. Kiểm 2026-12-17: tag `pms-v0.1.1` đẩy từ repo mới → publish, deploy tự động, `pms-1`, `pms-2` trả `0.1.1`; package GHCR `pms-service` phải cấp thêm quyền Actions (Write) cho repo mới; `pms-master` #18 xóa code cũ, secret dispatch ở `pms-master` đã gỡ | Luong Chi Bach, 2026-12-17 (theo đề xuất của Claude) |
| PQ-817 | Chỉ một môi trường (PQ-122) thì còn cần nhánh `develop`? | ✅ **Bỏ `develop`, chỉ còn `main`**: nhánh ngắn `feature/*`, `fix/*` từ `main`, PR vào `main`, tác giả merge sau 1 review và CI xanh (R2); merge là deploy. Không `hotfix/*`, không back-merge; bỏ quy ước chỉ SA merge `main`. Việc kèm: PR `develop` → `main` 11 repo, đổi nhánh mặc định, xóa `develop` (S1-13, S1-14), `ci.yml` theo `main` (S1-03), báo squad (S1-15). Thay quyết định hai nhánh của Sprint 3 Planning 09/12. Sửa cùng đợt: Git Flow 00 → 04, Rationale 16, DevOps registry, Local Environment, Thiết kế CI/CD §1, Guide S4, Branch Protection, Init summary | Luong Chi Bach, 2026-12-15 |
| PQ-815 | Team xem bảng dữ liệu DB ở đâu? Có dựng pgAdmin web không? | ✅ **App desktop trên laptop** (pgAdmin 4 cho PostgreSQL, Redis Insight, `curl` cho ES) qua **đường hầm SSH Máy 6**, user **chỉ đọc** `pp_readonly`. **Không** dựng pgAdmin web, Kibana trên VM: tốn RAM Máy 6 (máy chật nhất), thêm cửa đăng nhập giữ mật khẩu 15 database, thêm việc vận hành, không thêm tính năng so với bản desktop. Làm ở bước S8 | Luong Chi Bach, 2026-12-15 |
| PQ-816 | Máy 4: CP đã dựng bản tạm giữ 80, 443 (Caddy), 9093 (Kafka), 8762 (Eureka CP), cấu hình ở `/home/lam`, không có repo. PP dùng luôn hay dựng riêng? | ✅ (1) **Kafka: PP dựng Kafka chung theo Final Plan** (cập nhật 2026-12-15: Lam cho biết bản `cp-kafka-tmp` chỉ để CP thử deploy, đề nghị PP dựng lại rồi cấp access cho CP). Lấy cấu hình Lam làm mẫu (KRaft, `SASL_SSL` SCRAM-SHA-512, healthcheck), đổi sang CA nội bộ PP; **1 user chung `pp`** cho 7 service PP, user CP theo danh sách Lam gửi; chạy thử cổng phụ **9094**, giờ hẹn CP chuyển sang Kafka mới và tắt bản tạm, Kafka PP về **9093**. (2) **443 cách B theo Final Plan:** Edge chung (PP) giữ 443 chia SNI, chuyển nguyên luồng; Caddy CP lùi `:443` → `:9443`, giữ cổng 80 và chứng chỉ `api-cp`; đổi vào giờ hẹn, gián đoạn `api-cp` khoảng 1 đến 2 phút, lỗi thì Caddy CP về 443. (3) **Eureka PP cổng 8771, 8772** trên Máy 4. Phần cần CP làm theo dõi ở tracker S3-0 | Luong Chi Bach, 2026-12-15 (CP xác nhận ở S3-0) |
| PQ-814 | Datadog đợt này thu gì, cài thế nào? | ✅ Agent container trên M1 → M6, chỉ số đo máy, container, `http_check` 3 tên miền; **bật log container của service PP** (người dùng bổ sung: xem được `System.out.println` để debug); tắt APM, process, NPM; Máy 4, 5 chỉ thu container PP và phần chung, báo CP trước khi cài; `mem_limit 320m` (tăng từ 256m vì có log). Gói: hết trial dùng ưu đãi sinh viên nếu có; gói không có log thì tắt log, xem bằng `docker logs`; không trả tiền khi chưa thống nhất | Luong Chi Bach, 2026-12-15 (đề xuất của Claude, người dùng bổ sung log) |
| PQ-812 | Mở cổng 443 Máy 5 cho ai trong đợt skeleton PMS? | ✅ **Mọi IP** khi chỉ có skeleton (không dữ liệu, chỉ `status`, `health`, OpenAPI); khi có dữ liệu thật giới hạn theo IP squad đối tác (T5, Tran Nhat Minh). Mở cổng cần người dùng đồng ý và anh Ngọc làm (AGENTS §3f.5) | Luong Chi Bach, 2026-12-15 (theo đề xuất của Claude) |
| PQ-813 | Skeleton Shared PMS đặt ở đâu, stack nào, deploy theo gì? | ✅ Thư mục `pms-service/` ở gốc `pms-master` (vị trí thay bởi PQ-818 2026-12-17: repo riêng `pms-service`); Boot 4.2.0, Java 21, `com.roomscanner.pms`, port 9000, không Eureka, Feign, DB; deploy khi đẩy tag `pms-v*` (R6). Chi tiết: Rollout 01 §7 | Luong Chi Bach, 2026-12-15 (theo đề xuất của Claude) |
| PQ-807 | Gateway PP, Eureka PP trên Máy 4 deploy bằng CI hay tay? (T1) | ✅ **CI**: tạo user `deploy` trên Máy 4 như C1, thêm `DEPLOY_SSH_HOST_M4`, `ENV_M4`. Rủi ro đã biết: nhóm `docker` trên máy chung có quyền ngang root, báo CP | Luong Chi Bach, 2026-12-15 (theo đề xuất của Claude) |
| PQ-808 | Health check khi deploy dùng gì? (T2) | ✅ Healthcheck sẵn trong Dockerfile (`/actuator/health` = `UP`, frontend `/`); `remote-deploy.sh` chờ `healthy` tối đa 240 giây | Luong Chi Bach, 2026-12-15 (theo đề xuất của Claude) |
| PQ-809 | Chứng chỉ HTTPS cho `app-pp`, `api-pp`, `pms`? (W5, T4) | ✅ **Caddy** tự lấy Let's Encrypt: Máy 3 qua HTTP-01, Máy 4 qua TLS-ALPN-01 sau Edge Proxy chia SNI, Máy 5 tương tự; Edge gửi IP người dùng bằng PROXY protocol cho Caddy PP. Không cần TXT DNS hay token Cloudflare | Luong Chi Bach, 2026-12-15 (theo đề xuất của Claude) |
| PQ-810 | Token cho GHCR và dispatch | ✅ VM kéo image bằng classic PAT chỉ `read:packages`; repo service báo `pps-deploy` bằng fine-grained PAT chỉ repo `pps-deploy`, Contents read/write. Cả hai của Luong Chi Bach, hết hạn 2027-02-28 | Luong Chi Bach, 2026-12-15 (theo đề xuất của Claude) |
| PQ-811 | Bỏ profile `dev` vì chỉ một môi trường (PQ-122)? | ✅ **Bỏ** `application-dev.yaml` ở 9 repo khi merge `chore/split-config-profiles`; sửa Rationale 16 và tài liệu git flow (`develop` → `dev`) cùng đợt | Luong Chi Bach, 2026-12-15 (theo đề xuất của Claude) |
| PQ-801 | Maven group và gốc package | `com.roomscanner`; package `com.roomscanner.pps.<domain>`; PMS `com.roomscanner.pms` | Người dùng, 2026-12-12 |
| PQ-802 | Tên repo frontend | `pps-provider-client` | Người dùng, 2026-12-12 |
| PQ-803 | Gateway, Discovery trên Máy 4 (máy chung với CP): riêng hay chung với CP | **Mỗi team một Gateway và một Eureka riêng**, để bên nào thiết kế Discovery cũng dễ. PP giữ `pps-gateway-service`, `pps-discovery-service`. Thay phần Eureka chung của D15 V7, V9 và K76; CP tự cập nhật K76; tài liệu thiết kế PP sửa trong task deploy (plan §10) | Người dùng, 2026-12-12 |
| PQ-805 | Bản Spring Boot chung | Bản ổn định mới nhất mà Eureka, Gateway, OpenFeign, Resilience4J không bị xám trên Initializr; mọi repo cùng một bản | Người dùng, 2026-12-12 |
| PQ-806 | Font fallback có chữ Thái | **Noto Sans Thai**, stack `"Inter", "Noto Sans Thai", system-ui, sans-serif`; đã ghi vào [[documents/system-branding/01-roomscanner-design-guideline#4.1. Font chữ Thái (fallback)\|Guideline §4.1]] và AGENTS §3l | Người dùng, 2026-12-12 |

## Quyết định của người dùng ngày 2026-12-15 (không qua PQ)

| Quyết định | Nội dung | Tác động |
|---|---|---|
| Nơi viết kế hoạch deploy | Chi tiết thực thi (code, guide VM) viết ở PLAN-M2-07 `04-rollout/`; PLAN-M2-01 chỉ nhắc và link sang | AGENTS §3f, PLAN-M2-01 Roadmap §1 |
| Nhánh deploy | Chỉ một môi trường, CI tự deploy khi merge vào `main` | Rollout 01 §1 |
| Phạm vi | Làm phần PP, phần chung (Kafka, Edge Proxy Máy 4) và PMS (Máy 5); không động vào phần CP. Claude viết code, người dùng làm trên VM theo guide | Rollout 00 §1 |
| Rút gọn plan | Gộp Task 1 → 6 vào một note tóm tắt, xóa note chi tiết | 01 Init Summary |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|PLAN-M2-07 (mục lục theo task)]]
