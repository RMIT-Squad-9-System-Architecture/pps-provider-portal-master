---
id: HO-M2-11
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 QA-10 - RC-02 của Account: vì sao vài logo nhỏ có thể làm sập đăng nhập?

> [!abstract] TL;DR
> File ảnh nhỏ có thể nở thành 160 MB khi mở ra. Bốn ảnh như vậy cùng lúc vượt quá RAM của Account và làm bản đó tắt. Sửa bằng cách thu nhỏ ngay lúc đọc và mỗi lúc chỉ xử lý một ảnh.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-09-account-rc-01|QA-09]]

**PR:** [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4) · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-10-account-rc-02.excalidraw]]

> [!tip] Cách nhớ
> File ảnh giống **lều gấp**: lúc gấp thì nhỏ, bung ra mới thấy to. Code hiện tại chỉ giới hạn cỡ lúc gấp (5 MB) và cho bung nhiều cái cùng lúc trong một phòng nhỏ.

> [!question] Vì sao lại là 4 ảnh? Mỗi người chỉ có một logo mà
> Đúng, mỗi provider chỉ có một logo, và các ảnh **không bị ghép vào nhau**. "4 ảnh" là 4 lần upload riêng, tình cờ hoặc cố ý diễn ra **cùng một lúc**: có thể là 4 provider khác nhau, hoặc một người gửi 4 request liền nhau. Mọi request đều do cùng một service xử lý nên dùng chung một phần RAM.

## 2. Vì sao file nhỏ mà tốn nhiều RAM

- File PNG hay JPEG là dữ liệu đã nén. Ảnh một màu nén được rất nhỏ.
- Muốn thu nhỏ ảnh, code phải mở nó ra. Mỗi điểm ảnh lúc đó tốn 4 byte (đỏ, xanh lá, xanh dương, độ trong suốt).
- Code cho phép tới 40 triệu điểm ảnh, nên một ảnh tốn tới 40 triệu x 4 byte = **160 MB**.

## 3. Luồng code

Đường dẫn tính từ `src/main/java/com/roomscanner/pps/account/profile/`.

| Bước | Code | Việc |
|---|---|---|
| 1 | `ProviderController.java:30` | Nhận file từ `PUT /logo` |
| 2 | `LogoService.java`, hàm `read()` | Kiểm file tối đa 5 MB, đúng loại, tối đa 40 triệu điểm ảnh |
| 3 | `LogoService.java:166`, `reader.read(0)` | **Mở ảnh nguyên cỡ. RAM tăng vọt ở đây** |
| 4 | `LogoService.java:71`, `square()` | Cắt vuông, thu về 256 x 256 |
| 5 | `LogoService.java:72` | Nén WebP rồi lưu lên R2 |

Không bước nào giới hạn số ảnh được mở cùng lúc.

## 4. Vì sao cả Account tắt

| Thông số | Giá trị | Nằm ở |
|---|---|---|
| RAM của container | 768 MB | `pps-deploy`, `machines/m1/compose.yaml:15` |
| Phần Java được dùng | 75%, khoảng 576 MB | `Dockerfile:29` |
| Khi hết RAM | Tắt cả service | `Dockerfile:29`, `ExitOnOutOfMemoryError` |

Đăng nhập, refresh và upload logo chạy chung một service, nên upload làm sập thì đăng nhập cũng bị ảnh hưởng. Account chạy 2 bản, ở Máy 1 và Máy 2: một bản tắt thì bản kia vẫn nhận đăng nhập, nhưng gửi tiếp vài ảnh sang bản kia thì cả hai cùng tắt và không ai đăng nhập được. Docker tự bật lại, nhưng gửi lại file thì lại sập. Giới hạn 30 lần upload mỗi 60 giây không ngăn được, vì chỉ cần vài ảnh cùng lúc.

## 5. Kết quả chạy thử

Chương trình Java nhỏ, cùng mức RAM 576 MB, dùng cách đọc giống `LogoService`:

| Số ảnh mở cùng lúc | Cách đọc | Mỗi ảnh tốn | Kết quả |
|---|---|---|---|
| 1 | Nguyên cỡ | 160 MB | Chạy được |
| 3 | Nguyên cỡ | 160 MB | Chạy được |
| **4** | Nguyên cỡ | 160 MB | **Hết RAM, chương trình tắt** |
| 4 | Thu nhỏ lúc đọc | 0,7 MB | Chạy được |

> [!warning] Giới hạn của phép thử
> Đây không phải Account thật và không chạy trong container. Account thật còn dùng RAM cho việc khác, nên có thể sập với ít ảnh hơn. Mới thử với PNG.

## 6. Cách sửa

| Việc | Tác dụng | Lệch spec không |
|---|---|---|
| Thu nhỏ lúc đọc, bằng `setSourceSubsampling` | Không phải giữ ảnh nguyên cỡ trong RAM | Không, kết quả vẫn là 256 x 256 WebP |
| Mỗi lúc chỉ xử lý 1 ảnh, chờ quá vài giây thì trả `503` | Chặn cộng dồn RAM, kể cả khi định dạng ảnh không thu nhỏ được lúc đọc | Không, dùng mã `SERVICE_UNAVAILABLE` có sẵn |
| ~~Hạ giới hạn 40 megapixel~~ | | Có, D19 ghi 40 megapixel. Không làm |

- **Mẫu có sẵn:** `ImageProcessor.java` của [pps-catalogue-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4) đã thu nhỏ lúc đọc và khóa để mỗi lúc chỉ xử lý một ảnh.
- **Test phải sửa:** `LogoServiceTests.java:69` đang mong ảnh đọc ra vẫn rộng 8000.
- **Test cần thêm:** upload nhiều ảnh 40 megapixel cùng lúc mà service vẫn chạy.

Comment gốc: RC-02 trong [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/05-pps-account-service-pr-4|review Account#4]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Luồng ảnh]]
