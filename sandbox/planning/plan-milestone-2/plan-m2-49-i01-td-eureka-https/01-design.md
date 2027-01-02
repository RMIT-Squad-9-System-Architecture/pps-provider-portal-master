---
id: PLAN-M2-49
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
domain: I01
status: Draft
created: 2027-01-01
updated: 2027-01-01
---
# 🧩 PLAN-M2-49 - Eureka dùng HTTPS - Design

> [!abstract] TL;DR
> Eureka là danh bạ để Gateway tìm service. Mật khẩu vào danh bạ đang gửi bằng HTTP, lệch thiết kế. Code đã có; còn gộp với `main`, cấp chứng chỉ, và bật lần lượt 3 công tắc.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/00-index|PLAN-M2-49]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/00-index|Rollout]]

## 1. Đang có vấn đề gì

![[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/01-design-1-phonebook.excalidraw.png]]

*Hai mũi tên đỏ là phần phải sửa. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/01-design-1-phonebook.excalidraw|mở bản Excalidraw]]*

| Câu hỏi | Trả lời |
|---|---|
| Có phải lỗi không? | Không. Hệ thống chạy đúng; đây là chỗ lệch với thiết kế [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough\|D15]] V5 và SDD Edge §7 |
| Có nguy hiểm không? | Thấp. Tailscale đã mã hóa đường giữa các máy. Chỉ ai vào được bên trong máy mới đọc được mật khẩu |
| Lộ mật khẩu Eureka thì sao? | Mỗi service một tài khoản, chỉ đăng ký được tên của mình. Người có mật khẩu có thể ghi địa chỉ giả cho service đó |
| Có ai thấy khác không? | Khách và provider không thấy gì thay đổi |

## 2. Chuyển thế nào mà không dừng hệ thống

![[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/01-design-2-three-switches.excalidraw.png]]

*Sau mỗi bước, hệ thống vẫn chạy được và có thể dừng lại ở đó. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/01-design-2-three-switches.excalidraw|mở bản Excalidraw]]*

- Eureka mở **cổng mới** 28771 và 28772 cho HTTPS, giữ cổng cũ 8771 và 8772 cho bên chưa chuyển.
- Merge code không đổi gì, vì cả ba công tắc mặc định tắt.
- Compose chặn được **một phần** thứ tự sai: trên Máy 4, Gateway không thể chuyển sang HTTPS khi Eureka chưa mở. Nó **không** biết Máy 1, 2 đã chuyển chưa, nên người làm phải tự kiểm trước bước 3.

## 3. Đã kiểm ngày 01/01

| Việc | Kết quả |
|---|---|
| [pps-discovery-service#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/6) với `main` | 🟢 Ghép được, không xung đột. 26 test đạt trên laptop, có test hai bản Eureka nói chuyện qua TLS |
| [pps-deploy#29](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/29) với `main` | 🟡 Xung đột ở `README.md` và `tests/scripts-smoke.sh`. Gỡ thử trong bản nháp: 15 nhóm kiểm script đạt |
| Các tổ hợp công tắc của Máy 1, 2, 4 | 🟢 Tổ hợp đúng thì hợp lệ; Gateway bật trước Eureka thì bị từ chối |
| Cổng 28771, 28772 ở Máy 4 | 🟢 Đang trống. Máy 1 và 2 gọi tới được Máy 4 (bị từ chối vì chưa có gì nghe, không bị tường lửa chặn) |
| Chứng chỉ cho Eureka | 🔴 **Chưa có**. Khóa CA và công cụ ký đã có trên laptop của Luong Chi Bach |
| RAM của Eureka | 🔴 **Gần hết:** hai bản dùng 371 trên 384 MiB, chưa tự khởi động lại lần nào |

Chưa kiểm: service và Gateway thật gọi Eureka qua HTTPS. Mô tả PR ghi Tran Nhat Minh đã chạy trên máy cá nhân; làm lại ở R1.

## 4. Việc phải làm

| # | Việc | Ở đâu |
|---|---|---|
| 1 | Gộp code với `main`, giữ commit của Tran Nhat Minh | `pps-deploy`, `pps-discovery-service` |
| 2 | Nâng RAM mỗi bản Eureka từ 384 lên 512 MiB | `machines/m4/compose.yaml` |
| 3 | Ký chứng chỉ `pp-m4-eureka` cho IP Tailscale của Máy 4, `eureka-1`, `eureka-2` | Laptop giữ khóa CA |
| 4 | Cập nhật secret `ENV_M1`, `ENV_M2`, `ENV_M4` và env pool | GitHub, env pool |
| 5 | Bật 3 công tắc | Theo [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/02-deploy|Deploy]] |

## 5. Vì sao chọn các con số

| Con số | Vì sao | Căn cứ |
|---|---|---|
| RAM 512 MiB | Đang dùng 97% mức cũ, mà bước 1 mở thêm một cổng TLS. 512 MiB đưa mức hiện tại về khoảng 72%. Máy 4 còn trống khoảng 6.7 GB | 🟡 RAM đo 01/01; phần TLS dùng thêm chưa đo |
| Cổng 28771, 28772 | Thêm số 2 trước cổng cũ cho dễ nhớ | Tran Nhat Minh chọn trong [pps-deploy#29](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/29) |
| Chứng chỉ 400 ngày | Mặc định của script ký, giống chứng chỉ Máy 4 và 6 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/04-internal-ca\|Runbook CA]] |
| 10 bản đăng ký | Account, Booking, Search mỗi service 2 bản; Catalogue, Rating, Event, PMS Integration mỗi service 1 bản | ✅ Compose Máy 1, 2 |

## 6. Rủi ro

| Rủi ro | Dấu hiệu | Cách tránh |
|---|---|---|
| Đóng HTTP khi còn service chưa chuyển | Service biến mất khỏi danh bạ, màn dùng nó báo lỗi | Chỉ làm bước 3 khi đếm đủ 10 bản **và** mọi service đã deploy lại sau bước 2 |
| Eureka hết RAM | Container tự khởi động lại | Nâng RAM trước, xem lại sau bước 1 |
| Gateway chỉ có một bản | Web gián đoạn ngắn lúc Gateway khởi động lại | Làm lúc ít người dùng, báo squad và CP trước |
| Chứng chỉ thiếu tên | Lỗi TLS ngay ở bước 1 | Script kiểm thử cả IP lẫn hai tên |

## 7. Khác gì với INF-TD-11

| | Nợ này | [[sandbox/planning/plan-milestone-2/plan-m2-34-inf-td-11-internal-https/00-index\|INF-TD-11]] |
|---|---|---|
| Chặng | Service và Gateway tới Eureka | Gateway tới service |
| Code | Đã có | Chưa có |
| Hạn | 03/01 | 05/01 |

Làm nợ này trước, vì Gateway tìm service qua Eureka; đổi cả hai cùng lúc thì khó biết lỗi nằm ở đâu.

## 8. Xong khi

- [ ] Hai cổng HTTP của Eureka đã đóng, đủ 10 bản đăng ký ở cả hai Eureka
- [ ] Các màn trên web và tìm kiếm trên CP vẫn chạy
- [ ] TD-M2-I1-09 đóng trong [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/08-technical-debt|sổ nợ I01]], [#311](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/311) được cập nhật

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough|D15 Deployment View]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/04-internal-ca|Runbook CA nội bộ]]
