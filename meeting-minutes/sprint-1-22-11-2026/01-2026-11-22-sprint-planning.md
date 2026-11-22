---
tags: [meeting-minutes, pps, sprint-planning]
aliases: [Sprint Planning 2026-11-22, Sprint 1 Planning]
date: 2026-11-22
time: "[CẦN ĐIỀN: HH:mm–HH:mm]"
meeting-type: Sprint Planning
channel: Microsoft Teams
milestone: Milestone-1
sprint: Sprint 1
facilitator: Luong Chi Bach
note-taker: Luong Chi Bach
github-board-uploaded: false
---
# 📝 Sprint Planning — 2026-11-22

> [!abstract] Tóm tắt
> Buổi Sprint Planning Sprint 1: chốt nhịp họp theo sprint (1 sprint = 1 tuần), brief repo và cách làm việc, nêu các điểm ambiguity trong requirement, bàn hướng hosting và thực hành Kubernetes. Kết quả là 5 action item cho tuần tới: chọn quốc gia làm dữ liệu hành chính, tìm VPS provider, mock service luyện Kubernetes, draft Design + Data Modeling đầu tiên, và mail các vấn đề gửi thầy.

**Điều hướng:** [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/00-index|🏃 Sprint 1]] · [[pps-provider-portal-master/meeting-minutes/00-index|🏠 Meeting Minutes]] · ← Prev: Không (buổi đầu tiên)

## 1. Thông tin cuộc họp

| Hạng mục | Nội dung |
|---|---|
| Ngày / giờ | 2026-11-22, [CẦN ĐIỀN: HH:mm–HH:mm] |
| Loại họp | Sprint Planning (Sprint 1) |
| Kênh | Microsoft Teams — PPS Channel |
| Có mặt | 1. Luong Chi Bach (s4029308)<br>2. Tran Nhat Minh (s3977767)<br>3. Tran Dinh Hai (s4041605) |
| Vắng (lý do) | Không |
| Chủ trì / Thư ký | Luong Chi Bach (s4029308) / Luong Chi Bach (s4029308) |

## 2. Agenda

1. Thống nhất lịch Sprint Planning, Sprint Meeting
2. Brief cho mọi người về repo, cách làm việc
3. Discussions về các điểm ambiguity trong requirement
4. Discussions về việc hosting sau này
5. Thực hành Kubernetes

## 3. Stand-up: Did / Do / Blocks

Không (buổi Sprint Planning, không phải stand-up).

## 4. Nội dung thảo luận

Ghi raw theo nội dung ghi nhận trong buổi họp:

1. **Thống nhất lịch.** Chốt lịch Sprint Planning, Sprint Meeting. (X) → Chốt là làm vào mỗi cuối sprint, cuối tuần. Gần đến cuối tuần sẽ hẹn lịch cụ thể, rsvp (1 sprint = 1 tuần).
2. **Brief cho mọi người về repo, cách làm việc** (Đã Xong) → Note: Draft diagrams bằng Excalidraw, recommend làm việc trên obsidian.
3. **Discussions về các điểm ambiguity trong requirement** → Còn nhiều điểm cần chốt. (PMS, level hoàn thành Ulitmo, etc.) → Cụ thể được ghi trong task trong Microsoft Teams.
4. **Discussions về việc hosting sau này** → Host ở đâu → Course có tài trợ cho việc mua VPS không → Mail thầy check, song song thì cứ tìm hiểu các dịch vụ VPS khả thi.
5. **Thực hành Kubernetes** → Kiến thức khó → A Minh code nhanh 2 cái mock codebase để em Bách luyện tập.

## 5. Quyết định

| # | Quyết định | Người đề xuất | Trạng thái | Rationale liên quan |
|---|---|---|---|---|
| 1 | Sprint Planning / Sprint Meeting làm vào mỗi cuối sprint (cuối tuần); 1 sprint = 1 tuần; gần cuối tuần hẹn lịch cụ thể, rsvp | N/A | Đã chốt | — |
| 2 | Draft diagrams bằng Excalidraw; recommend làm việc trên Obsidian | N/A | Đã chốt | — |
| 3 | Các điểm ambiguity (PMS, level hoàn thành Ultimo, …) còn cần chốt; chi tiết theo dõi trong task trên Microsoft Teams | N/A | Cần xác nhận | — |
| 4 | Mail thầy hỏi course có tài trợ mua VPS không; song song tìm hiểu các dịch vụ VPS khả thi | N/A | Đã chốt | — |
| 5 | A Minh code nhanh 2 mock codebase để Bách luyện Kubernetes | N/A | Đã chốt | — |

## 6. Action items

| # | Việc cần làm | Người phụ trách | Deadline | Effort | Task |
|---|---|---|---|---|---|
| 1 | Check xem chọn nước nào có phân chia hành chính tương đồng nhau để chọn cho hệ thống | Tran Nhat Minh | 2026-11-24, 22:00 | [CẦN ĐIỀN] | [CẦN ĐIỀN: link task Microsoft Teams] |
| 2 | Tìm VPS Provider để sau này deploy. Gợi ý Oracle Cloud (chi tiết trong Task) | Tran Nhat Minh | 2026-11-25, 23:00 | [CẦN ĐIỀN] | [CẦN ĐIỀN: link task Microsoft Teams] |
| 3a | Code nhanh 2 service mock để luyện thử Kubernetes, transfer codebase cho Bách | Tran Nhat Minh | 2026-11-23, 23:00 | [CẦN ĐIỀN] | [CẦN ĐIỀN: link task Microsoft Teams] |
| 3b | Tìm hiểu Kubernetes, report findings | Luong Chi Bach | Trước buổi Sprint Retro + Planning tiếp theo | [CẦN ĐIỀN] | [CẦN ĐIỀN: link task Microsoft Teams] |
| 4 | Draft bản Design + Data Modeling etc. đầu tiên (toàn bộ design) | Luong Chi Bach | 2026-11-25, 22:00 | [CẦN ĐIỀN] | [CẦN ĐIỀN: link task Microsoft Teams] |
| 5 | Draft mail các vấn đề cần gửi thầy (ambiguity requirement, tài trợ VPS, …) | Tran Dinh Hai | 2026-11-22, 22:00 | [CẦN ĐIỀN] | [CẦN ĐIỀN: link task Microsoft Teams] |

## 7. Blockers cần escalate

- Các điểm ambiguity trong requirement (PMS, level hoàn thành Ultimo, etc.) cần hỏi Lecturer — gửi qua mail (action item #5).
- Câu hỏi course có tài trợ VPS cho việc hosting không — gửi qua mail (action item #5).

## 8. Hậu kiểm

- [ ] Upload tasks lên Microsoft Teams cho mọi người (assignee, deadline, effort)
- [ ] Ghi rationale vào `design-rationales/` khi chốt các quyết định kỹ thuật (hosting/VPS, Kubernetes, quốc gia dùng cho dữ liệu hành chính)
- [x] Thêm biên bản vào [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/00-index|Sprint 1 index]] và [[pps-provider-portal-master/meeting-minutes/00-index|Meeting Minutes index]]

## 🔗 Liên kết kiến thức
- [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/00-index|Sprint 1 — Meeting Minutes]]
- [[pps-provider-portal-master/meeting-minutes/00-index|Meeting Minutes]]
- [[communications-chanel/01-communication-channels|Communication Channels]]
- [[sandbox/planning/00-index|Planning]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi#Các điểm bất thường trong bản gốc|PP SRS — điểm bất thường]]
