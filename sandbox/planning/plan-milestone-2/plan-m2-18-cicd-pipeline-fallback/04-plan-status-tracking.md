---
id: PLAN-M2-18-04
tags: [planning, milestone-2, status-tracking, cicd, pps]
aliases: [PLAN-M2-18 Status Tracking, Plan Status Tracking M2-18]
created: 2026-12-23
updated: 2026-12-24
---
# ✅ PLAN-M2-18 - Plan Status Tracking

> [!abstract] Tóm tắt
> **Nơi duy nhất** ghi trạng thái từng mục của PLAN-M2-18. Guide không giữ cột trạng thái riêng mà trỏ về đây. Làm xong một mục: đổi trạng thái, ghi ngày và bằng chứng (link PR, run, monitor; **không** ghi IP, token); không xóa dòng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/00-index|PLAN-M2-18]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/00-index|Rollout]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/05-technical-debt|05 Technical Debt]]

**Ký hiệu:** ⬜ Chưa làm · 🟡 Đang làm · ✅ Xong · ⛔ Bị chặn (ghi chặn bởi gì) · ⚫ Bỏ (ghi lý do)

## 📊 Tổng quan (2026-12-23)

| Nhóm | Xong / tổng | Trạng thái | Đang chặn |
|---|---|---|---|
| P Plan | 1 / 1 | ✅ | - |
| R0 Chuẩn bị owner | 6 / 6 | ✅ | R0-6 gộp vào PQ-1804 đã chốt |
| R1 Cài runner Máy 3 | 5 / 5 | ✅ | - |
| R2 Đăng ký runner | 7 / 7 | ✅ | - |
| R3 `pps-deploy` | 4 / 4 | ✅ | - |
| R4 12 repo còn lại | 3 / 3 | ✅ | - |
| R5 Ổ đĩa, cảnh báo | 3 / 3 | ✅ | - |
| R6 Kiểm đầu cuối | 5 / 5 | ✅ | - |
| R7 Tài liệu, handoff | 7 / 7 | ✅ | - |
| PQ | 6 / 6 | ✅ | - |

## P. Plan

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| P-01 | Viết PLAN-M2-18 (thiết kế, guide R0 → R7, runbook, 2 sơ đồ Excalidraw) trên nhánh `feature/bach/cicd-pipeline-fallback` của repo master | Claude | ✅ | 2026-12-23 | Bản phác thảo được duyệt cùng ngày; PQ-1801 → PQ-1803 chốt |

## R0. Chuẩn bị owner ([[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/01-guide-r0-owner-prepare|Guide R0]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| R0-1 | `gh` đăng nhập tài khoản owner, role `admin` | Claude | ✅ | 2026-12-23 | `gh api orgs/<org>/memberships/<user>` trả `admin`; scope hiện có `read:org`, `repo`, `workflow` (chưa có `admin:org`, cần ở R2) |
| R0-2 | Ghi số phút đã dùng tháng 12 | Claude | ✅ | 2026-12-23 | 2.009 phút Linux (không đổi từ lúc viết plan) |
| R0-3 | Runner group: repository access, bỏ public, đổi tên (chốt PQ-1805) | Luong Chi Bach | ✅ | 2026-12-23 | Đổi tên `Default` → `pp-runners`; *Selected repositories (13), excluding public repositories*, public không tick, Workflow access sửa từ *Selected workflows* (0) về *All workflows*; Claude đọc lại trang để kiểm |
| R0-4 | Kiểm biến cấp org có dùng cho repo private được không (kiểm D2) | Claude | ✅ | 2026-12-23 | Trang *New variable* của org chỉ có *Repository access: Public repositories* → đúng D2, dùng biến repo `PP_RUNNER` |
| R0-5 | Quyền Actions của org: cho phép actions, không chạy PR từ fork | Claude | ✅ | 2026-12-23 | *Allow all actions and reusable workflows*; *Run workflows from fork pull requests* không tick; Workflow permissions *Read repository contents and packages* (job `publish` tự xin `packages: write`) |
| R0-6 | Chốt PQ-1804 (giới hạn tài nguyên) | Luong Chi Bach | ⚫ | 2026-12-23 | Không cần làm ở R0: PQ-1804 đã chốt khi duyệt plan (`MemoryMax=3G`, `CPUWeight=20`, `IOWeight=20`, `JAVA_TOOL_OPTIONS`) |
| R0-7 | Báo kênh squad: runner group mặc định của org (`pp-runners`) chỉ cho repo PP, runner CP nên đăng ký ở cấp repo | Luong Chi Bach | ✅ | 2026-12-23 | Luong Chi Bach đã gửi lên kênh squad |

## R1. Cài runner Máy 3 ([[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/02-guide-r1-m3-install|Guide R1]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| R1-1 | Cài `git`, `tar`, `jq`, `libicu`, `gh` | Claude | ✅ | 2026-12-23 | `git version 2.52.1`; `gh 2.108.0` cài thêm lúc R4 từ kho RPM chính thức (cli.github.com) |
| R1-2 | User `ghrunner` trong nhóm `docker`, thư mục `/opt/actions-runner` | Claude | ✅ | 2026-12-23 | `ghrunner` uid 987, nhóm `docker`; `sudo -u ghrunner docker ps` thấy `pps-m3-provider-client-1`, `pps-m3-caddy-1`, `datadog-agent` |
| R1-3 | Tải runner ARM64, `sha256sum` ra `OK` | Claude | ✅ | 2026-12-23 | Runner `2.339.1`, `runner.tar.gz: OK`. Guide sửa: chạy bằng `ghrunner` vì thư mục quyền 750 |
| R1-4 | Giải nén, `installdependencies.sh`, ghi `getenforce` | Claude | ✅ | 2026-12-23 | `Finish Install Dependencies`; SELinux `Enforcing` (R2 có thể cần `chcon`); `svc.sh` sinh ở R2 |
| R1-5 | Máy 3 vẫn phục vụ `app-pp` | Claude | ✅ | 2026-12-23 | `HTTP 200`; RAM available 4.144 MB; ổ còn 17 GB (43%) |

## R2. Đăng ký runner ([[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/03-guide-r2-register|Guide R2]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| R2-1 | `gh` có scope `admin:org` | Luong Chi Bach | ✅ | 2026-12-23 | Luong Chi Bach duyệt `gh auth refresh`; scope có `admin:org`; API đọc group `pp-runners`: `selected`, không public, không giới hạn workflow |
| R2-2 | `config.sh` đăng ký `pp-m3-runner`, label `pp-m3`, group `pp-runners` | Claude | ✅ | 2026-12-23 | `Runner successfully added`, `Settings Saved`; token đi qua stdin, không in ra. Guide sửa lệnh `cd` (thư mục quyền 750) |
| R2-3 | `.env` runner có `JAVA_TOOL_OPTIONS=-XX:MaxRAMPercentage=20` | Claude | ✅ | 2026-12-23 | `.env`: `LANG`, `JAVA_TOOL_OPTIONS` |
| R2-4 | Service systemd chạy (ghi nếu phải sửa SELinux) | Claude | ✅ | 2026-12-23 | `active (running)`, `enabled`; không cần `chcon`: `svc.sh` tự relabel unit `systemd_unit_file_t` |
| R2-5 | `MemoryMax=3G`, `CPUWeight=20`, `IOWeight=20` (PQ-1804) | Claude | ✅ | 2026-12-23 | `systemctl show`: `MemoryMax=3221225472`, `CPUWeight=20`, `IOWeight=20`, `active` |
| R2-6 | Runner `online`, đủ 4 label | Claude | ✅ | 2026-12-23 | `online`, `busy: false`, labels `self-hosted`, `Linux`, `ARM64`, `pp-m3`; nằm trong group `pp-runners` |
| R2-7 | Frontend vẫn `200`, RAM runner rảnh | Claude | ✅ | 2026-12-23 | `app-pp` `HTTP 200`; runner rảnh dùng khoảng 46 MB; Máy 3 còn 4.192 MB available |

## R3. `pps-deploy` ([[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/04-guide-r3-pps-deploy|Guide R3]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| R3-1 | Biến `PP_RUNNER` cho `pps-deploy` | Claude | ✅ | 2026-12-23 | `["self-hosted","Linux","ARM64","pp-m3"]` |
| R3-2 | PR `chore/self-hosted-runner`: `runs-on`, SSH trong `$RUNNER_TEMP`, ShellCheck container; CI PR xanh trên Máy 3 | Claude | ✅ | 2026-12-23 | [PR #28](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/28). Lần 1 đỏ: ShellCheck `stable` (v0.12) báo SC2336/SC2337 → ghim `v0.11.0`; lần 2 xanh trên `pp-m3-runner` (compose 14 s, scripts 20 s) |
| R3-3 | Review, merge; CI `main` xanh trên Máy 3 | Claude (Luong Chi Bach cho làm thẳng R3, R4) | ✅ | 2026-12-23 | Merge 14:22; [run main](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/actions/runs/51354991778) xanh |
| R3-4 | Deploy thử `provider-client` bằng tag đang chạy; không còn `id_deploy` trên Máy 3 | Claude | ✅ | 2026-12-23 | [run deploy](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/actions/runs/51355219986) `sha-cec1901`, plan và deploy first trên `pp-m3-runner`; container healthy; `find / -name id_deploy` trống; `ghrunner` không có `~/.ssh`; `app-pp` 200 |

## R4. 12 repo còn lại ([[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/05-guide-r4-service-repos|Guide R4]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| R4-1 | `pps-account-service`: biến, PR, CI trên Máy 3; tách lỗi test có sẵn (run 51247374053); ghi RAM thấp nhất | Claude | ✅ | 2026-12-23 | [PR #5](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/5) xanh: verify 158 s, docker (không QEMU) 429 s; lỗi test cũ không lặp lại; RAM available thấp nhất 3.279 MB. Phải cài `gh` lên Máy 3 (bước `publish` gọi `gh api`) |
| R4-2 | Xem `main` chưa deploy, merge Account; deploy Máy 1 rồi Máy 2 xanh | Claude | ✅ | 2026-12-23 | `main` 12 repo trùng tag đang chạy (không có commit chưa deploy). [run main](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/actions/runs/51358109161) verify 94 s, publish 431 s; [deploy](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/actions/runs/51359946096) Máy 1 14:46 → 14:47, Máy 2 14:47 → 14:48; `sha-15950f9` healthy cả hai, health `UP` |
| R4-3 | 11 repo còn lại: biến, PR, merge theo thứ tự; run `main` mới nhất mọi repo xanh | Claude (Luong Chi Bach cho làm thẳng) | ✅ | 2026-12-24 | Run `main` xanh: [security-lib](https://github.com/RMIT-Squad-9-System-Architecture/pps-security-lib/actions/runs/51363455147), [discovery](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/actions/runs/51373674322), [gateway](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/actions/runs/51377282767), [catalogue](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/actions/runs/51378723437), [search](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/actions/runs/51379952271), [booking](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/actions/runs/51381787282), [rating](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/actions/runs/51383225188), [event-notification](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/actions/runs/51384306135), [pms-integration](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/actions/runs/51385452792), [provider-client](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/actions/runs/51386543419), [pms](https://github.com/RMIT-Squad-9-System-Architecture/pms-service/actions/runs/51387299439). Mọi deploy xanh, container healthy, health `UP`, `app-pp` 200. Giữa chừng: (1) `search` đỏ vì Elasticsearch trong Testcontainers không giới hạn heap, sửa test `ES_JAVA_OPTS=-Xms512m -Xmx512m` và chờ 4 phút; (2) Luong Chi Bach chọn D10, D11 lúc 22:40: PR CI 8 phút → 82 s, build và push 431 s → 131 s, deploy 41 s; Account nhận D10, D11 qua [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/6), deploy `sha-90eecb5` Máy 1, Máy 2 xanh. Ổ Máy 3 lên 80% (24/30 GB) sau loạt build: cần R5 |

## R5. Ổ đĩa, cảnh báo ([[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/06-guide-r5-disk-alert|Guide R5]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| R5-1 | Đo ổ đĩa, `docker system df`, `.m2`, `_work` | Claude | ✅ | 2026-12-24 | Sau R4: ổ 24/30 GB (80%); image 4,9 GB (10 image service có tag do `publish` để lại); cache build 8,3 GB; `.m2` 373 MB; `_work` 581 MB |
| R5-2 | Script dọn `pp-runner-prune` chạy thử không lỗi | Claude | ✅ | 2026-12-24 | Bản đầu `/etc/cron.daily`: 80% → 70%. Luong Chi Bach chốt chạy mỗi giờ: chuyển sang `/etc/cron.hourly`, bỏ qua khi có job chạy, xóa ngay image service không dùng (trừ `provider-client`), cache build tối đa 4 GB, ngưỡng `.m2` 75%. Chạy thử: 70% → 68% (còn 9,5 GB); còn 1 image `provider-client`; 3 container nguyên; `app-pp` 200. Xóa 3 image ShellCheck thử nghiệm |
| R5-3 | Monitor đĩa Datadog có Máy 3 | Claude | ✅ | 2026-12-24 | Dùng monitor 3 có sẵn của PLAN-M2-07 S7 (`max:system.disk.in_use{env:main} by {host}`, Warning 0.75, Alert 0.85), không tạo mới. Agent Máy 3 `pp-m3-frontend` có tag `env:main`, check `disk` OK |

## R6. Kiểm đầu cuối ([[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/07-guide-r6-end-to-end|Guide R6]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| R6-1 | Frontend: merge → GHCR → deploy Máy 3 | Claude | ✅ | 2026-12-24 | Dùng merge thật của R4 (không mở PR README riêng): commit `8ee0dc4` → [run main](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/actions/runs/51386543419) build 76 s, publish 67 s → [deploy](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/actions/runs/51387043443) Máy 3 33 s; Máy 3 chạy `sha-8ee0dc4` healthy, `app-pp` 200 |
| R6-2 | Account: Máy 1 xong trước Máy 2 | Claude | ✅ | 2026-12-24 | [deploy 1](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/actions/runs/51359946096): Máy 1 xong 14:47:47, Máy 2 bắt đầu 14:47:50; [deploy 2](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/actions/runs/51388174685): Máy 1 xong 16:59:33, Máy 2 bắt đầu 16:59:36 (UTC) |
| R6-3 | Rollback về tag cũ rồi về lại | Claude | ✅ | 2026-12-24 | [Về `sha-15950f9`](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/actions/runs/51391180739) rồi [về lại `sha-90eecb5`](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/actions/runs/51391774136), mỗi lần khoảng 2 phút 15 s (Máy 1 rồi Máy 2); container đúng tag, healthy, health `UP` sau mỗi lần. Hai tag cùng code ứng dụng, chỉ khác CI |
| R6-4 | Runner tắt: run `queued`; bật lại: run xanh | Claude | ✅ | 2026-12-24 | Tắt service 00:17:37 (runner `offline`); [deploy `provider-client` cùng tag](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/actions/runs/51392375298) tạo 00:17:51, sau 60 s vẫn `queued`, `app-pp` 200; bật lại 00:19:01, job nhận lúc 00:19:08, xanh 00:19:57; runner `online` |
| R6-5 | Thời gian job Máy 3 so với runner GitHub; RAM thấp nhất | Claude | ✅ | 2026-12-24 | GitHub (booking, trước 2026-12-23): PR verify 129 s + docker 87 s song song; main verify 57 s, publish 166 s; deploy 43 s. Máy 3 sau D10, D11 (discovery): PR verify 61 s + docker 21 s (bỏ qua build); main verify 69 s, publish 131 s; deploy 41 s. Trước D10 publish 431 s, docker PR 411 s. RAM available thấp nhất 3.279 MB (Account verify, R4), không cần hạ PQ-1804. `app-pp` 200 suốt R4 → R6. Giới hạn: một runner nên nhiều merge cùng lúc phải xếp hàng (TD-1801) |

## R7. Tài liệu, handoff ([[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/08-guide-r7-docs-handoff|Guide R7]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| R7-1 | C4 Deployment D15 | Claude | ✅ | 2026-12-24 | Box **CI Runner x 1** trong khung Máy 3 (khung cao thêm 130 px, không đường mới, không cắt nhau; id text 8 ký tự, regex plugin đạt, file không bị Obsidian ghi đè sau 20 s); spec thêm `pp_ci_runner`; bảng §2, §3 (3 quan hệ runner), §5.2 (EN) |
| R7-2 | DevOps registry | Claude | ✅ | 2026-12-24 | Mục *Runner CI tự host*: `PP_RUNNER`, `JAVA_TOOL_OPTIONS` của runner, group `pp-runners`, service systemd, script dọn mỗi giờ |
| R7-3 | Cheatsheet lệnh | Claude | ✅ | 2026-12-24 | §6b Runner CI: trạng thái, log, khởi động lại, đổi runner, dọn đĩa; alias `m3` ghi thêm runner. Thêm: note CI/CD của dev onboarding (job Queued là xếp hàng, `docker` PR chỉ khi đổi input) |
| R7-4 | Callout ở PLAN-M2-07 Thiết kế CI/CD | Claude | ✅ | 2026-12-24 | Callout *Runner đã đổi từ 2026-12-23* trỏ PLAN-M2-18 |
| R7-5 | Handoff HO-M2-18 | Claude | ✅ | 2026-12-24 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-18-cicd-pipeline-fallback/00-index\|HO-M2-18]]: `00-index`, `01-runner-summary` (vì sao, ở đâu, đổi gì, tốc độ, việc thường ngày, TD, ý report) |
| R7-6 | Mục lục handoff M2, Status Tracking | Claude | ✅ | 2026-12-24 | Dòng HO-M2-18; PLAN-M2-18 ✅; issue board [#306](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/306) `S5-58` Sprint 5, ✅ Done |
| R7-7 | Rationale 11 thêm quyết định runner | Claude | ✅ | 2026-12-24 | V13 ở §2, ba lựa chọn thay thế ở §3, hai rủi ro ở §4, duyệt ở §6 |

## PQ

| Mã | Trạng thái | Ngày |
|---|---|---|
| PQ-1801 → PQ-1806 | ✅ | 2026-12-23 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/02-pending-questions/00-index|Pending Questions]]
- [[sandbox/status-tracking|Status Tracking]]
