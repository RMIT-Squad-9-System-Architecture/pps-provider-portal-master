---
tags: [meeting-minutes, pps, team-meeting]
aliases: [Team Meeting 2026-11-28, Daily Stand-up #2 2026-11-28]
date: 2026-11-28
time: "[CẦN ĐIỀN]"
meeting-type: Team meeting
channel: Microsoft Teams
milestone: Milestone-1
sprint: Sprint 1
facilitator: Luong Chi Bach
note-taker: Luong Chi Bach
github-board-uploaded: true
---
# 📝 Team Meeting - 2026-11-28

> [!abstract] Tóm tắt
> Team lùi deadline các design còn mở về 00:00 ngày 29/11: Minh làm Batch 2, Batch 3 và D16, Hải đưa Batch 2 vào review. Team bỏ Prometheus và Grafana khỏi design, chỉ ghi hướng dẫn integrate. Hải soạn 2 mail đặt lịch consultation và một tin nhắn Teams hỏi về việc tách diagram thành nhiều view nhỏ.

**Điều hướng:** [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/00-index|🏃 Sprint 1]] · [[pps-provider-portal-master/meeting-minutes/00-index|🏠 Meeting Minutes]] · ← Prev [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/03-2026-11-27-lecturer-progress-meeting|Lecturer Progress Meeting - 2026-11-27]]

## 1. Thông tin cuộc họp

| Hạng mục | Nội dung |
|---|---|
| Ngày / giờ | 2026-11-28, [CẦN ĐIỀN: HH:mm-HH:mm] |
| Loại họp | Team meeting |
| Kênh | Microsoft Teams |
| Record | [Bản ghi buổi họp (SharePoint)](https://rmiteduau.sharepoint.com/:v:/s/8-Knights-Squad-SA-PPS-Product-Portal/IQDucpouZXSpR7F9uGbvAZbfAb99HNlPtZQ7qJAzxPdT-lg?e=IQo4Ug) |
| Có mặt | 1. Luong Chi Bach (s4029308)<br>2. Tran Nhat Minh (s3977767)<br>3. Tran Dinh Hai (s4041605) |
| Vắng (lý do) | Không |
| Chủ trì / Thư ký | Luong Chi Bach (s4029308) / Luong Chi Bach (s4029308) |

## 2. Agenda

1. Lùi deadline các design còn mở (Batch 2, Batch 3, D16)
2. Prometheus và Grafana trong design
3. Rebase các branch develop vào `main`
4. Mail đặt lịch consultation và câu hỏi về sub-diagram

## 3. Stand-up: Did / Do / Blocks

Không (team meeting, không phải stand-up).

## 4. Nội dung thảo luận

Ghi raw theo nội dung ghi nhận trong buổi họp:

**1. Lùi deadline**

- A Minh: Batch 2 + Batch 3 + D16 (0:00 29/11)
  - Squad Design check cần lấy gì bên CP + Squad thằng Vinh
- Anh Hải Batch 2 in review qua (check cần sync up gì với anh Minh) (0:00 29/11)

**Vấn đề liên quan đến Grafana trong design:** bỏ → hướng dẫn integrate.

- Vụ Grafana + Prometheus. Anh checkout một branch mới từ main sau đó bỏ hết/refactor không dùng Prom + Grafana → Em review → Merge Main. (Vibe Luôn)
- Anh Hải + Anh Minh đang có các branch develop nào thì rebase main vào.

**2. Task mail cho a Hải** (không log board)

Anh Hải soạn cho em 2 cái mail:

- Mail 1 gửi Tri Huynh: book lịch consultations thứ 3 (1/12) (after the lecture).
- Mail 2 gửi ông Đạt:
  1. Hẹn thầy sau (online) thứ 4 (chiều) 2h30 (đề xuất) có 1 buổi consultations được không?
  2. Hỏi thầy nội dung interview vì hôm nay được báo trước nội dung thì không best prepare.
- Gửi em mail để em duyệt.

Nhắn qua Teams cho ông Trí + ông Đạt là liệu có được breakdown một cái diagram ra nhiều views nhỏ (sub-diagrams) vì ví dụ như component diagrams có thể trở nên quá packed (gửi em tin nhắn trước khi anh nhắn).

## 5. Quyết định

| # | Quyết định | Người đề xuất | Trạng thái | Rationale liên quan |
|---|---|---|---|---|
| 1 | Lùi deadline Batch 2, Batch 3 (Minh), D16 (Minh) và Batch 2 (Hải) về 00:00 ngày 2026-11-29 | Luong Chi Bach | Đã chốt | - |
| 2 | Bỏ Prometheus và Grafana khỏi design; thay bằng hướng dẫn integrate | Luong Chi Bach | Đã chốt | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]] (PR #85, PQ-62) |
| 3 | Refactor làm trên branch mới từ `main`, Bách review rồi merge vào `main` | Luong Chi Bach | Đã chốt | - |
| 4 | Task mail và tin nhắn Teams không log lên board | Luong Chi Bach | Đã chốt | - |

## 6. Action items

| # | Việc cần làm | Người phụ trách | Deadline | Effort | GitHub task |
|---|---|---|---|---|---|
| 1 | Design Batch 2: D08, D10, D11, D14 | Tran Nhat Minh | 2026-11-29 00:00 | [CẦN ĐIỀN] | [#76](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/76) (S1-27) |
| 2 | Design Batch 3: D17 | Tran Nhat Minh | 2026-11-29 00:00 | [CẦN ĐIỀN] | [#77](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/77) (S1-28) |
| 3 | D16 squad design: check cần lấy gì từ CP và squad của Vinh | Tran Nhat Minh | 2026-11-29 00:00 | [CẦN ĐIỀN] | [#33](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/33) (S2-04) |
| 4 | Design Batch 2: D15 đưa vào review; check cần sync gì với Minh | Tran Dinh Hai | 2026-11-29 00:00 | [CẦN ĐIỀN] | [#79](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/79) (S1-30) |
| 5 | Branch mới từ `main`, bỏ/refactor Prometheus + Grafana, thay bằng hướng dẫn integrate; Bách review, merge `main` | Tran Nhat Minh (review: Luong Chi Bach) | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [#96](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/96) (S1-34) |
| 6 | Rebase `main` vào các branch develop đang có | Tran Nhat Minh, Tran Dinh Hai | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [#97](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/97) (S1-35) |
| 7 | Soạn Mail 1 gửi Tri Huynh: book consultation thứ 3 (2026-12-01) sau lecture; gửi Bách duyệt | Tran Dinh Hai | [CẦN ĐIỀN] | - | Không log board |
| 8 | Soạn Mail 2 gửi thầy Đạt: hẹn consultation online thứ 4 (2026-12-02) 14:30 (đề xuất); hỏi nội dung interview; gửi Bách duyệt | Tran Dinh Hai | [CẦN ĐIỀN] | - | Không log board |
| 9 | Soạn tin nhắn Teams gửi thầy Trí và thầy Đạt: hỏi có được tách một diagram thành nhiều sub-diagram không; gửi Bách duyệt trước khi nhắn | Tran Dinh Hai | [CẦN ĐIỀN] | - | Không log board |

## 7. Blockers cần escalate

- Câu hỏi về việc tách diagram thành sub-diagram và nội dung interview cần giảng viên trả lời (action item #8, #9).

## 8. Hậu kiểm

- [x] Upload biên bản lên GitHub Project Board trong vòng 24 giờ (TW-S04), đổi `github-board-uploaded: true`
- [x] Tạo/cập nhật GitHub task cho mọi action item (assignee, deadline, effort)
- [x] Ghi rationale vào `design-rationales/` nếu có quyết định kỹ thuật: không cần ghi trong biên bản, quyết định #2 (bỏ Prometheus + Grafana) do nhánh của Minh xử lý ([#96](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/96))
- [x] Thêm biên bản vào [[pps-provider-portal-master/meeting-minutes/00-index|Meeting Minutes index]]
- Bản trên board: [#98](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/98) (cột Documentation, tiêu đề board "Daily Stand-up #2 - 2026-11-28")

## 🔗 Liên kết kiến thức
- [[pps-provider-portal-master/meeting-minutes/00-index|Meeting Minutes]]
- [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/02-2026-11-24-daily-stand-up|Daily Stand-up 2026-11-24]] (chia batch gốc)
- [[communications-chanel/01-communication-channels|Communication Channels]]
- [[sandbox/planning/00-index|Planning]]
