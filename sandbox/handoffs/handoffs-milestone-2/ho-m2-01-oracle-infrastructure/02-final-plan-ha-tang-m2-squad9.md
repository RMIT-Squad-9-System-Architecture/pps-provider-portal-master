---
id: HO-M2-01
tags: [handoffs, milestone-2, deployment, oracle, pps, cp]
aliases: [Final Plan hạ tầng M2 squad 9]
created: 2026-12-13
updated: 2026-12-14
---
# 📄 Final Plan hạ tầng M2 squad 9 (bản gửi CP)

> [!abstract] Tóm tắt
> Bản chốt phía PP gửi team CP ngày 2026-12-13: 10 VM Oracle (anh Ngọc 2 x 12 GB + 4 x 6 GB, Hải 4 x 6 GB), Máy 4 dùng chung, không có môi trường dev, 6 câu CP cần xác nhận (CP trả lời đủ 2026-12-14). Cập nhật 2026-12-14 theo review PR #249 (một môi trường main, `roomscanner.me`, mạng chưa chốt, Oracle Linux); lịch sử đổi xem [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff#7. Final Plan: điểm đã đổi so với bản gửi CP|HO-M2-01 §7]].

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01]] · [[sandbox/handoffs/handoffs-milestone-2/00-index|Milestone 2 Handoffs]]

> [!info] Đã cập nhật so với bản gửi CP ngày 2026-12-13
> Tên miền `roomscanner-s9.me` → `roomscanner.me`; bỏ `roomscanner-s9.tech` (chỉ một môi trường main, PQ-122); Tailscale → đã chốt (PQ-125, 2026-12-14); iptables trong Ubuntu → `firewalld` trong Oracle Linux 9.8 (VM tài khoản PP); RAM Máy 1, 2 CP và máy database CP theo số CP ước tính, mục 6 điền câu trả lời của CP (2026-12-14).

Người soạn: Tran Dinh Hai (PP) · 13/12/2026 · Trạng thái: **bản chốt phía PP; CP đã trả lời đủ 6 câu ở phần 6 (cập nhật 14/12/2026)**

File đi kèm: [Chia máy cho team PP và CP (xlsx)](03-chia-may-pp-cp.xlsx) (khớp với bảng ở mục 2).

## 1. Tóm tắt

- Squad dùng **Oracle Cloud** (vùng Singapore và Singapore West; 4 VM của Hải ở Singapore West), tổng **10 VM**:
  - **anh Ngọc (CP):** 2 tài khoản, 2 VM 12 GB + 4 VM 6 GB;
  - **Hải (PP):** 1 tài khoản đã nâng Pay-As-You-Go, 4 VM 6 GB.
- Đủ **9 máy theo đề bài** (DEP-U01 đến DEP-U05) cho 2 team, cộng **1 VM 6 GB dành cho database của CP**.
- **Chỉ có môi trường main** (`roomscanner.me`). **Không dựng môi trường dev** (PQ-122): còn khoảng 4 tuần, tài nguyên ít, rubric chấm bản deploy đúng 5 máy; dev chạy trên máy cá nhân.
- Chi phí dự kiến **0 đồng** (xem mục 7).

## 2. Phân bổ máy

| STT | Tài khoản Oracle | VM | Máy | Team | Chạy gì | RAM cần / VM (GB) |
|---|---|---|---|---|---|---|
| 1 | Ngọc | 12 GB | **Máy 4 (chung)** | Chung | Edge Proxy 443, Gateway PP, Gateway CP, Eureka PP x2, Eureka CP x2, Kafka, Redis rate limit | 5,9 / 12 |
| 2 | Ngọc | 12 GB | **Máy 6 PP** | PP | PostgreSQL (15), Redis (4) của PP; Elasticsearch nếu dùng | 6,6 / 12 |
| 3 | Ngọc | 6 GB | **Máy 1 CP** | CP | Service CP bản 1 | khoảng 3,5 (CP ước tính) / 6 |
| 4 | Ngọc | 6 GB | **Máy 2 CP** | CP | Service CP bản 2 | khoảng 3,5 (CP ước tính) / 6 |
| 5 | Ngọc | 6 GB | **Máy 3 CP** | CP | Frontend CP | khoảng 0,8 / 6 |
| 6 | Ngọc | 6 GB | **Máy 5 (chung)** | Chung + squad đối tác | Shared PMS (2 bản) + PostgreSQL + Redis | 2,6 / 6 |
| 7 | Hải | 6 GB | **Máy 1 PP** | PP | Account, Booking, Search (bản 1), Catalogue, Rating | 4,45 / 6 |
| 8 | Hải | 6 GB | **Máy 3 PP** | PP | Frontend PP | 0,8 / 6 |
| 9 | Hải | 6 GB | **Máy 2 PP** | PP | Account, Booking, Search (bản 2), Event Notification, PMS Integration | 4,45 / 6 |
| 10 | Hải | 6 GB | **Máy database CP** | **CP** | Database, cache của CP | khoảng 3 (CP ước tính) / 6 |

Tổng RAM cần khoảng **35,6 GB trên 72 GB**, đã gồm máy database CP (số của CP ước tính ngày 14/12).

Ghi chú:
- **Máy database CP (STT 10)** nằm trong tài khoản của Hải nhưng **dành cho CP**. CP được SSH và tự quản lý.
  - Có máy này thì Máy 1, 2 CP chỉ còn chạy service, nhẹ hơn. Bản 13/12 ghi giả định khoảng 5 GB (lúc database còn nằm trên Máy 1, 2); CP ước tính lại ngày 14/12 (mục 6 câu 1).
  - Báo cáo M1 của CP để database trên Máy 1, 2; DEP-U02 cho phép nhưng không bắt buộc, nên chuyển sang máy riêng **vẫn đúng đề bài**.
- **Mỗi máy là một VM riêng** (DEP-U01: "distinct physical PC or VM instance"; thầy xác nhận VM tính là máy ngày 12/12).
- Máy 1, 2 CP ở **2 tài khoản khác nhau** của anh Ngọc. Máy 1, 2 PP **cùng tài khoản Hải**: PP chấp nhận rủi ro này.
- RAM là ước tính, **đo thật khi dựng**.

## 3. Máy 4 dùng chung

| Mục | Nội dung | So với M1 |
|---|---|---|
| Edge Proxy | nginx nhận cổng 443, chia theo tên miền: `api-pp` sang Gateway PP, `api-cp` sang Gateway CP. **Chuyển nguyên luồng mã hóa**: CP tự giữ chứng chỉ `api-cp` | Giữ K76, K77 |
| Gateway | Mỗi team một Gateway | Giữ K76 |
| Eureka | **Mỗi team 2 Eureka riêng**, không còn Eureka chung | **Đổi K76**; CP làm theo bảng chia máy, phần CP trên Máy 4 chốt ở họp squad 16/12 (mục 6) |
| Kafka | **Một broker cho cả squad**, cổng 9093 `SASL_SSL`, mỗi service một user, CA nội bộ của PP | Giữ K62, K75, K78 |
| Restart phần chung | Hải giữ (Edge Proxy, Kafka). Báo nhóm squad trước ít nhất 30 phút; không restart khi team kia demo hoặc phỏng vấn. Mỗi team tự restart Gateway và Eureka của mình | Giữ K80, người giữ là Hải |
| Xem log | Mỗi team xem log container của mình | Thay K79 (không còn Ops Agent của GCP) |

## 4. Mạng, tên miền

| Mục | Nội dung |
|---|---|
| Nối các VM | **Tailscale** (PQ-125, chốt 2026-12-14): mạng riêng của squad, máy vào bằng khóa có tag, mở UDP 41641. Singapore và Singapore West cách nhau khoảng 2 ms; từ Việt Nam khoảng 60 ms |
| Cổng mở ra Internet | Máy 4: 443 (HTTPS), 9093 (Kafka). Máy 3 PP, Máy 3 CP: 443. Máy 5: cổng PMS, giới hạn IP squad đối tác. **Các máy khác chặn hết**, trừ cổng 22 (SSH, chỉ nhận khóa) và UDP 41641 (Tailscale) |
| Oracle có 2 lớp chặn cổng | Mở ở **cả** security list (trên web) **và** tường lửa trong máy (`firewalld` trên Oracle Linux, iptables/ufw trên Ubuntu) |
| Tên miền | `roomscanner.me` (môi trường main): `app-pp`, `api-pp`, `app-cp`, `api-cp` |
| CP frontend và API cùng site | `app-cp` và `api-cp` chung domain (K68 giữ) |

Tên miền `roomscanner.me` do Luong Chi Bach mua (Namecheap, S3-18 #246). Luong Chi Bach thêm bản ghi DNS và chọn cách cấp chứng chỉ, gồm cả `api-cp` (K77, HO-M2-01 W5).

## 5. Không có môi trường dev

- **Lý do:** muốn có dev thì phải thêm Gateway, Eureka, backend, database cho dev. Ước tính tổng RAM lên khoảng 49 GB, nhiều máy còn dư dưới 1 GB. Rủi ro thiếu RAM khi chạy thật.
- **Thay vào đó:**
  - mỗi người phát triển và test trên máy cá nhân bằng Docker Compose;
  - code merge vào `main` thì CI deploy lên các VM trên.
- Không dựng dev về sau; rủi ro release xử lý bằng CI xanh, rolling deploy, health check, tự quay về bản trước, đóng băng code từ 10/01 (HO-M2-01 §4.1).

## 6. CP cần xác nhận

| # | Câu hỏi | Vì sao | Trả lời |
|---|---|---|---|
| 1 | Máy 1, 2, 3 CP và máy database CP cần bao nhiêu RAM? | Để kiểm tra vừa máy 6 GB | ✅ Lam ước tính (2026-12-14): Máy 1 CP và Máy 2 CP mỗi máy khoảng **3,5 GB** (6 service, mỗi service giới hạn 512 MB, cộng khoảng 0,5 GB hệ điều hành và Docker); Máy 3 CP khoảng **0,8 GB** (frontend tĩnh trên nginx); máy database CP khoảng **3 GB** (6 PostgreSQL, mỗi cái giới hạn 256 MB, Redis của các service). Số đo từ stack dev trên laptop khi service mới có khung; Lam đo lại khi deploy và báo Hải nếu vượt |
| 2 | CP đồng ý **tách Eureka riêng mỗi team** (đổi K76)? | PP đề xuất; Máy 4 còn đủ RAM | ✅ Không hỏi thêm: CP làm theo bảng chia máy đã chốt (2026-12-14). Phần CP trên Máy 4 (Gateway CP, Eureka CP sau Edge Proxy, Redis rate limit của Gateway CP) Lam chốt với PP ở họp squad 16/12 |
| 3 | CP dùng máy database CP (STT 10) không? Ai bên CP quản lý? | Hải cấp quyền SSH cho người đó | ✅ **Có**, đưa database CP lên cloud (anh Ngọc đề xuất); **Lam quản lý**. User `lam` (sudo, docker) đã tạo trên máy database CP (2026-12-14) |
| 4 | Hai tài khoản của anh Ngọc là **Free hay Pay-As-You-Go**? Đứng tên mấy người? | Mỗi tài khoản đang có 24 GB, vượt hạn mức miễn phí 12 GB của Oracle 2026; tài khoản Free vượt hạn mức có thể bị tắt máy. Một người nhiều tài khoản có thể bị khóa | ✅ **Cả 2 tài khoản đều Pay-As-You-Go** (2026-12-14) |
| 5 | PP được SSH vào Máy 4 và Máy 6 PP (tài khoản anh Ngọc) không? | PP quản lý dữ liệu PP và phần chung Máy 4 | ✅ **Cả 3 thành viên PP SSH được** các máy PP và máy dùng chung (2026-12-14) |
| 6 | CP dùng Docker Compose hay k3s? Image CP đã có bản **arm64** chưa? | Máy Oracle A1 là ARM | ✅ Không hỏi thêm: CP làm theo bảng chia máy đã chốt (2026-12-14) |

## 7. Chi phí và rủi ro

| Mục | Nội dung |
|---|---|
| Chi phí dự kiến | 0 đồng: mọi VM là loại **Always Free** (VM.Standard.A1.Flex) |
| Tài khoản của Hải | Đã nâng Pay-As-You-Go để tạo đủ 4 VM. Nếu Oracle vẫn chỉ miễn phí 12 GB thì 2 VM thêm bị tính khoảng 0,038 USD/giờ: 30 ngày đầu trừ vào credit dùng thử 300 USD, sau đó khoảng 25 USD tới 09/02. Hải kiểm tra Cost Analysis và báo nhóm |
| Máy bị thu hồi vì "rảnh" | Chỉ khi CPU, mạng **và** RAM đều dưới 20% trong 7 ngày. Máy 3 PP, Máy 3 CP (frontend, khoảng 0,8 GB trên 6 GB) dưới 20% RAM; tài khoản của Hải đã nâng Pay-As-You-Go nên ít rủi ro. Máy 3 CP cần theo dõi email cảnh báo của Oracle |
| Máy 4 hỏng | Cả 2 team dừng (đã chấp nhận ở M1) |
| Mất dữ liệu | Mỗi team **backup database hằng ngày** ra ngoài |
| Bảo mật | Không ghi mật khẩu, khóa, token vào repo, issue hay nhóm chat. Dùng secret của Docker hoặc Kubernetes |

## 8. Lịch

| Ngày | Việc |
|---|---|
| 13/12 – 16/12 | Tạo đủ VM; cài Docker; chốt và dựng mạng (PQ-125); dựng Máy 4 (Edge Proxy, Kafka); PP deploy trước để CP gọi khi phát triển |
| 17/12 – 20/12 | Test kết nối giữa 2 team và PMS |
| 20/12 – 13/01 | Chạy 24/24, tích hợp; nộp bài 13/01 |
| 13/01 – khoảng 09/02 | Demo, phỏng vấn, thầy chấm: **giữ máy chạy** |

## 9. Ai làm gì

| Người | Việc |
|---|---|
| Hải (PP) | Tạo 4 VM trong tài khoản PP; quản lý Tailscale, kiểm tra nối mạng cùng anh Ngọc (S3-20); dựng Máy 4 phần chung (Edge Proxy, Kafka); cấp quyền SSH máy database cho CP |
| Bách (PP) | CI build image PP cho **arm64**, deploy service PP; tên miền `roomscanner.me` và DNS |
| Minh (PP) | Shared PMS bản **arm64** trên Máy 5 |
| Anh Ngọc (CP) | Cấp quyền SSH Máy 4, Máy 5, Máy 6 PP cho PP; PIC Tailscale bên CP (nối 6 VM tài khoản anh Ngọc) |
| Lam (CP) | Quản lý máy database CP (user `lam`); chốt phần CP trên Máy 4 ở họp squad 16/12 |

## 10. Nguồn

- Common Requirements v1.0, mục 6 (Deployment): DEP-U01 đến DEP-U06
- Email của Dr Tri Huynh gửi Luong Chi Bach, 12/12/2026 (VM tính là một máy)
- Sổ quyết định của CP: K62, K68, K75 đến K80; báo cáo M1 của CP, chương 8
- Tin nhắn nhóm chat squad 9 (Bao, Bách), 13/12/2026
- [Oracle Always Free Resources](https://docs.oracle.com/iaas/Content/FreeTier/resourceref.htm)
- [Oracle Cloud Free Tier](https://docs.oracle.com/iaas/Content/FreeTier/freetier.htm)

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff|HO-M2-01 Oracle Infrastructure Handoff]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]]
