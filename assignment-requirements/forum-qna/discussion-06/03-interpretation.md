---
tags: [forum-qna, data-model, teamwork, interpretation, pps]
aliases: [Discussion 06 Interpretation]
---
# 🧭 Discussion 06 — Cách hiểu đã chốt và tác động

> [!abstract] Tóm tắt
> Giảng viên đã trả lời nên đây là **requirement** (AGENTS §3e). Squad data model là **một bản gộp CP + PP, giống hệt nhau** trong bài nộp của hai team (bổ sung cho Forum D01 Q4). Nếu CP trễ, PP phải có bằng chứng: deadline tích hợp ghi trong report và ghi chú bị block trong biên bản stand-up ngay trước và đúng ngày deadline.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-06/00-index|🏠 Discussion 06]] · ← Prev [[assignment-requirements/forum-qna/discussion-06/02-answers|Answers]]

## 1. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu | Căn cứ (nguyên văn) | Requirement |
|---|---|---|---|---|
| 1 | Số bản và nội dung | Mỗi team nộp một squad data model; bản của PP và CP phải **giống nhau** (cùng ký hiệu, cùng nội dung). Khác nhau thì bị đánh giá teamwork | *"Every team submits one squad data model. I expect this data model to be the same on both teams"* | M1-D01, Forum D01 Q4 |
| 2 | Khi team kia trễ | Report M1 phải ghi **deadline** PP đã giao cho CP để tích hợp data model | *"document in your report the deadline that you gave to the other team"* | M1-D01, report M1 |
| 3 | Bằng chứng block | Biên bản Bi-weekly Stand-up **ngay trước và đúng ngày** deadline phải ghi CP đang block việc của PP. Không ghi thì coi như PP chấp nhận trễ và vẫn bị trừ teamwork nếu không xong | *"take a look into your Bi-weekly Standup Meeting Minutes right before and on that deadline date"* | TW-S01, TW-S04 (Forum D02: biên bản phải ở GitHub Project) |

## 2. Tác động

| Tài liệu / việc | Hành động |
|---|---|
| Squad data model (D04, phần gộp CP + PP) | Chốt một file chung với CP; hai team nộp cùng một ảnh/file. Kiểm tra bản của CP và PP khớp trước khi nộp |
| Report M1 (`templates/05-milestone-1-report-template/`) | Thêm một đoạn ghi deadline tích hợp data model đã giao cho CP (và ngày CP giao thực tế), trích `Forum D06` |
| Biên bản stand-up (GitHub Project, cột Documentation) | Nếu CP chưa giao đúng hạn: ghi rõ "blocked by CP - squad data model" trong biên bản trước và đúng ngày deadline |
| Board GitHub Project | Nên có issue riêng "Squad data model - tích hợp với CP" có deadline, để làm bằng chứng |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Discussion 01 Interpretation]] — ký hiệu thống nhất, data model gộp
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Discussion 02 Interpretation]] — biên bản phải đăng trên GitHub Project
