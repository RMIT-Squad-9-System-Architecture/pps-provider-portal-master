---
id: PLAN-M1-02
design: D18
tags: [moc, planning, milestone-1, design-walkthrough, pms, integration, pps]
aliases: [PLAN-M1-02 D18, PMS Shared Design]
---
# D18 - PMS Shared Design - Mục lục

> [!abstract] Phạm vi
> **Xong cho M1 (2026-12-02)**: có walkthrough, bản nháp PMS contract phần Provider Portals, Rationale tích hợp 04 và HO-M1-12. D18-1 → D18-20 và PQ-55 đã chốt; PMS contract phần 2 ([`pms-master` PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/6)) và phần 3 ([`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11)) merge 2026-12-02, draft 0.1, trạng thái Proposed (phần 3 là bản của Team 17, từ bản nháp này). Việc M2: phần 2 §12, phần 3 §14. Trước đó (2026-11-28): PQ-55, D18-1 → D18-4 đã chốt phía Squad 9; Squad 10 chưa review. Phạm vi ban đầu: thiết kế PMS (Property Management System dùng chung giữa hai squad) và phía PP kết nối vào PMS: PMS lưu bản sao hay chỉ forward (Q3), luồng publish phòng, luồng booking từ squad đối tác, thanh toán booking qua PMS (D04 Pending D3), và bên trong PMS Integration Service. D18 **không** phải BE component diagram thứ ba (ARCH-D02 chỉ cho đúng 2: D10, D11); kết quả của D18 là đầu vào cho D06, D11, D14, D16 và PMS contract.
>
> **Requirement:** BE-U09, PP-PMS-S01, PP-PMS-S02, INT-U01 → INT-U03, TW-S06, Forum D02 §1b · **Đầu ra cuối:** PMS contract (repo, mỗi squad một bản), `technical-documents/external-systems/`, rationale trong `design-rationales/integration-design-rationales/`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

Walkthrough D18 và bản nháp PMS contract phần Provider Portals có từ 2026-11-28. Lý do ở [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale\|Rationale tích hợp 04]]; bàn giao ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-12-d18-pms-shared-design/00-index\|HO-M1-12]].

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/01-pms-shared-design-walkthrough\|D18 Walkthrough]] | Module và host, dữ liệu, Kafka, publish phòng, booking đối tác, khi chưa biết kết quả (PQ-55), tiền, rating (D18-2), gói và gia hạn (D18-3), mock, độ phủ requirement, vấn đáp |
| 02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft\|PMS contract - Provider Portals (bản nháp)]] | Phần Team 17 của PMS contract (S1-16): topic, payload, lỗi; D18-1 → D18-4 đã chốt 2026-11-28, D18-5, D18-6 ngày 2026-11-29 (review của Bách); đã có kết quả PQ-55 (CP đồng ý 2026-11-28); đối chiếu D11 |
| 03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/03-pms-landscape-view.excalidraw\|View 1 - PMS gồm gì, ai làm]] | Bản làm việc (Excalidraw): hai squad, hai broker Kafka, PMS trên Máy 5, module của từng team (walkthrough §2) |
| 04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/04-partner-booking-view.excalidraw\|View 2 - Booking đối tác]] | Bản làm việc (Excalidraw): thứ tự message khi khách Squad 10 đặt phòng Squad 9 qua PMS (walkthrough §6) |
| 05 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/05-pms-field-trace\|Truy vết trường qua PMS]] | Mỗi trường CP và Squad 10 cần: nguồn, message, nơi lưu; chỗ còn chờ |

## ❓ Câu hỏi cần chốt khi bắt đầu

Đã chuyển P1 → P8 sang [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team|Pending Questions - PMS]]: P1, P3 đã chốt (PQ-12, PQ-13); P2, P4 → P8 đã có đáp án phía PP ngày 2026-11-25 (PQ-31 → PQ-36, [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Shared Design Rationale]]). **D18 còn phải làm:** luồng báo giá và hủy cho SM-17, rating theo provider hay theo phòng, gia hạn gói không bị hở, `PARTNER_COLLECTED` trong PMS contract.

## 📥 Đầu vào đã chốt

| PQ | Nội dung | Trạng thái |
|---|---|---|
| PQ-31 | Host Máy 5, modular monolith, 4 module cho 4 team | ✅ CP đồng ý 2026-11-25 (PMS plan 0.1) · ✅ PMS contract phần 1 → 3 merge trên `pms-master` (đến 2026-12-02, draft Proposed), Squad 10 đã review |
| PQ-32 | Broker từng squad, topic `pms.*`, gửi lại 3 s + 1 lần | ✅ CP đồng ý 2026-11-25 (PMS plan 0.1) · ✅ PMS contract phần 1 → 3 merge trên `pms-master` (đến 2026-12-02, draft Proposed), Squad 10 đã review |
| PQ-33 | Dữ liệu phòng tĩnh, khách tối thiểu, CP trả lời rating | ✅ CP đồng ý 2026-11-25 (PMS plan 0.1) · ✅ PMS contract phần 1 → 3 merge trên `pms-master` (đến 2026-12-02, draft Proposed), Squad 10 đã review |
| PQ-34 | PP mỗi squad thu tiền; hết hạn chỉ chặn booking mới | ✅ CP đồng ý 2026-11-25 (PMS plan 0.1) · ✅ PMS contract phần 1 → 3 merge trên `pms-master` (đến 2026-12-02, draft Proposed), Squad 10 đã review |
| PQ-36 | Squad 10: Hàn Quốc, Nhật Bản; `cityCode` chung + đủ thông tin | ✅ CP đồng ý 2026-11-25 (PMS plan 0.1) · ✅ PMS contract phần 1 → 3 merge trên `pms-master` (đến 2026-12-02, draft Proposed), Squad 10 đã review |
| PQ-51, D05 | Tên provider, branch, phòng publish lên PMS có thể là chữ Thái (UTF-8) ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#12. Tác động tới các design sau\|D05 §12]]) | ✅ Phía PP chốt 2026-11-25; báo CP và Squad 10 khi gửi PQ-42 (chờ Hải xác nhận) |
| D06 | chốt schema ngoài, deadline, late commit, đối soát và mock ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#7. PMS — giao thức phía PP đề xuất\|D06]]) | 📝 Đề xuất, xem PQ-32/33/41/42/55 |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]] - PMS: cả 4 team đóng góp, PP publish phòng, contract riêng
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog#S1-16 - Draft PMS contract|S1-16 Draft PMS contract]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#R8 - PMS Integration là adapter riêng|D03 R8 - PMS Integration]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-field-guide|PMS Integration Service Field Guide]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/05-d04-decision-analysis|Phân tích quyết định D04]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix|Dependency Matrix]]
