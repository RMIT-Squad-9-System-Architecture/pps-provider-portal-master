---
tags: [meeting-minutes, pps, retrospective]
aliases: [Sprint 1 Retrospective 2026-11-30, Sprint 1 Retro]
date: 2026-11-30
time: "[CẦN ĐIỀN]"
meeting-type: Retrospective
channel: "[CẦN ĐIỀN]"
milestone: Milestone-1
sprint: Sprint 1
facilitator: Luong Chi Bach
note-taker: Luong Chi Bach
github-board-uploaded: true
---
# 📝 Sprint 1 Retrospective - 2026-11-30

> [!abstract] Tóm tắt
> Phần đầu của buổi họp gộp 30/11 (Sprint 1 Retro + Sprint 2 Planning): ghép task và audit kết quả design của Sprint 1. Tài liệu tồn đọng của anh Hải đã giải quyết; D08 và D10 đã thêm link tới diagram và D08 đã chỉnh readability ngay trong buổi họp; System Context diagram còn lệch title và transition chưa in đậm, chuyển thành task S2-34. Việc chưa xong của Sprint 1 chuyển sang Sprint 2. Phần planning ghi ở [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/01-2026-11-30-sprint-planning|Sprint 2 Planning - 2026-11-30]].

**Điều hướng:** [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/00-index|🏃 Sprint 1]] · [[pps-provider-portal-master/meeting-minutes/00-index|🏠 Meeting Minutes]] · ← Prev [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/04-2026-11-28-team-meeting|Team Meeting - 2026-11-28]] · Next → [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/01-2026-11-30-sprint-planning|Sprint 2 Planning - 2026-11-30]]

## 1. Thông tin cuộc họp

| Hạng mục | Nội dung |
|---|---|
| Ngày / giờ | 2026-11-30, [CẦN ĐIỀN: HH:mm-HH:mm] |
| Loại họp | Retrospective (Sprint 1), họp gộp với Sprint 2 Planning |
| Kênh | [CẦN ĐIỀN] |
| Có mặt | [CẦN ĐIỀN: xác nhận] 1. Luong Chi Bach (s4029308)<br>2. Tran Nhat Minh (s3977767)<br>3. Tran Dinh Hai (s4041605) |
| Vắng (lý do) | [CẦN ĐIỀN] |
| Chủ trì / Thư ký | Luong Chi Bach (s4029308) / Luong Chi Bach (s4029308) |

## 2. Agenda

1. Ghép task và audit kết quả design Sprint 1 (PART 1, mục 0 → 4)

## 3. Stand-up: Did / Do / Blocks

Không (buổi Retrospective, không phải stand-up).

## 4. Nội dung thảo luận

Ghi raw theo nội dung ghi nhận trong buổi họp:

**PART 1: GHÉP TASK và audit results + planning**

0-giải quyết tài liệu của a Hải (các vấn đề tồn đọng) (Đã giải quyết) (X)

1-system context diagrams, titles bị lệch. transitions nối giữa Shared PMS và Partner Squad Room Scanner có cái chưa in đậm. cả các transitions khác cũng chưa có. check và re-format

3- cần link từ d08 đến diagrams (trong tài liệu) để tăng tracability (tương tự với các tài liệu designs khác) (tương tự Tương tự D10 chưa có link đến output diagrams thì cần phải tracabilities trong tài liệu) (X) (DONE GIẢI QUYẾT NGAY TRONG CUỘC HỌP)

4- Backend Container (D08) cần improve một số điểm để improve readability. (X) (DONE GIẢI QUYẾT NGAY TRONG CUỘC HỌP)
- Cân nhắc breakdown thành nhiều views.
- Nền shade tối nhưng chữ trong từng  ô lại cũng màu tối --> khó đọc khó nhìn

## 5. Quyết định

| # | Quyết định | Người đề xuất | Trạng thái | Rationale liên quan |
|---|---|---|---|---|
| 1 | Tài liệu tồn đọng của anh Hải: đã giải quyết (mục 0) | N/A | Đã chốt | - |
| 2 | D08, D10 (và các tài liệu design khác) phải có link tới diagram đầu ra để tăng traceability (mục 3) | N/A | Đã chốt, đã làm trong buổi họp | - |
| 3 | D08 cải thiện readability: cân nhắc tách nhiều view; sửa chữ tối trên nền tối (mục 4) | N/A | Đã chốt, đã làm trong buổi họp | - |
| 4 | System Context diagram: check và re-format title, transition (mục 1) | N/A | Đã chốt, chuyển thành task S2-34 | - |
| 5 | Việc chưa xong của Sprint 1 chuyển sang Sprint 2 trên GitHub Project | Luong Chi Bach | Đã chốt (cập nhật board 2026-11-30) | - |

## 6. Action items

| # | Việc cần làm | Người phụ trách | Deadline | Effort | GitHub task |
|---|---|---|---|---|---|
| 1 | Re-format System Context diagram: title lệch, transition Shared PMS ↔ Partner Squad RoomScanner và các transition khác in đậm | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [#110](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/110) (S2-34) |
| 2 | Chuyển các task Sprint 1 chưa xong sang Sprint 2 | Luong Chi Bach | 2026-11-30 | 0.5 h | Xem §8 |

## 7. Blockers cần escalate

Không.

## 8. Hậu kiểm

- [x] Upload biên bản lên GitHub Project Board trong vòng 24 giờ (TW-S04), đổi `github-board-uploaded: true` - [#115](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/115). Board chưa có cột "Retrospective Meeting" (Forum D02 §3d) nên tạm đặt cột Documentation
- [x] Tạo/cập nhật GitHub task cho mọi action item (assignee, deadline, effort) - S2-34 còn thiếu owner, deadline
- [x] Ghi rationale vào `design-rationales/` nếu có quyết định kỹ thuật: không có quyết định kỹ thuật mới
- [x] Thêm biên bản vào [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/00-index|Sprint 1 index]]
- [x] Task Sprint 1 chưa Done đã đổi field Sprint sang Sprint 2 trên board (2026-11-30); S1-12 (#16), S1-13 (#17) Done theo biên bản này
- [x] Dọn board: đóng 23 issue trùng hoặc lỗi thời (có comment trỏ sang issue chính), archive các issue không làm; chi tiết ở [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog#3.5. Task carry-over và task mới (2026-11-30)|Sprint 2 Backlog §3.5]]

## 🔗 Liên kết kiến thức
- [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/00-index|Sprint 1 - Meeting Minutes]]
- [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/01-2026-11-30-sprint-planning|Sprint 2 Planning - 2026-11-30]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog|PLAN-M1-01 Sprint 1 Backlog]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 System Design Walkthrough]]
- [[communications-chanel/01-communication-channels|Communication Channels]]
