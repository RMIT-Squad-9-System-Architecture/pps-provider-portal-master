---
tags: [moc, clarifications, assignment-requirements, pps]
aliases: [Clarifications, Lecturer Clarifications, Làm rõ yêu cầu với giảng viên]
---
# Clarifications — Mục lục

> [!abstract] Phạm vi
> Lưu từng lượt hỏi – đáp với giảng viên để làm rõ yêu cầu assignment, SRS và rubric. Đây là nguồn bắt buộc phải đọc trước khi làm việc: câu trả lời đã có của giảng viên được ưu tiên hơn cách hiểu tự suy diễn từ bản gốc (AGENTS.md §3d).

**Điều hướng:** ⬆ [[assignment-requirements/00-index|Assignment Requirements]] · [[AGENTS|Project Rules]]

## 📚 Danh sách

| ID | Tài liệu | Chủ đề | Requirement liên quan | Trạng thái |
|---|---|---|---|---|
| CL-01 | [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement\|Bonus Feature Announcement]] | Thông báo của giảng viên: escrow, thông báo sự kiện favorite trong 2 tháng, FTS chuyển thành bonus (làm được cộng, không làm không trừ) | PP-MONEY-U01, PP-EVENT-U01, PP-EVENT-U02, PP-SEARCH-M01 (CP-MONEY-U04, CP-EVENT-U03, CP-SEARCH-M01) | 🔁 Đã áp dụng |
| CL-02 | [[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts\|Dùng Elasticsearch cho FTS]] | Giảng viên xác nhận được dùng Elasticsearch và cần giải thích lựa chọn | PP-SEARCH-M01 🎁 | 🔁 Đã áp dụng |
| CL-03 | [[assignment-requirements/clarifications/03-2026-11-30-c4-diagram-views\|Chia view cho sơ đồ C4]] | Được chia sơ đồ phức tạp thành nhiều view cùng level, có tổng quan trước, chia theo khối logic, giữ nguyên tên và nhãn | Sơ đồ C4 của M1 | 🔁 Đã áp dụng |
| CL-04 | [[assignment-requirements/clarifications/04-2026-11-30-room-search-requirement\|Room search cho CP và Provider]] | Thông báo chủ động: sửa PP-SEARCH-S02, room search phục vụ cả CP và Accommodation Provider; provider thấy thêm rating và comment, CP thì không cần | PP-SEARCH-S02, PP-RATING-S01 | ✅ Đã trả lời |

> [!note] Thông báo chủ động
> Ngoài lượt hỏi - đáp, folder này cũng lưu **thông báo chủ động** của giảng viên làm đổi cách hiểu requirement (ví dụ CL-01). Khi đó mục "Câu hỏi" ghi "Không có - thông báo chủ động".

## 📐 Quy ước ghi một lượt làm rõ

| Hạng mục | Quy tắc |
|---|---|
| Tên file | `NN-YYYY-MM-DD-<chu-de>.md` (ngày hỏi), `NN` tăng dần, không tái sử dụng |
| ID | `CL-NN`, ghi ở frontmatter `id:` và cột ID của bảng trên |
| Khung note | Frontmatter → H1 → `[!abstract]` → điều hướng → nội dung → `## 🔗 Liên kết kiến thức` |
| Nội dung bắt buộc | Bối cảnh & requirement ID liên quan · Câu hỏi (nguyên văn) · Kênh, ngày hỏi/đáp, người hỏi · Câu trả lời (nguyên văn) · Cách hiểu đã chốt · Tác động (tài liệu/thiết kế cần cập nhật) |
| Trạng thái | ⏳ Chờ trả lời · ✅ Đã trả lời · 🔁 Đã áp dụng (tài liệu liên quan đã cập nhật) |

- Câu hỏi và câu trả lời giữ **nguyên văn** (không diễn giải lại); phần "Cách hiểu đã chốt" mới là diễn giải của nhóm.
- Không lưu thông tin cá nhân hay tin nhắn riêng tư không liên quan đến yêu cầu.

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]] — thread forum với giảng viên, cùng mức ưu tiên với Clarifications
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi#Các điểm bất thường trong bản gốc|PP SRS — điểm bất thường]]
- [[communications-chanel/00-index|Communications Channel]]
