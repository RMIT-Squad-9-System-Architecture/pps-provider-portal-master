---
tags: [forum-qna, pms, teamwork, deployment, interpretation, pps]
aliases: [Discussion 02 Interpretation]
---
# 🧭 Discussion 02 — Cách hiểu đã chốt và tác động

> [!abstract] Tóm tắt
> Diễn giải của nhóm từ Discussion 02. Thay đổi lớn nhất: **cả CP và PP đều phải kết nối PMS**; biên bản stand-up/retro **phải có trong cột GitHub Project** (repo master chỉ là bản lưu); mọi task giao qua GitHub Project; deploy 5 máy là điều kiện HD, phù hợp mục tiêu Ultimo.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-02/00-index|🏠 Discussion 02]] · ← Prev [[assignment-requirements/forum-qna/discussion-02/02-answers|Answers]]

## 1. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu | Requirement |
|---|---|---|---|
| 1a | Quốc gia | "≥ 2 quốc gia" = **nơi chỗ ở (accommodation) tọa lạc**; app phải cho đặt phòng ở cả hai quốc gia. Không bắt buộc multi-tenant theo quốc gia | Common Req. |
| 1a | Sub-region | Chỉ để giới hạn phạm vi (hệ thống khu vực, không liên lục địa) → đơn giản hóa hosting/UI/kiến trúc | Common Req. |
| 1b | Ai xây PMS | Hai squad cùng xây; **cả 4 team** của 2 squad phải đóng góp và **kết nối** PMS. Thiếu tính năng ở portal nào thì team sở hữu tính năng đó mất điểm | BE-U09, PP-PMS-S01/S02 |
| 1b | Vai trò PP với PMS | PP phải **publish phòng tạo trên platform lên PMS** để khách của cả hai squad truy cập được | BE-U09, INT-U01 |
| 1b | PMS lưu bản sao hay forward | Giảng viên **không trả lời**; nhóm phải tự review requirement, draft plan rồi thảo luận. Chốt trong PMS contract với squad kia | PP-PMS-S02 |
| 1b | Partner trễ hạn | Được xây **mock application** mô phỏng hệ thống squad partner để chứng minh gửi/nhận dữ liệu → vẫn được điểm; không có mock thì chỉ được điểm một phần | INT-U01…U03 |
| 1b | Bằng chứng ở M1 | **PMS API contract** riêng với squad kia; mỗi bên giữ một bản trong repository | TW-S06, PP-PMS-S01 |
| 2 | Tài liệu | Không bắt buộc Confluence; tài liệu để ở nền tảng tùy chọn (repo master hợp lệ). **Biên bản họp và retrospective phải nằm trong cột tương ứng của GitHub Project**, không chỉ trong repo | TW-S04, TW-S05 |
| 3a | Mix cấp độ | Một phía xuất sắc + phía kia "high-medium" vẫn có cơ hội Excellent | — |
| 3b | M1 vs M2 | Thiết kế Ultimo ở M1 mà M2 không triển khai Ultimo **không ảnh hưởng điểm M1** | — |
| 3c | Quản lý task | Mọi task phải giao/trao đổi qua **GitHub Project** (link task với issue trong repo), không dùng nền tảng khác | TW-S01, TW-U01, TW-U03 |
| 3d | Bằng chứng retro | Stand-up → cột **Documentation**; Retrospective → cột **"Retrospective Meeting"** ngay cạnh Documentation | TW-S04, TW-S05, TW-U05 |
| 4 | Hạ tầng | Không có tài trợ; dùng laptop + ngrok (có thể không chạy trong mạng RMIT), Docker image để teammate pull về host, hoặc cloud free-tier | DEP-* |
| 4 | Máy 4 | Kafka + API Gateway + Service Discovery chung Máy 4 (tách khỏi FE/BE) là **đủ**; cần dành dung lượng lưu trữ cho Kafka | DEP-U04 |
| 4 | Số máy | 2 máy được nhưng điểm Deployment thấp hơn; **5 máy là điều kiện HD** | DEP-U01 |

## 2. Tác động

| Tài liệu / việc | Hành động cần làm |
|---|---|
| Thiết kế PMS / C4 Container | Thể hiện PP publish phòng lên PMS qua Kafka; ghi rõ CP cũng kết nối PMS (phối hợp với team CP) |
| PMS API contract | Soạn contract với squad partner (trường, định danh, operation, trách nhiệm); lưu một bản trong repo của team |
| Kế hoạch M2 | Lên kế hoạch mock application cho squad partner; giữ phân bổ 5 máy (Ultimo/HD), Máy 4 dùng chung Kafka + Gateway + Discovery |
| Quy trình biên bản họp | Ngoài bản Markdown trong `meeting-minutes/`, **đăng biên bản stand-up vào cột Documentation và retro vào cột "Retrospective Meeting" của GitHub Project** |
| Quản lý task | Chuyển toàn bộ giao việc sang GitHub Project; DoD checkbox trên từng item |
| Data model / domain | Quốc gia gắn với địa chỉ chỗ ở (property/room location); hỗ trợ ≥ 2 quốc gia trong sub-region |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[meeting-minutes/00-index|Meeting Minutes]]
