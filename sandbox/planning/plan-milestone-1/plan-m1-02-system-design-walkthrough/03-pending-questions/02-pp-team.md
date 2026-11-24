---
id: PLAN-M1-02
tags: [planning, milestone-1, design-walkthrough, pending-questions, pps]
aliases: [Pending Questions - PP Team, Việc của team PP]
status: Active
created: 2026-11-24
---
# 🟦 Team PP (việc cần làm + câu chưa có giả định)

> [!abstract] Tóm tắt
> Những gì team PP tự xử lý. Mục 1 là **việc cần làm** (quyết định đã có, chỉ còn làm). Mục 2 là **câu hỏi chưa có giả định nào**, chốt khi làm tới design tương ứng. Mọi mục đã có giả định / đề xuất đều đã ✅ và nằm ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|Đã chốt]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions|Hỏi thầy]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/03-cp-team|Team CP]]

## 1. Việc cần làm

| PQ    | Việc                                                                                                                                 | Ghi chú                                                 | Hạn / task                                                                                                     |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| PQ-05 | Gửi tin nhắn hỏi thầy Q-02, Q-04 (và Q-01, Q-03 nếu thread 5 chưa có)                                                                | `[CẦN ĐIỀN]` người gửi; kênh: reply thread trên Canvas  | S1-24 [#71](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/issues/71), 26/11 |
| PQ-39 | Gửi CP: kết quả PQ-13 (`PARTNER_COLLECTED`) cho kế hoạch PMS của CP, và luật PQ-37 (lễ tân hủy sau release) để CP hiển thị cho khách | CP O3, P3                                               | Trước CP T64 (26/11)                                                                                           |
| PQ-38 | Sinh lại 4 file ERD Excalidraw sang v03: ghi chú "presigned GET URL" → "public URL, no expiry"                                       | Schema không đổi; làm cùng lần sinh lại sau team review | Sau S1-17 → S1-19                                                                                              |
| PQ-28 | Tạo issue "Feature flow traces (sequence)" cho D14                                                                                   | G01                                                     | Sprint 2                                                                                                       |
| PQ-29 | Viết quy tắc giảm giá (cách tính, thời điểm xét, đổi / hủy chính sách) vào contract + snapshot trong `reservation`                   | G06                                                     | Gắn S1-15 hoặc S2                                                                                              |
| PQ-30 | Thêm bước "cập nhật ma trận D01" vào DoD của mọi task design                                                                         | G10                                                     | PLAN-M1-01                                                                                                     |

## 2. Chưa có giả định - chốt khi làm design

| PQ    | Mã gốc  | Câu hỏi                                                                                                                                      | Chốt ở                  |
| ----- | ------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- |
| PQ-16 | Q-D03-3 | Chia owner 7 service cho 3 người (cụm A Account · B Catalogue, Search, PMS Integration · C Booking, Rating, Event) - cần team xác nhận người | Họp team PP             |
| PQ-22 | O1      | Shard vật lý: 2 schema trong 1 PostgreSQL hay 2 instance                                                                                     | D05 + D15 (phân bổ máy) |
| PQ-27 | D03 R13 | Có hot standby cho Booking DB không                                                                                                          | D05                     |
| PQ-31 | D18 P2  | Ai host PMS, PMS gồm service nào, mỗi team trong 4 team góp phần nào (Forum D02: cả 4 team phải góp và kết nối)                              | D18, làm cùng CP        |
| PQ-32 | D18 P4  | Topic Kafka, cặp request/response, correlation, resend PP ↔ PMS ↔ squad đối tác                                                              | D18                     |
| PQ-33 | D18 P5  | PP được chia sẻ dữ liệu gì lên PMS; rating của đối tác lấy thế nào                                                                           | D18                     |
| PQ-34 | D18 P6  | Gói PMS 200 USD/năm: ai thu tiền, hết hạn thì gỡ phòng khỏi PMS ra sao                                                                       | D18                     |
| PQ-35 | D18 P7  | Bên trong PMS Integration thể hiện ở D11 hay chỉ ở D14                                                                                       | D18 / D11               |
| PQ-36 | D18 P8  | Squad 10 (đối tác) phục vụ nước nào, `cityCode` có cùng định dạng không                                                                      | D18                     |

Nguyên tắc PMS (2026-11-24): PP + CP tự chốt, không chờ squad đối tác; đối tác trễ thì dùng mock (Forum D02).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix#5. Lỗ hổng độ phủ và việc đề xuất|D01 - Lỗ hổng G01 → G11]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 PMS Shared Design]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/00-index|D05 Data Storage Strategy]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/00-index|PLAN-M1-01]]
