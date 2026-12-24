---
tags: [technical-documents, code-style, code-review, pull-request, pps]
aliases: [PR Review Checklist, Các khía cạnh review PR]
created: 2026-12-24
updated: 2026-12-24
---
# 🔍 Các khía cạnh cần kiểm tra trong một PR

> [!abstract] TL;DR
> Mười khía cạnh, xem theo thứ tự K1 → K10: đúng việc trước, code sạch sau. K1 (khớp spec), K3 (dữ liệu) và K4 (bảo mật) sai thì chặn merge. PR không đụng tới khía cạnh nào thì ghi "Không áp dụng".

**Điều hướng:** ⬆ [[technical-documents/codestyles/00-index|Code Styles]] · [[technical-documents/git-flow/00-index|Git Flow]]

## 1. Tổng quan

| Mã | Khía cạnh | Câu hỏi chính | Áp dụng |
|---|---|---|---|
| K1 | Khớp spec | Làm đúng và đủ việc được giao không? | Mọi PR |
| K2 | Kiến trúc | Đúng tầng, đúng ranh giới service không? | BE, FE |
| K3 | Dữ liệu và transaction (ACID) | Lỗi giữa chừng hay hai request cùng lúc có làm sai dữ liệu không? | BE có DB, Redis, Kafka |
| K4 | Bảo mật | Có lộ dữ liệu, bỏ qua quyền, lộ secret không? | Mọi PR |
| K5 | API và sự kiện | Có làm hỏng bên đang gọi không? | BE, FE |
| K6 | Clean code (SOLID, DRY) | Người khác đọc và sửa được không? | BE, FE |
| K7 | Lỗi và độ bền | Phụ thuộc chết thì hệ thống phản ứng thế nào? | BE, infra |
| K8 | Test | Test có bắt được lỗi thật không? | Mọi PR có logic |
| K9 | Hiệu năng | Có chậm khi dữ liệu nhiều không? | BE, FE |
| K10 | Vận hành và quy ước PR | Deploy, quay lui an toàn không? | Mọi PR |

## 2. Chi tiết

### K1. Khớp spec

| # | Kiểm |
|---|---|
| K1.1 | Đối chiếu từng AC và mục "Kiểm" của task trong breakdown sprint; ghi rõ mục nào thiếu |
| K1.2 | Theo design PLAN-M1-02. Lệch thì hỏi, không tự chấp nhận (AGENTS §3k) |
| K1.3 | Đủ trường hợp lỗi và biên, không chỉ luồng thành công |
| K1.4 | Không kèm việc ngoài phạm vi task |

### K2. Kiến trúc

| # | Kiểm |
|---|---|
| K2.1 | BE theo tầng L1: Controller → Service → Domain Model ← Repository → database |
| K2.2 | Controller không chứa logic nghiệp vụ, không gọi thẳng repository; entity không lộ ra API |
| K2.3 | Không đọc database của service khác; gọi qua Feign client trong `client/` có fallback, hoặc qua sự kiện |
| K2.4 | FE gói theo tính năng (UI, hook, service); headless không import service hay gói nghiệp vụ (D09 F2, F8) |

### K3. Dữ liệu và transaction (ACID)

| # | Kiểm |
|---|---|
| K3.1 | **Atomicity:** các bước ghi phải cùng thành công hoặc cùng hủy nằm trong một `@Transactional`; sự kiện ghi qua outbox trong cùng transaction |
| K3.2 | **Consistency:** ràng buộc quan trọng (unique, not null, khóa ngoại) có ở database, không chỉ ở code |
| K3.3 | **Isolation:** hai request cùng lúc không ghi đè nhau; có khóa, version hoặc ràng buộc unique |
| K3.4 | **Durability:** dữ liệu cần giữ nằm ở database, không chỉ ở cache hay bộ nhớ |
| K3.5 | Ghi qua nhiều shard, Redis, Kafka hay R2 không nằm chung một transaction: phải có cách phục hồi khi hỏng giữa chừng |
| K3.6 | Đổi schema bằng Flyway, chỉ thêm, không xóa hay đổi cột (R5) |

### K4. Bảo mật

| # | Kiểm |
|---|---|
| K4.1 | Chủ sở hữu lấy từ security context, không từ body hay query; provider A không đụng được dữ liệu provider B |
| K4.2 | Endpoint mới có yêu cầu đăng nhập, trừ route công khai đã liệt kê trong spec |
| K4.3 | Kiểm dữ liệu vào ở server; không nối chuỗi vào câu truy vấn |
| K4.4 | Không có secret, IP trong code; log không có mật khẩu, token, email đầy đủ |
| K4.5 | Chạy checklist SEC1 → SEC10 ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done#4. Checklist bảo mật\|DoD §4]] với API mới |

### K5. API và sự kiện

| # | Kiểm |
|---|---|
| K5.1 | Path, method, tên trường, mã lỗi khớp contract; cần đổi thì sửa contract trước |
| K5.2 | Không phá bên đang gọi (client, CP, service khác); chỉ trả trường cần thiết |
| K5.3 | Sự kiện đúng schema và key trong catalog D06; consumer xử lý trùng message an toàn |

### K6. Clean code

| # | Kiểm |
|---|---|
| K6.1 | **S:** mỗi class, hàm một trách nhiệm; hàm quá dài thì tách |
| K6.2 | **O, L:** thêm loại mới không phải sửa chuỗi `if` / `switch` ở nhiều nơi; lớp con thay được lớp cha |
| K6.3 | **I, D:** interface nhỏ; phụ thuộc qua constructor injection, không tự `new` service |
| K6.4 | **DRY:** không chép logic nghiệp vụ. Hai đoạn chỉ tình cờ giống nhau thì chưa cần gộp |
| K6.5 | Tên nói đúng ý; không số, chuỗi viết cứng; không code chết, code comment lại |
| K6.6 | Không thêm lớp trừu tượng khi mới có một cách dùng |
| K6.7 | FE: dùng token của design guideline, không hard-code màu (AGENTS §3l); chữ hiển thị đi qua i18n |

### K7. Lỗi và độ bền

| # | Kiểm |
|---|---|
| K7.1 | Gọi ra ngoài có timeout; chỉ tự thử lại thao tác an toàn khi lặp |
| K7.2 | Redis, Kafka, service khác chết thì phản ứng đúng spec (từ chối hay chạy tiếp) |
| K7.3 | Không nuốt exception; lỗi trả ra đúng mã, không lộ stack trace |

### K8. Test

| # | Kiểm |
|---|---|
| K8.1 | Có test cho AC, trường hợp lỗi và biên; đụng DB hay Kafka thì dùng Testcontainers |
| K8.2 | Assert kiểm hành vi thật; bỏ đoạn code đi thì test phải đỏ |
| K8.3 | Không có test bị tắt hoặc phụ thuộc thứ tự chạy, thời gian chờ cố định |

### K9. Hiệu năng

| # | Kiểm |
|---|---|
| K9.1 | Không N+1 query; danh sách có phân trang; cột lọc nhiều có index |
| K9.2 | Không gọi mạng trong vòng lặp hay trong transaction đang giữ khóa |
| K9.3 | FE không render lại hay gọi API thừa |

### K10. Vận hành và quy ước PR

| # | Kiểm |
|---|---|
| K10.1 | CI xanh (R2); thứ tự merge đúng, vì merge vào `main` là deploy |
| K10.2 | Biến mới có trong `.env.example` và [[technical-documents/devops/00-index\|DevOps registry]], đã đặt trên VM trước khi merge |
| K10.3 | Quay về image trước vẫn chạy được với schema mới |
| K10.4 | Có log đủ để tìm lỗi; health check đúng |
| K10.5 | PR có task, `Closes #`, requirement ID, cách test; không em-dash |

## 3. Mức độ của comment

| Mức | Nghĩa | Merge được không |
|---|---|---|
| 🔴 Chặn | Sai spec, mất hoặc sai dữ liệu, lỗ hổng bảo mật, làm hỏng bên khác | Không, phải sửa trước |
| 🟡 Nên sửa | Khó bảo trì, thiếu test, rủi ro nhỏ | Được, nếu ghi technical debt kèm người làm |
| ⚪ Góp ý | Ý kiến, cách viết khác | Được |

## 🔗 Liên kết kiến thức
- [[AGENTS|Project Rules]] §3m (quy trình review, ai được viết ở đâu)
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|Definition of Done]]
- [[technical-documents/git-flow/01-branching-model|Branching Model]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] (design chuẩn)
