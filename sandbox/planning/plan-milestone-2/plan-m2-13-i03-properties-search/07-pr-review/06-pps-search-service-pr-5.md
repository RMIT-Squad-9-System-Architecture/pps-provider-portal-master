---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, code-review, pps]
domain: I03
status: Draft
created: 2026-12-26
updated: 2026-12-27
---
# 📝 PLAN-M2-13 - I03 Comment pps-search-service#5

> [!abstract] TL;DR
> 1 comment nên sửa, 2 góp ý. Cả 3 đã đăng lên PR.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-search-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5), commit `e1a11b5`, đối chiếu lại 2026-12-27 ở `37d0294` và `ea343d8` (chia nhóm `domain`) |
| Task | S5-34 đến 37, 52 |
| Đã đọc | Code chính của luồng nhận event, tìm kiếm, trả lời CP; migration; cấu hình. Vài lớp phụ và test chỉ đọc lướt |
| Điểm ổn | Bỏ event cũ theo `sourceVersion`. Mỗi shard một consumer group. Tham số SQL đều được bind. Gửi trả lời xong mới xác nhận đã đọc. Ngoài khoảng ngày Booking đã gửi thì không báo còn phòng, đúng Kafka catalog. Elasticsearch hỏng vẫn tìm được |
| Chưa kiểm | Không tự chạy test; dựa vào CI xanh. Chưa chạy trên server |

## Comment

| Mã    | File:dòng                                                       | Khía cạnh | Mức        | Vấn đề                                                                                                                                                                                                                               | Đề xuất sửa                                                                                                                                                                                   | Link PR                                                                                                         | Trạng thái                                  | Reply của Tran Dinh Hai | Approve |
| ----- | --------------------------------------------------------------- | --------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- | ------------------------------------------- | ----------------------- | ------- |
| ✅ RC-01 | `SearchRepository.java:209-215`, `CpRequestListener.java:84-88` | K7 | 🟡 Nên sửa | Chỉ một phòng có dữ liệu giảm giá sai là cả lượt tìm hỏng. CP nhận `INVALID_REQUEST` dù yêu cầu của họ đúng, và tin đó bị đưa vào chỗ cách ly như tin sai. Tên trường ở đây đang đúng Kafka catalog; chỗ phải đổi tên là Catalogue#4 | Kiểm `discountPolicy` ngay lúc nhận event, sai thì đưa event đó vào `.dlt`. Khi tìm, gói không đọc được thì coi như không giảm giá và ghi log. Lỗi dữ liệu của PP không trả `INVALID_REQUEST` | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5#discussion_r5060352421) | **Đã sửa** ([`37d0294`](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/commit/37d0294)), tên trên PR là I03-RC10 | Anh sửa cả hai chỗ: tin có gói sai mẫu vào `.dlt`; gói đã lưu mà không đọc được thì phòng vẫn hiện, chỉ mất phần giảm giá. Có test cho cả hai.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5#discussion_r5064955658), 2026-12-27) | ✅ Đạt. Event giảm giá sai được đưa vào `.dlt`, một giảm giá hỏng không còn làm lỗi cả danh sách, đã có test. ([Approve](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5#discussion_r5065332082), 2026-12-27) |
| ✅ RC-02 | `SearchService.java:103-157` | K2 | ⚪ Góp ý | Hàm `page` dài hơn 50 dòng, làm 5 việc cùng lúc nên khó đọc. Không sai | Tách `ProviderQuery` và `summaries`; giữ trả rỗng khi không có provider và giữ thứ tự kiểm lỗi | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5#discussion_r5060344807) | **Đã sửa** ([`37d0294`](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/commit/37d0294)), tên trên PR là I03-RC09 | Anh tách như em đề xuất. Danh sách provider rỗng thì trả rỗng ngay, thứ tự kiểm lỗi giữ nguyên.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5#discussion_r5064954590), 2026-12-27) | ✅ Đạt. Hàm `page` đã tách thành các bước nhỏ, có test giữ đúng thứ tự báo lỗi. ([Approve](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5#discussion_r5065331895), 2026-12-27) |
| ✅ RC-03 | Thư mục `service/`, `MessageQuarantine.java` | K2 | ⚪ Góp ý | Nhận xét về module architecture: 13 file trong `service`, chỉ `SearchService` là Service. `MessageQuarantine` tự viết SQL ngoài tầng `repository` | Tách `helper`, `worker`, `dto` ngang hàng với `service`; chuyển SQL sang `repository` | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5#issuecomment-8092530590) | **Đã sửa** ([`37d0294`](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/commit/37d0294)), tên trên PR là I03-RC11 | Anh chia folder như em đề xuất, SQL của `MessageQuarantine` đã chuyển sang `repository`.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5#issuecomment-8114208145), 2026-12-27) | ✅ Đạt. Folder đã chia giống Catalogue, phần đọc ghi database của quarantine đã về repository. ([Approve](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5#issuecomment-8116059965), 2026-12-27) |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/08-technical-debt|Nợ kỹ thuật I03]]
