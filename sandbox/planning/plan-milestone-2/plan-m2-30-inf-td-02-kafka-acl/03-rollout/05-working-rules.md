---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, technical-debt, code-review, testing, pps]
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 📏 Rollout chung - Quy tắc làm code của cả đợt

> [!abstract] TL;DR
> Cùng tên nhánh ở mọi repo. Mỗi task code có một agent riêng kiểm, sửa tại chỗ rồi review. Unit test phải có trường hợp biên. Build và test sạch trên máy rồi mới push.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/04-rollback|Rollback]]

Luong Chi Bach yêu cầu ngày 30/12. Áp dụng cho I03-TD, I04-TD, I05-TD, I06-TD, INF-TD-02 và S6-11.

## 1. Tên nhánh

Mọi repo có thay đổi dùng đúng một tên: `feature/bach/s6-debt-batch`, tạo từ `main` mới nhất. Không tạo nhánh phụ theo từng khối nợ. Repo không có thay đổi thì không tạo nhánh.

Ngoại lệ: phần phân quyền Kafka ở `pps-deploy` dùng nhánh `feature/bach/s6-kafka-acl` (PR thứ 8), vì cần Lam Dao Duc duyệt và chỉ merge sau S6.

## 2. Mỗi task code có một agent kiểm

Claude viết code xong một task thì gọi **một agent mới**, không phải agent đã viết code đó. Agent làm lần lượt:

1. Chạy test, thử thêm trường hợp biên trong bảng test của plan.
2. Đọc lại thay đổi so với Design, tìm lỗi.
3. Sửa lỗi ngay trên nhánh đang làm, thêm test cho lỗi đó, chạy lại test.
4. Review code lần cuối theo [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]] K1 đến K10, rồi ghi vào `02-pr-review/`.

Các agent chạy lần lượt, không chạy song song, vì laptop không đủ RAM cho nhiều bộ Testcontainers. Agent không merge, không đăng comment lên GitHub. Với I03-TD, I05-TD và I06-TD, Luong Chi Bach cho push sớm để CI kiểm (30/12), nên agent push bản sửa lên cùng nhánh.

## 3. Folder `02-pr-review/`

| Plan | Folder | Review phần nào |
|---|---|---|
| PLAN-M2-30 | Có | `pps-deploy`: tài khoản, quyền, script kiểm, và dòng truyền biến của S6-11 |
| PLAN-M2-42 | Có | Catalogue, Search, client |
| PLAN-M2-43 | Không | I04-TD không có code. Nếu lúc thử thấy lỗi phải sửa thì tạo |
| PLAN-M2-44 | Có | Booking, kể cả phần trả lời lưu trữ phòng |
| PLAN-M2-45 | Có | Event Notification, Rating và script chạy lại ở `pps-deploy` |
| PLAN-M2-46 | Không | S6-11 không có PR riêng, dòng truyền biến review ở PLAN-M2-30 |

- Theo mẫu PLAN-M2-29: `00-index`, `01-pr-list-and-merge-order`, `02-summary`, rồi mỗi PR một note `NN-<repo>-pr-<số>`. Comment dạng bảng, mã `RC-NN`.
- Hỏi đáp khi review nằm ở folder `pr-review-qna` trong handoff cùng số. PLAN-M2-44 và PLAN-M2-45 chưa có handoff nên tạo cùng lúc.
- Trước khi push chưa có số PR. Agent ghi commit đã review vào `02-summary`, và tạo note của từng PR sau khi PR mở.
- Lỗi agent đã sửa vẫn ghi vào bảng, trạng thái "Đã sửa", kèm commit.

> [!warning] Review của agent là bản nháp
> AGENTS §3m chỉ cho reviewer viết vào folder này. Claude ghi ở đây theo yêu cầu của Luong Chi Bach, giống PLAN-M2-36. Luong Chi Bach là PIC nên không tự duyệt được: Tran Dinh Hai hoặc Tran Nhat Minh vẫn phải duyệt PR.

## 4. Unit test có trường hợp biên

Mỗi task phải có test cho luồng đúng **và** trường hợp biên. Danh sách cụ thể nằm ở bảng test của từng plan: [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/01-design|I03-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/01-design|I05-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/01-design|I06-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design|INF-TD-02]] · [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/01-design|S6-11]].

Task nào cũng phải xét sáu nhóm: dữ liệu rỗng hoặc thiếu; đúng mốc giới hạn, ngay trước và ngay sau; gửi trùng; hai việc cùng lúc; service bên kia hỏng; người không có quyền. Nhóm nào không áp dụng thì ghi lý do trong review.

Không tắt hay xóa test đang có để build xanh.

## 5. Chưa push khi chưa build sạch

CI chạy trên Máy 3 (Linux ARM64) với Java 21. CI chạy `./mvnw -B -ntp verify`, tức là **có chạy test**. Vì vậy `-DskipTests` đạt mới chỉ chứng minh code build được; phải đạt cả hai lệnh.

Kiểm trên một bản clone mới của nhánh, trong container Linux Java 21, để lộ các lỗi máy Windows không thấy: file quên commit, sai chữ hoa chữ thường ở tên file, sai kiểu xuống dòng.

| Repo | Lệnh phải đạt trước khi push |
|---|---|
| Booking, Catalogue, Search, Event, Rating | `./mvnw -B -ntp clean install -DskipTests`, rồi `./mvnw -B -ntp verify` |
| Client (Node 22) | `npm ci`, `npm run lint`, `npm run build`, `npm test` |
| `pps-deploy` | Các bước trong `ci.yml`, gồm `bash tests/scripts-smoke.sh`. Riêng PR phân quyền thêm `bash tests/kafka-access-test.sh` |

- [ ] Mọi thay đổi đã commit, bản clone ở đúng commit sẽ push
- [ ] Các lệnh ở bảng trên đều đạt, số test không ít hơn trên `main`
- [ ] Agent đã review xong, không còn 🔴
- [ ] Luong Chi Bach đồng ý push
- [ ] Push xong thì mở PR và chờ CI trên Máy 3 xanh. CI đỏ thì sửa trên máy, kiểm lại từ đầu rồi mới push tiếp

Hai điều cần biết:
- Build cần token đọc GitHub Packages (`PACKAGES_TOKEN`) để tải `pps-security-lib`. Thiếu token thì dừng và hỏi Luong Chi Bach, không ghi token vào repo hay log.
- Laptop là máy x86, Máy 3 là ARM64. Kiểm trên laptop gần giống CI nhưng không thay được CI.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Deploy cả đợt]]
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
