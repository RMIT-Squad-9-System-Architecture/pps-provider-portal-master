---
tags: [forum-qna, frontend, headless, interpretation, pps]
aliases: [Discussion 08 Interpretation]
---
# 🧭 Discussion 08 — Cách hiểu đã chốt và tác động

> [!abstract] Tóm tắt
> Giảng viên đã trả lời nên đây là **requirement** (AGENTS §3e), dù người hỏi là nhóm khác. Được dùng thư viện UI có sẵn (Radix, Base UI, ShadCN) để style hoặc tái dùng cấu trúc HTML. Điều bắt buộc vẫn giữ: headless component phải để Business UI Component tùy biến được theo ngữ cảnh trang. Thiết kế D13 hiện tại đã khớp, không phải sửa.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-08/00-index|🏠 Discussion 08]] · ← Prev [[assignment-requirements/forum-qna/discussion-08/02-answers|Answers]]

## 1. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu | Căn cứ (nguyên văn) | Requirement |
|---|---|---|---|---|
| 1 | Thư viện UI | Được cài Radix, Base UI, ShadCN... để style hoặc tái dùng cấu trúc HTML; không bắt buộc tự viết mọi thứ | *"You can use existing UI library, including ShaDCN, to decorate or reuse certain HTML construct"* | FE-U01, FE-U02 |
| 2 | Ràng buộc của headless | Headless component phải để Business UI Component **tùy biến theo ngữ cảnh trang**: hành vi nằm ở headless, phần hiển thị do component nghiệp vụ của từng trang quyết định | *"your Headless Component must enable Business UI Components 'to be customized for the page context'"* | FE-U02, ARCH-D03 |

## 2. Tác động

| Tài liệu / việc | Tác động | Mức |
|---|---|---|
| D13, [[technical-documents/c4/07-component-headless\|C4 07]] | `useHeadlessTable` tự viết vẫn hợp lệ; không phải sửa | 🟢 Không đổi |
| [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale\|FE rationale]] F3, [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale\|rationale 03]] H | Đã ghi "thư viện có sẵn dùng được" và lý do tự viết; nên trích thêm `Forum D08` | 🟢 Thấp |
| Report M1 chương 6 | Phần giải thích headless nên nêu rõ cách Business UI tùy biến theo trang | 🟡 Trung bình |
| Code M2 | Có thể dùng ShadCN/Radix cho dialog, select, popover... mà không vi phạm FE-U02 | 🟢 Thấp |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Discussion 07 Interpretation]] — report phải bao mọi tính năng của M2
