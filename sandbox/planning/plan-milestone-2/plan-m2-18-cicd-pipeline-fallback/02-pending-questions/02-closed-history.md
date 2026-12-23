---
id: PLAN-M2-18-02-02
tags: [planning, milestone-2, pending-questions, cicd, pps]
aliases: [PLAN-M2-18 Closed History]
---
# ✅ PLAN-M2-18 - Đã chốt

> [!abstract] TL;DR
> PQ-1801 → PQ-1803 chốt ngày 2026-12-23 khi Luong Chi Bach duyệt bản phác thảo plan ("phần còn lại oke rồi"), cùng lúc xác nhận mình là owner org nên tự làm các bước cần quyền owner. PQ-1804 chốt cùng ngày sau khi giải thích Máy 3 không thiếu RAM, chỉ yếu CPU. PQ-1805 chốt cùng ngày sau khi Luong Chi Bach làm thử phương án (a) trên trang Runner groups và lưu được. PQ-1806 chốt cùng ngày: chuyển hẳn sang Máy 3.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/02-pending-questions/00-index|Pending Questions]]

| Mã | Câu hỏi | Kết quả | Ai chốt, ngày |
|---|---|---|---|
| PQ-1806 | Sau khi quota reset (khoảng 2027-01-01) để `PP_RUNNER` ở Máy 3 hay quay về `ubuntu-latest` | ✅ **Phương án A: chuyển hẳn sang Máy 3.** Máy 3 là runner mặc định của 13 repo PP cả sau khi quota reset; runner GitHub chỉ dùng khi Máy 3 hỏng (Runbook §1, §2). Lý do: quota dùng chung với CP, tháng 12 hết ngày 23, riêng PP dùng khoảng 2.100 phút/tháng; build ARM64 không cần QEMU; đổi lại chỉ cần một vòng `gh variable`. Xem lại nếu R6 cho thấy job trên Máy 3 chậm hơn gấp đôi runner GitHub **và** làm `app-pp` chậm rõ | Luong Chi Bach, 2026-12-23 |
| PQ-1805 | Làm sao để chỉ repo PP dùng được runner Máy 3 | ✅ **Phương án (a): runner group mặc định của org (đổi tên `Default` → `pp-runners`) chỉ cho repo PP.** Gói Free vẫn cho chọn *Selected repositories* (trang tự lưu, báo *Runner group updated*). Đã đặt: 13 repo PP (trang Runner groups ghi *Selected repositories (13), excluding public repositories*), *Allow public repositories* không tick, *Workflow access* **All workflows**. Repo CP không được chọn nên job CP không chạy trên runner của group này dù ghi label gì. Label `pp-m3` giữ để chọn đúng máy; hook (c) không làm | Luong Chi Bach, 2026-12-23 (làm trên Settings, Claude đọc lại kiểm) |
| PQ-1804 | Giới hạn tài nguyên cho runner trên Máy 3 (1 lõi, 5,5 GB RAM, còn trống 4,2 GB, frontend đang chạy) | ✅ **Đặt giới hạn làm lưới an toàn, nhường frontend nhiều hơn.** Service systemd `MemoryMax=3G`, `CPUWeight=20`, `IOWeight=20` (container frontend mặc định 100). `.env` runner: `JAVA_TOOL_OPTIONS=-XX:MaxRAMPercentage=20` (áp cho mọi JVM trong job; `MAVEN_OPTS` bỏ vì không áp lên JVM test Surefire). Lý do: một job chỉ cần khoảng 2 → 3 GB nên RAM đủ; giới hạn để job hỏng không kéo frontend sập; điểm yếu thật là 1 lõi CPU. Đo ở R6: RAM `available` dưới 800 MB thì hạ `MemoryMax=2G`, `MaxRAMPercentage=15` | Luong Chi Bach, 2026-12-23 |
| PQ-1801 | Máy nào chạy runner | ✅ **Máy 3** `pp-m3-frontend`: RAM trống nhiều nhất (4,2 GB), tải gần 0, ARM64 nên build image không cần QEMU. Máy 1, 2, 4, 6 bị loại vì đang gánh service, gateway, database; Máy 5 là máy chung, để làm runner thứ hai sau (TD-1801) | Luong Chi Bach, 2026-12-23 |
| PQ-1802 | Chuyển runner bằng cách nào | ✅ **Biến repo `PP_RUNNER`** đọc trong `runs-on` bằng `fromJSON`. Không có biến thì dùng `ubuntu-latest`. Đổi runner chỉ cần đổi biến, không sửa workflow | Luong Chi Bach, 2026-12-23 |
| PQ-1803 | Phạm vi repo | ✅ **13 repo PP**: 10 service, `pps-provider-client`, `pps-security-lib`, `pps-deploy`, `pms-service`. Repo CP không đổi (CP ngoài phạm vi từ 2026-12-18) | Luong Chi Bach, 2026-12-23 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/01-problem-and-design|Vấn đề và thiết kế]]
