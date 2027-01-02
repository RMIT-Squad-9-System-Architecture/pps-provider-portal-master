---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
aliases: [INF-TD, Nợ hạ tầng Sprint 6]
status: In Progress
created: 2026-12-27
updated: 2026-12-31
---
# 🧾 INF-TD - Nợ hạ tầng

> [!abstract] TL;DR
> **INF-TD** gom nợ kỹ thuật của hạ tầng dùng chung (server, Kafka, CI, giám sát), không thuộc màn nào. Có 11 nợ, ba nợ có việc khác chờ: **INF-TD-01**, **02**, **05**. INF-TD-11 trả sau cùng 05/01, ngay trước đợt test T01 → T06.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|🏠 PLAN-M2-21]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/06-pending-questions/00-index|Pending Questions]]

## 1. Mô tả từng nợ

| Mã | Đang bị gì | Không sửa thì sao | Cần làm gì | Ai chờ |
|---|---|---|---|---|
| **INF-TD-01** PayPal | Booking chưa có tài khoản PayPal thử nghiệm, vì lần trước đăng ký không nhận được mã SMS. 🟢 Đóng 29/12: Booking ở cả hai máy đã nối PayPal Sandbox thật; hoàn tiền trên server kiểm ở T05 | Demo không có giao dịch thật trên PayPal Sandbox | Tạo tài khoản Sandbox, đưa key vào Booking | **I05** |
| **INF-TD-02** Quyền Kafka | Kafka dùng chung với CP nhưng chưa phân quyền: đăng nhập được là đọc, ghi, xóa được mọi topic. 🟢 Đóng 31/12: mỗi service một tài khoản, ngoài danh sách quyền thì bị từ chối | Một service lỗi hoặc lộ mật khẩu là hỏng dữ liệu của cả hai bên | Cho mỗi service một tài khoản, chỉ được dùng topic của mình. Báo CP trước khi bật | **INF-TD-04** |
| **INF-TD-03** Hải setup laptop | Laptop của Tran Dinh Hai chưa bật bộ chặn commit lộ IP, mật khẩu; chưa có file `.local/` ghi địa chỉ server và tên tắt để SSH. Quyền vào server thì đã có | Có thể vô tình đưa IP server lên GitHub | Tran Dinh Hai tự cài theo guide `.local`, thử commit một IP xem có bị chặn | Không ai |
| **INF-TD-04** Số đo | Datadog mới đo máy và container, chưa đo Search nhanh hay chậm, Kafka có bị dồn tin không. 🟢 Đóng 02/01: cả ba số đo đã lên dashboard | Nộp M2 không có số chứng minh hiệu năng | Gửi 3 số đo lên dashboard: tốc độ Search, tin Kafka chờ xử lý, tin chờ gửi | Không ai |
| **INF-TD-05** Gói Datadog | 🟢 Xong 29/12: gói sinh viên 10 máy, đang dùng đủ 10 (6 máy PP và máy chung, 4 máy CP). Đã giới hạn log 1 triệu dòng một ngày | Hết dùng thử thì có máy ngừng gửi số đo | Xem ngày hết hạn, chọn gói, giới hạn lượng log | **INF-TD-04** |
| **INF-TD-06** Trang `/privacy` | Google bắt có trang chính sách riêng tư thì mới cho dùng đăng nhập Google. Trang đã hiện đúng trên web (Luong Chi Bach kiểm 27/12), còn thiếu câu chỉ cách xin xóa dữ liệu | Người dùng không biết xin xóa ở đâu | Thêm một câu vào mục Contact, cả ba ngôn ngữ, rồi đóng nợ | Không ai |
| **INF-TD-07** Một máy chạy CI | Mọi repo build và test chung ở Máy 3, phải xếp hàng | Máy 3 hỏng lúc hết quota GitHub thì không merge được | Thêm máy chạy CI thứ hai nếu chờ quá 30 phút | Không ai |
| **INF-TD-08** Bản preview | Phần mềm chạy CI cho chip ARM64 của GitHub chưa phải bản chính thức | Một lần tự cập nhật có thể làm CI ngừng chạy | Chưa làm gì được, chờ GitHub ra bản chính thức | Không ai |
| **INF-TD-09** Quyền của CI | Tài khoản chạy CI có quyền Docker, gần như toàn quyền trên Máy 3 | Ai sửa được workflow của repo thì điều khiển được Máy 3 | Chỉ cho người trong team ghi repo; gỡ runner trước khi mở repo public | Không ai |
| **INF-TD-10** Khóa nhánh `main` | Gói GitHub Free không cho khóa: CI đỏ vẫn bấm merge được | Code lỗi vào `main` và bị deploy | Giữ quy ước CI xanh mới merge | Không ai |
| **INF-TD-11** HTTPS nội bộ | Gateway gọi các service bằng HTTP, trong khi thiết kế (D15 V5, D08) ghi HTTPS. Hiện chỉ có Tailscale mã hóa đường truyền giữa các máy | Lệch thiết kế; ai vào được bên trong máy thì đọc được request và token | Ký chứng chỉ cho Máy 1, 2, bật HTTPS cho từng service, cho Gateway tin CA nội bộ | Không ai |

## 2. Xếp vào Sprint 6

| Mã | PIC | Khi nào | Mã gốc |
|---|---|---|---|
| INF-TD-01 | Luong Chi Bach | 🟢 Đóng 29/12 | TD-07 |
| INF-TD-02 | Luong Chi Bach | 🟢 Đóng 31/12, gồm cả tài khoản riêng cho từng service | TD-06, TD-M2-I1-07 |
| INF-TD-03 | **Tran Dinh Hai** tự làm, không chuyển được cho người khác vì cài trên laptop của Tran Dinh Hai | Hạn 28/12 đã qua, issue #323 còn mở (kiểm 29/12). Không chặn việc nào, không chặn đợt test | TD-02 |
| INF-TD-05 → INF-TD-04 | Luong Chi Bach | INF-TD-05: 🟢 xong 29/12 · INF-TD-04: 🟢 đóng 02/01 | TD-05, TD-04 |
| INF-TD-06 | Luong Chi Bach | 02/01, cùng lúc sửa web cho I02 | TD-08 |
| INF-TD-07 → 10 | Luong Chi Bach | Chưa trả ở Sprint 6 | TD-1801 → TD-1804 |
| INF-TD-11 | Luong Chi Bach | 05/01, khoảng 6 h, 🟡, trả cuối cùng, trước đợt test | TD-M2-I1-08 |

Mỗi nợ một plan riêng, ghi cách làm, review và rollout: [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/00-index|PLAN-M2-29 INF-TD-01]] · [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/00-index|PLAN-M2-30 INF-TD-02]] · [[sandbox/planning/plan-milestone-2/plan-m2-31-inf-td-03-laptop-setup/00-index|PLAN-M2-31 INF-TD-03]] · [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/00-index|PLAN-M2-32 INF-TD-04]] · [[sandbox/planning/plan-milestone-2/plan-m2-33-inf-td-05-datadog-plan/00-index|PLAN-M2-33 INF-TD-05]] · [[sandbox/planning/plan-milestone-2/plan-m2-34-inf-td-11-internal-https/00-index|PLAN-M2-34 INF-TD-11]].

Sổ gốc: [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt|PLAN-M2-07]] (TD-02 → TD-08) · [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/05-technical-debt|PLAN-M2-18]] (TD-1801 → TD-1804). TD-01 đã trả, TD-03 thuộc CP nên không gom. INF-TD-11 lấy từ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/08-technical-debt|sổ nợ I01]].

## 3. Cách làm INF-TD-11

- [ ] Ký chứng chỉ cho Máy 1 và Máy 2, ghi đúng IP Tailscale của từng máy ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/04-internal-ca|Internal CA]])
- [ ] Đưa chứng chỉ và khóa riêng vào container qua `pps-deploy`; khóa riêng không commit lên GitHub
- [ ] Cho Gateway tin CA nội bộ khi gọi service
- [ ] Thử với **một service trên Máy 2**: bật HTTPS, đăng ký cổng HTTPS với Eureka, mở màn tương ứng trên web
- [ ] Chạy ổn thì làm lần lượt các service còn lại, Máy 2 trước, Máy 1 sau
- [ ] Sửa health check, script còn gọi service bằng HTTP, nếu có
- [ ] Mở lại đủ các màn trên web, không có lỗi mới

**Xong khi** Gateway gọi mọi service bằng HTTPS và gọi HTTP vào service bị từ chối. **Nếu lỗi:** trả service đó về HTTP. **Không kịp hết 05/01:** dừng ở phần đã chạy ổn, ghi phần còn lại vào report, không đổi thêm trong đợt test 06/01 → 07/01.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/01-auth-profile|I01 Auth & Profile]]
