---
id: CL-04
tags: [clarifications, assignment-requirements, search, rating, pps]
aliases: [CL-04, Room Search Requirement, Làm rõ PP-SEARCH-S02]
status: ✅ Đã trả lời
recorded: 2026-12-01
---
# 🔎 CL-04 - Room search phục vụ hai client: CP và Accommodation Provider

> [!abstract] Tóm tắt
> Giảng viên sửa **PP-SEARCH-S02**: room search của PP phục vụ **hai client**. Với request từ **Accommodation Provider**, kết quả có thêm **rating và comment** của provider. Với request từ **CP**, PP **không cần** trả rating và comment vì dữ liệu đó do CP quản lý. API với CP không đổi.

**Điều hướng:** ⬆ [[assignment-requirements/clarifications/00-index|Clarifications]] · [[AGENTS|Project Rules]]

## 1. Bối cảnh và requirement liên quan

Bản gốc PP-SEARCH-S02 chỉ nói "dữ liệu partner cần", gồm cả rating và bình luận ([[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS]]). Thông báo này tách rõ dữ liệu trả cho từng client. Requirement liên quan: PP-SEARCH-S02, PP-RATING-S01; ảnh hưởng gián tiếp PP-SEARCH-S01, PP-SEARCH-S03.

## 2. Câu hỏi

Không có - thông báo chủ động của giảng viên.

## 3. Kênh, ngày và người trao đổi

| Hạng mục | Giá trị |
|---|---|
| Người thông báo | Giảng viên khóa học (bản dán không ghi tên) |
| Kênh | Thông báo Canvas; requirement mới đã cập nhật trong Project Milestone 1 |
| Ngày thông báo | 2026-11-30 (theo tên file) |
| Ngày ghi nhận | 2026-12-01 |

## 4. Nội dung nguyên văn

> Dear Students,
>
> Consider the room searching in Provider Portal, requirement PP-SEARCH-S02. The room search is provided to two clients: the Customer Portal (CP) team and Accommodation Provider account holder searching for rooms, and see the ratings of the Provider Branch offering that room.
>
> For requests from CP, PP does not have to provide rating and comment back to CP, as those data are managed by CP. However, for Accommodation Providers, they will need to see the rating and comments of the Provider on their view.
>
> Therefore, I modified the **PP-Search-S02** as follows:
>
> _"Return the matched room and Accommodation Providers with summaries and detailed data needed by CP and/or Accommodation Providers._
>
> _For Room search requests made by Accommodation Providers, including applicable quantity, provider icon, services, rating, comments, and offered room types. Do not disclose unrelated private account data._
>
> _For Room search requests made by CP, including applicable quantity, provider icon, services, and offered room types. Do not disclose unrelated private account data."_
>
> This change should not affect your API design, as in the older version, PP are only required to provide information that CP needs, so if CP does not need ratings and comments, PP does not have to provide them.
>
> The new requirement is already uploaded in Project Milestone 1. If you have further question, feel free to post your questions on our [Discussion](https://rmit.instructure.com/courses/181252/discussion_topics/3258114 "Project Discussion").
>
> Warm Regards,

> [!note] Ghi chú định dạng
> Bản dán có dấu `_` nghiêng bị lệch ở đoạn requirement mới; đã đóng lại cho đúng ba đoạn trích. Câu chữ giữ nguyên.

## 5. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu |
|---|---|---|
| 1 | Hai client | Room search phục vụ CP (qua Kafka `rs.search.*`) **và** Accommodation Provider đã đăng nhập PP (qua Provider Web App) |
| 2 | Dữ liệu cho CP | Số lượng áp dụng, icon provider, dịch vụ, loại phòng. **Không bắt buộc** rating và comment; contract với CP không phải đổi |
| 3 | Dữ liệu cho provider | Như CP **cộng thêm rating và comment** của provider |
| 4 | Riêng tư | Cả hai client: không lộ dữ liệu tài khoản riêng tư không liên quan |

> [!warning] Điểm còn mơ hồ
> Câu đầu ghi "ratings of the **Provider Branch**", câu sau ghi "rating and comments of the **Provider**". Thiết kế hiện tính rating theo provider (D18-2, PQ-65). Chưa rõ giảng viên muốn theo branch hay theo provider; nên hỏi lại trước khi đổi ERD.
>
> ✅ Chốt 2026-12-02 (PQ-70, Tran Dinh Hai): rating theo **provider**; provider tìm thấy phòng của mọi provider, chỉ các trường công khai. Thiết kế hiện tại giữ nguyên.

## 6. Tác động

| Tài liệu hoặc bước | Tác động |
|---|---|
| D07, [[technical-documents/sdd/01-edge-security-resilience\|SDD Edge]] | Hiện "không có route cho Search"; cần route REST Gateway → Search có JWE cho provider |
| D08, [[technical-documents/c4/02-container-provider-portal\|C4 L2 Container]] | Thiếu cạnh Gateway → Search; cần luồng lấy comment (dữ liệu CP, qua Rating Service `rs.rating.reviews.*`) |
| D09, D12, D13 | Chưa có trang hoặc component tìm phòng cho provider |
| D04 Search, D01 baseline và ma trận truy vết | Sửa dòng PP-SEARCH-S02 thành hai client, ghi nguồn comment |
| D14 S4 | Thêm nhánh provider hoặc thêm sequence mới |
| Report M1 chương 1 | Trích CL-04 trong bảng deviation |

Trạng thái giữ **✅ Đã trả lời** cho tới khi các tài liệu trên được cập nhật.

## 🔗 Liên kết kiến thức

- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[assignment-requirements/forum-qna/discussion-05/03-interpretation|Discussion 05 Interpretation]] — search trả provider trước, phòng sau
- [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Discussion 07 Interpretation]] — thiết kế M1 phải bao mọi tính năng M2
