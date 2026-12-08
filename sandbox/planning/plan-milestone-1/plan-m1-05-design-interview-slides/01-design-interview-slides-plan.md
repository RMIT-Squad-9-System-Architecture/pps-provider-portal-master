---
id: PLAN-M1-05
tags: [planning, milestone-1, presentation, interview, slides, pps]
aliases: [Design Interview Slides Plan]
---
# 🎤 PLAN-M1-05 - Kế hoạch slide Architecture Interview

> [!abstract] TL;DR
> Deck 15 slide chính (S00 → S14) + 4 slide backup trình bày design Provider Portal, **chia đúng 4 phần của tiêu chí Presentation** (Architecture, Feature support, Data model, System quality). Mỗi slide dùng lại hình đã xuất cho report, có người phụ trách trả lời. Hiện chỉ làm **mock nội dung**; slide sinh sau khi người dùng duyệt mock và chốt PQ-501 → PQ-506.

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-05-design-interview-slides/00-index|🏠 PLAN-M1-05]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-05-design-interview-slides/02-slide-content-mock|Slide Content Mock]]

## 1. Mục tiêu

| # | Mục tiêu | Đo bằng |
|---|---|---|
| G1 | Đạt dải **Good (4 → 3.2 điểm)** của tiêu chí Presentation | Mỗi ý 1) → 4) của rubric có ít nhất một slide và một người nói được |
| G2 | **Không thành viên nào bị trừ điểm** vì không trả lời được câu hỏi kỹ thuật | Mỗi mảng design có owner + người dự phòng; ai cũng nắm được slide tổng quan |
| G3 | Nói rõ cái giá và hạn chế, không chỉ ưu điểm | Có slide limitation riêng lấy từ D17 |
| G4 | Nói đúng trạng thái: đã chốt hay còn đề xuất | Mỗi quyết định ghi nguồn (rationale / PQ) trong ghi chú người nói |

> [!warning] Nhắc lại rubric
> *"Members who CANNOT answer the technical questions from the Lecturer will be considered as not participating in the development of the related technical feature."* - nên slide là **bản đồ để trả lời câu hỏi**, không phải bài thuyết trình dài.

## 2. Bài học từ progress meeting 2026-11-27

Theo [[meeting-minutes/sprint-1-22-11-2026/03-2026-11-27-lecturer-progress-meeting|biên bản họp giảng viên]]: thầy đánh giá quản lý ổn, nhưng **phần trình bày cần xem lại vì team không biết trước nội dung thầy cần**.

| Lần trước | Lần này |
|---|---|
| Dàn ý do team tự chọn (tiến độ, workflow repo, agent) | Dàn ý **lấy thẳng từ 4 ý của rubric Presentation** |
| Phần design để cuối, đang làm dở | Design là toàn bộ nội dung; workflow/teamwork chỉ nếu thầy hỏi (backup) |
| Nhiều chữ | Mỗi slide 1 thông điệp + 1 hình; chi tiết để trong ghi chú người nói |

## 3. Cấu trúc deck theo rubric

```mermaid
flowchart TB
    O["Mở đầu<br/>S00 Title · S01 Agenda và rubric map"]
    A["Phần A - System Architecture Justification<br/>S02 Context · S03 Service decomposition · S04 Backend container · S05 Edge và security · S06 Frontend"]
    B["Phần B - Feature Support<br/>S07 Booking component · S08 Catalogue component · S09 Feature flows"]
    C["Phần C - Data Model Justification<br/>S10 Data model per service · S11 Storage strategy"]
    D["Phần D - System Quality Justification<br/>S12 Quality matrix · S13 Limitations và hướng xử lý"]
    E["Kết · S14 Summary và Q&A"]
    X["Backup<br/>B1 Deployment M2 · B2 Bonus features · B3 Integration CP/PMS · B4 Teamwork"]
    O --> A --> B --> C --> D --> E
    E -.-> X
    style A fill:#1F618D,stroke:#154360,color:#ffffff
    style B fill:#1E8449,stroke:#145A32,color:#ffffff
    style C fill:#935116,stroke:#6E3B0E,color:#ffffff
    style D fill:#6C3483,stroke:#4A235A,color:#ffffff
    style X fill:#f4ecf7,stroke:#6C3483,color:#1a1a1a
```

| Ý rubric Presentation | Slide | Nguồn chính |
|---|---|---|
| 1) System Architecture Justification | S02 → S06 | D02, D03, D07, D08, D09 · Rationale 02, 07 · FE rationale 02 |
| 2) Feature Support Explanation | S07 → S09 | D10, D20, D14 · Rationale 08, 10, 15 |
| 3) Data Model Justification | S10 → S11 | D04, D05 · Rationale 03, 04, 06 |
| 4) System Quality Justification | S12 → S13 | D17 · Rationale 13 |

### Phân bổ thời gian đề xuất (giả định 10 phút nói, chờ PQ-501)

```chart
type: pie
labels: [Mở đầu, A - Architecture, B - Feature support, C - Data model, D - Quality, Kết]
series:
  - title: Phút
    data: [0.5, 3.5, 2.5, 1.5, 1.5, 0.5]
width: 50%
```

## 4. Ràng buộc

| # | Ràng buộc | Nguồn |
|---|---|---|
| C1 | Nội dung kỹ thuật **chỉ lấy từ PLAN-M1-02 và report M1 đã viết**, không thêm quyết định mới | AGENTS §3g (cùng nguyên tắc với report) |
| C2 | Sơ đồ C4 dùng **đúng SVG/PNG Excalidraw chính thức** trong `technical-documents/c4/`, không vẽ lại bằng Mermaid | AGENTS §3a |
| C3 | Backend component #2 là **Catalogue (D20)**, không phải PMS Integration (D11) | Rationale 15, Forum D07 |
| C4 | Bonus feature ghi nhãn 🎁 | AGENTS §3b mục 5, CL-01 |
| C5 | Điểm còn là đề xuất phải nói là đề xuất | AGENTS §1, D17 §9 |
| C6 | Chữ trên slide viết tiếng Anh (khớp report), ghi chú/plan viết tiếng Việt | Giả định, chờ PQ-504 |

## 5. Các bước làm

| Bước | Việc | Đầu ra | Trạng thái |
|---|---|---|---|
| 1 | Đọc rubric, D02 → D20, rationale, D17 | Danh sách nguồn ở §3 | 🟢 Xong 2026-12-05 |
| 2 | **Mock nội dung từng slide** + ngân hàng câu hỏi | [[sandbox/planning/plan-milestone-1/plan-m1-05-design-interview-slides/02-slide-content-mock\|02 Mock]] | 🟢 Xong 2026-12-05 |
| 3 | Người dùng duyệt mock, chốt PQ-501 → PQ-506 | Mock đã sửa | ⏳ Chờ |
| 4 | Chọn hình: lấy SVG/PNG "for-report" của C4 và hình F-xx của report | Thư mục `assets/` của bài trình bày | ⚪ |
| 5 | Sinh slide + script | `documents/presentations/m1-design-interview/` | ⚪ Chỉ làm khi được yêu cầu |
| 6 | Tập dượt: mỗi người trả lời 3 câu ngẫu nhiên trong ngân hàng câu hỏi | Ghi chú lỗi | ⚪ |
| 7 | Tạo handoff, cập nhật status tracking | HO-M1-NN | ⚪ |

## 6. Checklist nghiệm thu (cho bước sinh slide)

- [ ] 4 ý rubric Presentation đều có slide và người nói
- [ ] Mỗi slide một thông điệp chính, ≤ 5 gạch đầu dòng
- [ ] Mọi sơ đồ C4 là bản Excalidraw chính thức, đọc được khi chiếu
- [ ] Mọi con số (7 service, 15 PostgreSQL, 10 VM, 24 điểm D17…) khớp tài liệu nguồn tại thời điểm sinh
- [ ] Điểm đề xuất / đã chốt nói đúng
- [ ] Mỗi mảng có owner + backup, đã tập câu hỏi trong ngân hàng
- [ ] Không có slide về workflow repo/agent trong phần chính

## 🔗 Liên kết kiến thức
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 System Design Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/01-quality-attributes-walkthrough|D17 Quality Attributes Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-03-progress-meeting-slides/01-progress-meeting-slides-plan|PLAN-M1-03 Progress Meeting Slides Plan]]
- [[sandbox/planning/plan-milestone-1/plan-m1-05-design-interview-slides/03-pending-questions/00-index|PLAN-M1-05 Pending Questions]]
