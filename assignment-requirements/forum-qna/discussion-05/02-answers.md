---
tags: [forum-qna, search, pms, room, pps]
aliases: [Discussion 05 Answers]
---
# 💬 Discussion 05 — Answers

> [!abstract] Tóm tắt
> Câu trả lời nguyên văn của giảng viên: PP cung cấp cho CP danh sách provider và phòng của họ, CP tự quyết cách hiển thị; kết quả search liệt kê **provider trước**, chọn provider mới xem phòng; **PMS bắt buộc ở Ultimo**; "quantity" là **số phòng trống của một loại phòng**.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-05/00-index|🏠 Discussion 05]] · ← Prev [[assignment-requirements/forum-qna/discussion-05/01-questions|Questions]] · Next → [[assignment-requirements/forum-qna/discussion-05/03-interpretation|Interpretation]]

> [!note] Ghi chú định dạng
> Chỉ sửa định dạng Markdown (tách đoạn, tiêu đề theo câu hỏi, blockquote trích câu hỏi); câu chữ giữ nguyên văn, kể cả lỗi gõ như "PP-SEARCH-02", "the the".

## Nội dung nguyên văn

Hi An,

### 1. Search results

> **Could you please clarify what the search results are intended to return?**

For PP-SEARCH-S01, your team is required to provide the CP team the list of accommodation providers and their rooms. How those data are rendered? It is the CP's decision ;) PP-SEARCH-02 requires the data about a provider that you need to share; PP-SEARCH-03 is when the the CP needs all available rooms of a Provider from you.

There is a reason why we only shows the providers instead of the rooms. Imagine the case where the customer want to search all rooms for 2 people with a price from 50 to 100 USD a night. They do not concern whether it is a bunk-bed, single-room, or double bedroom, they only need the accommodation(s) to host 2 people, suppose you have a hotel with 10 types of room matching this type (searching for rooms in Munich you will see that there are different type of bunk-bed rooms: 10-bed, 8-bed, 6-bed men, 6-bed women, etc.), thus, showing all those rooms at once can distract users, especially when the Provider has only a medium rating but 12 matched room types. Therefore, if you look into sites like agoda or booking.com, they list the providers first with the rating and price range. The users can filter their room types, so if they like that provider, they will click it and explores different room options. Perhaps when the customer only plan for a bunk-bed, but after seeing a single bed price is not much higher, they may book for it ;)

### 2. PMS

> **Does this mean this is a bonus thing or will we get penalty if we do not do it?**

PMS is a mandatory features for Ultimo, that's why it is an "advanced requirements", I think AI can help you build microservice, but a solid PMS, we will see ;)

### 3. Quantity

> **We are also unsure what "quantity" in "Each listing represents a room with a quantity" mean.**

The quantity refers to the number of rooms available for a room type. E.g., if the quantity of a "Princess Single Bed Room" is 10, the Provider has 10 "Princess Single Bed Room" free rooms.

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-05/01-questions|Questions]]
- [[assignment-requirements/forum-qna/discussion-05/03-interpretation|Interpretation]]
