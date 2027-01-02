---
tags: [project-rules, pps]
aliases: [PPS Project Rules, PPS Agent Instructions]
---
# 🧭 PPS Provider Portal - Project Rules

> [!abstract] Phạm vi
> Quy định cấu trúc, trạng thái dự án và cách làm việc trong repository master của PPS Provider Portal. Các quy định này áp dụng cho mọi contributor và mọi tác nhân tự động.

**Điều hướng:** [[00-index|🏠 Project Index]] · [[obsidian-skills/obsidian-skills/00-index|Obsidian Skills]]

## 1. Trạng thái dự án

| Hạng mục | Trạng thái hiện tại |
|---|---|
| Milestone 1 | Active |
| Milestone 2 | N/A |
| Progress meeting M1 | Tuần 5, giảng viên họp từng squad để đánh giá tiến độ và quản lý teamwork; squad tự đặt **một** slot trên sheet đăng ký ([[assignment-requirements/milestone-1/02-milestone-1-progress-meeting\|thông báo]]). Slot đã đặt: [CẦN ĐIỀN] |
| Repository ứng dụng | Clone trong `codebase/` (Git ignore). Đã init: [pps-provider-client](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client) (2026-12-12); 9 repo Spring Boot 4.2.0 tạo và push 2026-12-12; scaffold (PR template, CI, Dockerfile, Feign, L1) ở PR #1 mỗi repo, CI xanh, chờ review: [pps-discovery-service](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service), [pps-gateway-service](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service), [pps-account-service](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service), [pps-catalogue-service](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service), [pps-search-service](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service), [pps-booking-service](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service), [pps-rating-service](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service), [pps-event-notification-service](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service), [pps-pms-integration-service](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service). [pps-deploy](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy) (Compose local ở PR #1, hướng dẫn [[technical-documents/devops/01-local-environment\|Local Environment]]). Chi tiết theo [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/00-index\|PLAN-M2-07]] |
| DevOps variable registry | Có biến **đề xuất** từ thiết kế (R2, D07, D09, D15), chưa có giá trị thật; tên biến kho, backup, TLS, đo theo D15 V3. Cập nhật tại `technical-documents/devops/`, điền giá trị không bí mật ở GĐ3 |
| Cấp độ mục tiêu | **Ultimo** cho mọi mảng (người dùng quyết định 2026-11-21) — xem §3b và [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale\|rationale]] |
| Thứ tự làm việc | Chọn một việc đủ đầu vào theo §6.1 và §6.3. Với S1-27, rà D11 v1 rồi D14 v1 theo §6.6. Việc còn chờ xác nhận tra trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index\|Pending Questions]] |
| Lưu trữ dữ liệu (D05) | 🟡 Nội dung xong 2026-11-25. Đã mở PR [S1-26 - D05 Data Storage Strategy và D06 Messaging & Integration #84](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/84) từ `feature/minh/d05-S1-26` vào `main`, gộp cả D05 và D06; nội dung tới `1ce58da` vào `main` ngày 2026-11-26. Bố trí đã chốt, tên nhận chữ Latin và Thái (PQ-51), giảng viên xác nhận dùng Elasticsearch cho FTS ([[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts\|CL-02]], PQ-56). ✅ Team PP duyệt 2026-11-30: giao thức G1 → G11 (PQ-48) và ngân sách CPU Máy 6, ngưỡng ES → B1 (G12), ngưỡng vận hành ([PR #85](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/85), PQ-62); số CPU và ngưỡng vẫn là ước tính, đo ở GĐ2. Cách dùng cho design sau: §6.4 |
| Messaging & Integration (D06) | 🟡 Có nội dung trong [PR #84](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/84) gộp D05 và D06, vào `main` ngày 2026-11-26. Plan đã được người dùng duyệt; ✅ giao thức nội bộ team PP duyệt 2026-11-30 (PQ-52); partner: PQ-53 ✅ (PP duyệt 2026-12-02, CP đồng ý chữ contract 2026-12-03), PQ-55 ✅; ERD: PQ-54 duyệt 2026-12-02, chờ vẽ ở #13. Xem §6.5 và [[sandbox/handoffs/handoffs-milestone-1/ho-m1-05-d06-messaging-integration/00-index\|HO-M1-05]] |
| Edge, Security & Resilience (D07) | 🟡 Có nội dung trên `main` từ 2026-11-26 ([PR #83](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/83)); E1 (fail-closed), E2 (nơi giữ token) chốt 2026-11-25; E3 → E13 team duyệt 2026-11-28 (PQ-61); CP đồng ý quota E11 (K75) và mã `503` của PP-API-01 (K74, PQ-57) ngày 2026-11-28, contract sửa ở PR #3 chờ merge. Cách dùng cho design sau: §6.7 |
| Frontend Architecture (D09) | 🟡 Có nội dung và frontend container v1 trên `main` từ 2026-11-26 ([PR #83](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/83)); F1 → F10 team duyệt 2026-11-28 (PQ-58); nơi giữ token theo D07 E2 (chốt). Cách dùng cho design sau: §6.8. Ngày 2026-11-30 sơ đồ lên v2: một trang dọc đọc được trong report, tên và kênh khớp D08, C4 06, C4 07 (S2-10); v2 chưa được team review (§6.8) |
| FE Components (D12, D13) | 🟡 Có nội dung trên `main` từ 2026-11-26 ([PR #83](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/83)): D12 có component diagram v1, D13 có bản vẽ làm việc (sơ đồ chính thức là [[technical-documents/c4/07-component-headless\|C4 07]], S2-08); team duyệt 2026-11-28 (PQ-59); API frontend đã chốt ở D10 (PQ-60, 2026-11-26). Cách dùng: §6.9. Ngày 2026-11-30 sơ đồ D12 lên v2 (một trang dọc, thêm `Assets`) và Tran Dinh Hai vẽ [[technical-documents/c4/07-component-headless\|C4 07]] từ D13; cả hai chờ review (§6.9) |
| Backend Container (D08, S1-27) | 🟡 **v2** (2026-11-26) có [[technical-documents/c4/02-container-provider-portal\|sơ đồ Excalidraw, SVG và đặc tả]] từ D03/D05/D06/D07, vào `main` ngày 2026-11-26 qua [PR #88](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/88) (`0c9e8df`); đề xuất D05, D06 còn chờ duyệt. D07 đưa vào bằng mô tả box và nhãn, không đổi container hay mũi tên; D07 đã duyệt (PQ-61, quota E11 CP K75, 2026-11-28), nhãn đề xuất đã bỏ và nhãn kênh đổi theo D15 V5 ngày 2026-11-29 (PR #92). D14 v1 dùng lifeline cấp container của D08 theo §6.6 Ngày 2026-11-30 người dùng duyệt năm view chia theo [[assignment-requirements/clarifications/03-2026-11-30-c4-diagram-views\|CL-03]] (tổng quan, truy cập và danh tính, phòng và tìm kiếm, booking và PMS, đánh giá và thông báo), ở `technical-documents/c4/` ([[technical-documents/c4/02-container-provider-portal#View chia theo CL-03\|đặc tả §1]]). Sơ đồ nộp là bản đầy đủ; năm view là bản tham chiếu (người dùng bỏ PQ-67 ngày 2026-12-02, không hỏi giảng viên) |
| BE Component Booking (D10, S1-27) | 🟡 **v1** (2026-11-26) có [[technical-documents/c4/04-component-booking-service\|sơ đồ Excalidraw, SVG và đặc tả]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|walkthrough]], [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale\|rationale 08]], HO-M1-07, vào `main` cùng D08 qua [PR #88](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/88) ngày 2026-11-26. Tran Nhat Minh chốt cách tổ chức 18 component theo L1, sơ đồ gọn, giữ PP-MONEY-M03, API frontend (PQ-60). D07 đã duyệt (PQ-61); phần D05 đã duyệt (PQ-48, 2026-11-30), phần D06 đã duyệt (PQ-52, 2026-11-30); CP PQ-53 ✅ (quota K75; phần còn lại PP duyệt 2026-12-02, CP đồng ý 2026-12-03); PMS PQ-55. Chờ review. D11 dùng điểm giao Booking ở D10 §5. D14 v1 dùng component D10 cho S1 và luồng failover cho S3. Ngày 2026-11-30 người dùng duyệt bốn view chia theo [[assignment-requirements/clarifications/03-2026-11-30-c4-diagram-views\|CL-03]] (tổng quan, vòng đời booking, escrow và thanh toán, đồng bộ bản sao và outbox), bản chính trong `technical-documents/c4/` ([[technical-documents/c4/04-component-booking-service#View chia theo CL-03\|đặc tả §1]]) và là sơ đồ nộp; sơ đồ đầy đủ là bản tham chiếu, ở `technical-documents/c4/` (người dùng đưa trở lại ngày 2026-11-30). View đã có legend (2026-11-30). Còn lệch: nhãn mũi tên chi tiết hơn sơ đồ đầy đủ |
| BE Component PMS Integration (D11, S1-27) | 🟡 **Từ 2026-12-02 là thiết kế tham chiếu, không nộp làm sơ đồ ARCH-D02 (D20 thay; Forum D07, D10).** **v1** (2026-11-26) có [[technical-documents/c4/05-component-pms-integration-service\|sơ đồ Excalidraw, SVG và đặc tả]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|walkthrough]], [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale\|rationale 12]], HO-M1-09 trên nhánh `feature/minh/d11-d14` ([PR #92](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/92)). Tran Nhat Minh chốt 17 component theo L1 (18 từ D11-10, Tran Dinh Hai 2026-11-30), sơ đồ gọn với 6 element ngoài ranh giới, walkthrough chín mục và cách ghi họ topic (Q1 → Q4). Sơ đồ dùng mũi tên nét liền và nhãn động từ ngắn. Họ topic và tên đầy đủ tra ở đặc tả §4. Giao thức với Shared PMS là PP đề xuất chờ CP và Squad 10 (PQ-42); D07 đã duyệt (PQ-61); phần D05 đã duyệt (PQ-48, 2026-11-30), phần D06 đã duyệt (PQ-52, 2026-11-30); kết quả chưa biết PQ-55 (CP đồng ý 2026-11-28, chờ Squad 10); PQ-64 đóng theo D18-7; PQ-65 đóng theo D18-2. Chờ review. D14 v1 dùng component và luồng PMS từ D11 cho S5, S6 (§6.6). Ngày 2026-11-30 người dùng duyệt bốn view chia theo [[assignment-requirements/clarifications/03-2026-11-30-c4-diagram-views\|CL-03]] (tổng quan, gói PMS, publish phòng, chuyển tiếp booking đối tác), bản chính trong `technical-documents/c4/` ([[technical-documents/c4/05-component-pms-integration-service#View chia theo CL-03\|đặc tả §1]]) và là sơ đồ nộp; sơ đồ đầy đủ là bản tham chiếu, ở `technical-documents/c4/` (người dùng đưa trở lại ngày 2026-11-30). View đã có legend (2026-11-30). Còn lệch: nhãn mũi tên chi tiết hơn sơ đồ đầy đủ |
| BE Component Catalogue (D20) | 🟡 2026-12-01 vẽ [[technical-documents/c4/10-component-catalogue-service\|sơ đồ Excalidraw, SVG và đặc tả]] (22 component, bốn view theo [[assignment-requirements/clarifications/03-2026-11-30-c4-diagram-views\|CL-03]]), [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough\|walkthrough]], [[design-rationales/architecture-design-rationales/15-catalogue-component-rationale\|rationale 15]]. **2026-12-02 người dùng duyệt D20 thay D11 làm BE component #2 của ARCH-D02** (Forum D07: partner là CP, R2 là hệ thống ngoài; Forum D10: Gateway chỉ forward vẫn là trực tiếp); PQ-15 sửa theo. Chưa qua team review. Các phần từng ghi 📝 trong D20 (outbox, giao thức Kafka, endpoint ảnh) cũng được người dùng duyệt cùng ngày; chúng dựa trên D05, D06 (PQ-48, PQ-52, team PP duyệt 2026-11-30) và đề xuất của D19 (PQ-68 vẫn mở trong sổ PQ), D20 sửa theo khi PQ-68 đổi. D08 thêm PP-API-01 vào truy vết của Catalogue (không đổi hình) |
| Feature Flow Traces (D14, S1-27) | 🟡 **v1** (2026-11-27) có [[technical-documents/c4/09-sequence-feature-flows\|C4 Note 09]] với sáu cặp Excalidraw/SVG, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough\|walkthrough D14]], [[design-rationales/architecture-design-rationales/10-feature-flow-traces-rationale\|rationale 10]], [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/00-index\|HO-M1-10]] trên nhánh `feature/minh/d11-d14`. Tran Nhat Minh chốt phạm vi và cách trình bày (D14 Q0 → Q5). PQ-57, 58, 59, 61 đã chốt (2026-11-28) và nhãn đã cập nhật; phần còn mở giữ nhãn theo sổ PQ, chờ review ở PR #92. Đầu vào cho D15, D17, D18 và S2-08 ở §6.6 |
| Deployment View (D15, S1-30) | 🟡 **v1** (2026-11-26) vào `main` ngày 2026-11-28 qua [PR #89](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/89) (`ce2f323`): [[technical-documents/c4/08-deployment-provider-portal\|sơ đồ chính thức]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index\|walkthrough + 4 view làm việc]], [[design-rationales/architecture-design-rationales/11-deployment-view-rationale\|rationale 11]], [[sandbox/handoffs/handoffs-milestone-1/ho-m1-11-d15-deployment-view/00-index\|HO-M1-11]], biến mới trong DevOps registry. V1 → V3, V5 đã chốt (Tran Dinh Hai; PQ-50 đóng; phần trên Máy 4 dùng chung CP đồng ý 2026-11-28, K76 → K80); V4 giám sát theo Rationale 09 GCP Observability của Minh (Tran Dinh Hai chốt 2026-11-28); V6 → V12 team duyệt 2026-11-28 (PQ-63). Review logic 2026-11-26 đã sửa: chống xóa backup bằng bucket lock, SSH qua IAP, luật tương thích khi cập nhật. D15 không sửa tài liệu của người khác; việc cần cập nhật ghi ở HO-M1-11 §7 (phần của Minh làm 2026-11-29, PR #92). Cách dùng: §6.10 |
| Quality Attributes (D17, S1-28) | 🟡 **v1** (2026-11-29) trên nhánh `feature/minh/d17` (tách từ `feature/minh/d11-d14`), [PR #101](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/101): [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/01-quality-attributes-walkthrough\|walkthrough]] 24 điểm, [[design-rationales/architecture-design-rationales/13-quality-attribute-justification-rationale\|rationale 13]], [[sandbox/handoffs/handoffs-milestone-1/ho-m1-14-d17-quality-attributes/00-index\|HO-M1-14]]. Tran Nhat Minh chốt dạng một điểm, ràng buộc nguồn, quy tắc chọn. Nội dung là đề xuất, chờ review; ví dụ D16 thêm 2026-11-29 từ bản đang gộp. 2026-12-02: gộp `main` (5 conflict), rà ba đoạn D16 theo bản gộp đã merge (CP PR #126) và cập nhật PQ-42, PQ-55, PQ-58, 59, 61, Contract 1.0.0, Forum D04; Tran Nhat Minh xác nhận D17 là design của PP nên các điểm dựa trên nguồn chưa chốt do PP quyết, không chờ CP hay Squad 10 |
| Image Flow (D19, S2-35) | 🟡 2026-12-01 (Luong Chi Bach): [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/00-index\|D19]] có plan, walkthrough và ba sequence S7 → S9 (upload logo, upload ảnh phòng, đọc ảnh) trong folder D19; chưa commit. Đề xuất 📝 chờ PQ-68 (chưa ghi vào sổ PQ); phần outbox dựa trên PQ-48, PQ-52 (team PP duyệt 2026-11-30). **Đổi tài liệu nguồn thì sửa D19 cùng PR theo §6.11** |
| Report M1 (PLAN-M1-04) | 🟡 Tạo 2026-11-29: bộ LaTeX `documents/reports/m1-report/` build được, chưa chương nào viết; nội dung chỉ lấy từ PLAN-M1-02 (§3g). Chương 4.4, 7.1, 9 và hình headless bị chặn vì D16, D18, D17, S2-08 chưa có (ghi 2026-11-29; hình headless C4 07 vẽ ngày 2026-11-30). Xem [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/03-chapter-source-map\|bảng chương]] |
| Bản nộp M1 (`submissions/milestone-1/`) | 🟡 2026-12-02: có bản điền Project Charter (`.docx`, nháp Markdown ở `group-contract/01-project-charter-milestone-1.md`) và Contribution Declaration (`.xlsx`, điền đủ, mọi task Done theo yêu cầu người dùng; ngày xong của việc report lấy theo ngày hạn) từ biên bản họp và GitHub; charter còn ô `[TO FILL]` chờ người dùng xác nhận (PM, Group A/B, tên đầy đủ giảng viên, chữ ký). Report PDF chưa đưa vào (chờ PLAN-M1-04 xong). 2026-12-03: Contribution thêm khối M2 ghi service owner (Sprint 2 Backlog §3.6). Xem §3i |
| Kế hoạch deploy M2 | PLAN-M2-01 🟡 In Progress, giai đoạn GĐ0; **phương án A (thuần GCP, 3 tài khoản, 10 VM) chốt 2026-11-25**; còn 3 PQ chặn GĐ1 — xem §3f và [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap\|Roadmap]] |

Chỉ cập nhật trạng thái khi có bằng chứng trong tài liệu hoặc xác nhận của người dùng. Không tự suy diễn tiến độ, quyết định đã duyệt, đóng góp thành viên hay trạng thái triển khai.

## 2. Cấu trúc thư mục và trách nhiệm

| Thư mục                                        | Trách nhiệm                                                                                                                                                                                                                                                                                                                                                                           |
| ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `assignment-requirements/`                     | Lưu yêu cầu assignment và nguồn chính thức. Phải tuân thủ nghiêm ngặt; ưu tiên tối đa hóa điểm theo rubric tại `milestone-1/01-milestone-1-overview.md`; lịch progress meeting tuần 5 tại `milestone-1/02-milestone-1-progress-meeting.md`. Không sửa nội dung PDF nguồn.                                                                                                                                                                                                |
| `assignment-requirements/clarifications/`     | Lưu từng lượt hỏi – đáp làm rõ yêu cầu với giảng viên (câu hỏi, câu trả lời nguyên văn, cách hiểu đã chốt, tác động). **Bắt buộc đọc trước mỗi phiên làm việc** — xem §3d.                                                                                                                                                                                                                  |
| `assignment-requirements/forum-qna/`          | Lưu các thread thảo luận trên forum khóa học giữa giảng viên và sinh viên (kể cả câu hỏi của nhóm khác). **Câu trả lời của giảng viên được tính là requirement**, cùng mức ưu tiên với `clarifications/`. **Bắt buộc đọc trước mỗi phiên làm việc** — xem §3e.                                                                                                                                  |
| `c4-rules/`                                    | Bộ quy tắc bắt buộc khi thiết kế, vẽ, review và giải thích sơ đồ C4 (nguồn: CTER AI Harness `domains/system-architecture.md` và `skills/c4/`, cùng quy ước riêng của dự án về Excalidraw và multi-instance). Ưu tiên cao hơn `knowledge/` và sơ đồ cũ.                                                                                                                                |
| `communications-chanel/`                       | Trình bày cách nhóm/squad liên lạc (kênh, mục đích, quy ước). Dùng làm insight cho report, teamwork evidence và Project Charter; cập nhật khi nhóm đổi kênh hoặc cách phối hợp. Không lưu nội dung tin nhắn riêng tư.                                                                                                                                                                 |
| `codebase/`                                    | Chứa các repository ứng dụng sẽ được clone vào sau này. Thư mục này bị ignore toàn bộ; không đưa mã ứng dụng vào repository master.                                                                                                                                                                                                                                                   |
| `design-rationales/`                           | Lưu các quyết định/đề xuất thiết kế kỹ thuật. Mọi prompt thể hiện ý định thay đổi kỹ thuật phải được ghi lại tại đây; phân biệt rõ đề xuất với quyết định đã duyệt.                                                                                                                                                                                                                   |
| `documents/`                                   | Lưu tài liệu phi kỹ thuật của dự án, ví dụ branding và tài liệu stakeholder. Branding ở `documents/system-branding/` là design guideline bắt buộc (§3l).                                                                                                                                                                                                                                                                                                     |
| `group-contract/`                              | Lưu nội quy, cam kết và quy trình phối hợp của dự án.                                                                                                                                                                                                                                                                                                                                 |
| `group-contract/pool/`                         | Theo dõi điểm/đóng góp từng thành viên cùng tiêu chí và bằng chứng; không tự chấm hoặc ghi điểm nếu chưa có căn cứ/xác nhận.                                                                                                                                                                                                                                                          |
| `knowledge/`                                   | Lưu kiến thức vận dụng cần tham khảo, đánh giá và cân nhắc trong dự án.                                                                                                                                                                                                                                                                                                               |
| `meeting-minutes/`                             | Lưu biên bản họp dạng Markdown raw. Giữ nguyên nội dung ghi nhận; chỉ bổ sung cấu trúc metadata/điều hướng cần thiết theo Obsidian Skills.                                                                                                                                                                                                                                            |
| `obsidian-skills/`                             | Chuẩn tài liệu bắt buộc. Mọi tài liệu viết hoặc chỉnh sửa trong dự án phải strictly follow các quy định tại đây. Là **repo Git riêng** (`https://github.com/lbibi1805-dot/eobii-obsidian-skills.git`), repository master bỏ qua bằng `.gitignore`: nội dung nằm ở `obsidian-skills/obsidian-skills/`, clone máy mới phải clone thêm repo này.                                                                                                                                                                                                                                                                      |
| `sandbox/`                                     | Lưu planning theo dự án/task và handoffs. Mỗi plan/handoff là **một folder có mã định danh** và có dòng trong `sandbox/status-tracking.md` — xem §3c. Handoff có thể ngắn gọn, nhưng phải liên kết tới tài liệu liên quan; khi tạo rationale mới, thêm liên kết tới rationale trong handoff thích hợp.                                                                                                                                                                                            |
| `submissions/`                                 | Lưu **bản cuối nộp lên Canvas** theo milestone: `submissions/milestone-1/`, `submissions/milestone-2/`. Chỉ chứa file nộp (`.docx`, `.xlsx`, `.pdf`, `.zip`) đã điền từ mẫu trong `templates/` và report đã build; nội dung gốc vẫn ở nơi nguồn (charter nháp ở `group-contract/`, report ở `documents/reports/`, đóng góp ở biên bản họp). Có `00-index.md` liệt kê file và trạng thái. Xem §3i.                                                                    |
| `technical-documents/`                         | Lưu tài liệu kỹ thuật, kiến trúc, SRS/technical updates và các thay đổi kỹ thuật. Mọi thay đổi code/thiết kế kỹ thuật phải cập nhật tài liệu liên quan tại đây.                                                                                                                                                                                                                       |
| `technical-documents/devops/`                  | Registry các biến/cấu hình kiểm soát build, environment và deploy. Với mỗi biến cần ghi tên, mục đích, môi trường/phạm vi, bắt buộc hay tùy chọn, nguồn/owner, quy tắc giá trị và có phải secret hay không. Không commit giá trị secret.                                                                                                                                              |
| `templates/`                                   | Lưu các mẫu tài liệu dùng cho công việc dự án; bổ sung mẫu khi có nhu cầu thực tế, không tạo placeholder. Mẫu biên bản họp nằm tại `templates/01-meeting-minutes/`.                                                                                                                                                                                                                   |
| `templates/03-team-charters/`                  | Mẫu Project Charter chính thức của khóa học (`ProjectCharterTemplate.docx` + `.pdf`). Không sửa file mẫu. Khi được yêu cầu điền: soạn bản nháp Markdown trước tại `group-contract/01-project-charter-milestone-1.md` (theo chuẩn obsidian-skills, thêm vào `group-contract/00-index.md`), sau đó điền bản copy `.docx` vào `submissions/milestone-<n>/` (§3i). Chưa điền khi người dùng chưa yêu cầu. |
| `templates/04-milestone-1-contribution-forms/` | Mẫu Contribution Declaration chính thức (`TeamworkContribution.xlsx`: task × thành viên, Assigned Tasks / Target Date / Date Completed). Không sửa file mẫu; chỉ điền bản copy (đặt ở `submissions/milestone-<n>/`, §3i) bằng dữ liệu có bằng chứng từ biên bản họp (§3h), GitHub và `group-contract/pool/`.                                                                                                            |
| `templates/05-milestone-1-report-template/`    | Mẫu format **report Milestone 1** (LaTeX/XeLaTeX). Report phải theo **y hệt format** của `report.tex` tham chiếu; bản đang viết là bộ LaTeX tại `documents/reports/m1-report/` (§3g). Không sửa `report.tex`, các PDF và `contribution-form.tex` (chỉ là tham chiếu). Quy tắc format chi tiết tại `templates/05-milestone-1-report-template/00-index.md`.                              |

Mọi thư mục dùng để chứa tài liệu Markdown phải có `00-index.md` làm mục lục. Thư mục chỉ chứa code, PDF hoặc media không bắt buộc có index; các thư mục nội dung hiện chưa có tài liệu vẫn chỉ có index, không tạo placeholder.

## 3. Quy tắc bắt buộc khi viết tài liệu

**Strictly follow `obsidian-skills/` khi tạo hoặc chỉnh sửa bất kỳ tài liệu nào trong dự án — không có ngoại lệ.** Trước khi viết, đọc `obsidian-skills/obsidian-skills/04-vault-conventions.md`; khi vẽ sơ đồ, làm theo §3n và `05-excalidraw.md`, `06-excalidraw-generation-pitfalls.md`; khi dùng chart số liệu, làm theo `01-obsidian-charts.md` và/hoặc `02-obsidian-chartsview.md`.

- **Cấm dùng dấu em-dash (`—`, U+2014)** khi viết code (kể cả comment, chuỗi, commit message) và khi soạn bất kỳ tài liệu nào (note Obsidian, LaTeX, charter, report, biên bản bổ sung, `.docx`). Thay bằng dấu `:`, `,`, `;`, ngoặc đơn, hoặc gạch nối `-` có khoảng trắng hai bên. Áp dụng cho mọi nội dung mới hoặc đoạn đang sửa; xem [[obsidian-skills/04-vault-conventions#4. 🚫 Không dùng em-dash|Vault Conventions §4]].
- Note nội dung phải theo thứ tự: frontmatter, một H1, callout `[!abstract]` tóm tắt, điều hướng, nội dung, và `## 🔗 Liên kết kiến thức`.
- `00-index.md` là mục lục, không phải note nội dung: có frontmatter `tags: [moc, ...]`, H1, abstract, link lên index cha và bảng danh sách các note/thư mục con.
- Dùng wikilink đường dẫn đầy đủ theo quy ước vault; cập nhật index của thư mục và index cha khi thêm, đổi tên hoặc xóa tài liệu.
- **Sơ đồ vẽ bằng Excalidraw, không dùng Mermaid** (§3n). Chart phải khai báo đúng cú pháp plugin; radar dùng thang 1–5 và `beginAtZero: true`.
- Biên bản họp giữ nội dung raw; không diễn giải lại quyết định hay phát biểu. Có thể thêm frontmatter, tiêu đề, abstract và điều hướng để đáp ứng chuẩn.
- **Biên bản họp mới bắt buộc tạo từ `templates/01-meeting-minutes/01-meeting-minutes-template.md`** — giữ đủ các mục của mẫu (stand-up phải có did/do/blocks cho từng thành viên theo TW-S04); mục nào không có nội dung thì ghi "Không", không xóa mục. Đặt tên file `NN-YYYY-MM-DD-<loai-hop>.md` và thêm vào `meeting-minutes/00-index.md`.
- **Biên bản họp chia folder theo sprint** (1 sprint = 1 tuần): mọi biên bản đặt trong `meeting-minutes/sprint-N-DD-MM-YYYY/`, với `N` là số sprint và `DD-MM-YYYY` là ngày bắt đầu sprint (ngày Sprint Planning), ví dụ `meeting-minutes/sprint-1-22-11-2026/`. Không đặt biên bản trực tiếp ở `meeting-minutes/`.
  - Mỗi folder sprint có `00-index.md` (MOC) liệt kê biên bản của sprint đó, link ⬆ lên `meeting-minutes/00-index.md`; `meeting-minutes/00-index.md` liệt kê từng folder sprint, không liệt kê trực tiếp từng biên bản.
  - `NN` trong tên file đánh số lại từ `01` trong mỗi folder sprint, theo thứ tự thời gian.
  - Điều hướng của biên bản trỏ về index sprint và Meeting Minutes; tạo folder sprint mới khi có buổi Sprint Planning của sprint mới.
- Khi viết report, Project Charter hoặc tài liệu teamwork có nhắc tới cách nhóm phối hợp, đối chiếu và trích dẫn `communications-chanel/`; nếu thực tế khác tài liệu, hỏi người dùng trước khi cập nhật.
- **Project Charter** (M1-D02, TW-E04; thiếu bị phạt 2 điểm theo P4): giữ đúng cấu trúc `templates/03-team-charters/ProjectCharterTemplate.pdf` (General Project Information → Project Details: Vision, Success Metrics, Risks, Milestones, Team Rules → Approval Signatures). Nội dung charter viết bằng tiếng Anh để chuyển thẳng sang `.docx`; phần khung Obsidian và ghi chú viết tiếng Việt. Trường chưa có căn cứ ghi `[CẦN ĐIỀN: ...]`, không tự bịa tên thành viên, PM, lecturer hay ngày.
- **Report Milestone 1** (M1-D01): viết trong bộ LaTeX `documents/reports/m1-report/` (tách từ `m1-report-skeleton.tex` ngày 2026-11-29), nội dung đồng bộ từ PLAN-M1-02 theo §3g; format bắt buộc theo `templates/05-milestone-1-report-template/` — giữ nguyên preamble và thứ tự Title page → Declaration → Abstract → TOC/LOF/LOT → nội dung → Pre-submission Checklist (Rubric) → Appendix → References; mọi hình có caption + "Explanatory note", mọi bảng dùng booktabs có caption. Nội dung report viết tiếng Anh; chỗ chưa có căn cứ giữ `[TO FILL: ...]`, không tự bịa tên thành viên/ngày. Squad data model dạng gộp CP + PP (xem Forum Discussion 01).
- **Contribution Declaration** (TW-S09, TW-E01, P2): điền theo `templates/04-milestone-1-contribution-forms/TeamworkContribution.xlsx`; mỗi thành viên phải có deliverable/feedback cho đủ 5 nhóm việc của TW-S07 và kèm bằng chứng GitHub. Không tự ghi đóng góp khi chưa có bằng chứng/xác nhận.

## 3b. Cấp độ mục tiêu: luôn thiết kế theo Ultimo

**Mọi thiết kế, sơ đồ, data model, API contract, kế hoạch và triển khai mặc định nhắm cấp Ultimo** (cấp cao nhất trong Simplex / Medium / Ultimo), để đạt dải Excellent của rubric. Lý do và trade-off: [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale|Ultimo Target Tier Rationale]].

| Mảng | Mục tiêu Ultimo | Requirement |
|---|---|---|
| Backend | Microservices + Kafka giữa service, DB riêng mỗi service, API Gateway, Service Discovery có credential, rate limit, circuit breaker, giao tiếp PMS qua Kafka | BE-U01 → BE-U09 |
| Frontend | Headless component, giữ tầng UI / hook / service (+ state riêng) | FE-U01, FE-U02, FE-L01 → FE-L05 |
| Deployment (M2) | ≥ 5 máy/team theo phân bổ Máy 1–5, Docker hóa; Kubernetes là điểm cộng | DEP-U01 → DEP-U06 (kế hoạch: §3f) |
| Tích hợp | Kafka request/response với partner thật, correlation, resend | INT-U01 → INT-U03 |
| Teamwork | DoD dạng checkbox, < 10% task Done không hợp lệ, contract có ví dụ JSON | TW-U01 → TW-U06 |
| Tính năng PP | Mọi ID `PP-*-U*`; nhóm không có Ultimo (2.4 Phòng, 2.8 Giảm giá) thì làm cấp cao nhất có | PP SRS |

1. **Ultimo không có nghĩa là bỏ cấp dưới.** Yêu cầu Simplex/Medium **không bị thay thế** vẫn phải đáp ứng (ví dụ email kích hoạt, validate ở cả FE và BE, archive phòng). Chỉ bỏ cách làm cũ khi bản gốc ghi rõ cấp cao **thay thế** nó (JWS → JWE, thanh toán trực tiếp → escrow, REST/Socket → Kafka, N-Tier → microservices); khi đó chỉ thiết kế và demo bản thay thế.
2. Mỗi thành phần thiết kế phải trace được tới ID requirement; khi review, kiểm tra đủ ID Ultimo **và** các ID cấp dưới còn hiệu lực.
3. **Không tự hạ cấp.** Muốn hạ một mảng xuống Medium/Simplex (do thời gian, nhân lực, rủi ro M2) thì phải hỏi người dùng, sau đó ghi rationale mới và cập nhật bảng trạng thái §1.
4. Chỗ requirement mơ hồ (danh sách trong [[assignment-requirements/vi/03-provider-portal-srs-vi#Các điểm bất thường trong bản gốc|PP SRS — điểm bất thường]]) thì trước hết tra [[assignment-requirements/clarifications/00-index|Clarifications]] (§3d); nếu chưa có câu trả lời của giảng viên mới chọn cách hiểu đáp ứng mức Ultimo chặt hơn và ghi lại giả định.
5. **Bonus feature ([[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]])**: PP-MONEY-U01 (escrow), PP-EVENT-U01, PP-EVENT-U02 (thông báo sự kiện favorite) và PP-SEARCH-M01 (FTS) là bonus - làm được cộng, không làm không trừ. **Vẫn thiết kế và làm cả 4** theo Ultimo; ghi nhãn 🎁 trong tài liệu và report. Bỏ một bonus = hạ cấp → theo mục 3. Phần bonus của CP (CP-MONEY-U04, CP-EVENT-U03, CP-SEARCH-M01) cũng tùy chọn → **đã chốt 2026-11-24: CP làm cả 3** (D02 N6, HO-M1-04); mock chỉ dùng nếu CP trễ.

## 3a. Quy tắc bắt buộc khi vẽ C4

**Mọi sơ đồ C4 (Context, Container, Component, Sequence, Deployment) phải vẽ bằng Excalidraw** theo hướng dẫn `obsidian-skills/obsidian-skills/05-excalidraw.md`, và strictly follow bộ quy tắc trong `c4-rules/` — không dùng Mermaid/PlantUML cho sơ đồ C4 chính thức.

1. Đọc theo thứ tự trước khi vẽ: `c4-rules/01-c4-modeling-rules.md` (nguồn ưu tiên cao nhất) → `02-c4-level-rules.md` → `03-excalidraw-c4-drawing.md` → `04-c4-review-and-discussion.md`.
2. Khi xung đột: `c4-rules/01` thắng các note còn lại; `c4-rules/` thắng `knowledge/`, tài liệu khóa học và sơ đồ cũ — ghi rõ convention đã dùng.
3. Luôn chạy mandatory checks **L1** (đủ Controller → Service → Domain Model ← Repository → database) và **L2** (`Discovery Service` cho microservices) trước khi hoàn thành.
4. **Container nhiều instance**: vẽ đúng N box giống nhau chồng lên nhau, lệch nhẹ (phải + xuống) để thấy là nhiều instance, box trên cùng ghi `<Name> x N`; autoscale vẽ theo số tối thiểu và ghi `Instances: min..max` (chi tiết MI-1 → MI-9 trong `c4-rules/03-excalidraw-c4-drawing.md`).
5. Lưu file `.excalidraw.md` trong `technical-documents/c4/`, kèm note giải thích (spec, traceability, design discussion 7 mục) và cập nhật index.
6. **Lưu dữ liệu vẽ dạng `json` thường, không `compressed-json`**, để diff đọc được khi review. Tắt tùy chọn "Compress Excalidraw JSON in Markdown" trong plugin Excalidraw của vault (đã tắt ngày 2026-11-26). Trước khi commit, chạy `grep -c compressed-json technical-documents/c4/*.excalidraw.md` phải ra 0 ở mọi file; file bị nén lại thì giải nén, không commit bản nén. Sơ đồ sinh bằng script dùng **ID block 8 ký tự ổn định và khớp** giữa `Text Elements` và JSON cho từng nhãn. Plugin dùng ID này để đọc đúng chữ. Giữ xuống dòng LF trong tệp sơ đồ để plugin nhận các khối. Xem [[design-rationales/architecture-design-rationales/10-feature-flow-traces-rationale#3. Cách sinh và kiểm tra sơ đồ|quy ước Excalidraw đã kiểm cho D14]].
7. **Sinh Excalidraw bằng script** (D08, D10, D15 đã làm) theo cách của D08: box là hình chữ nhật cộng **chữ tự do** (tên, `[Kind: tech]`, mô tả) nhóm cùng box; nhãn mũi tên là chữ tự do đặt **cạnh** đường kẻ; legend có **hình mẫu** cho từng loại element và nét liền/đứt. Id của **text element** phải đúng **8 ký tự chữ hoặc số** (plugin đọc `## Text Elements` theo mẫu `text ^xxxxxxxx`; id dài hơn hoặc có `_` làm chữ của nhiều element dồn vào một box) và text không có dòng trống. Nếu buộc phải gắn chữ vào box hay mũi tên thì Excalidraw tự xuống dòng theo bề rộng box trừ 10 px và nhãn mũi tên theo `max(0.7 x bề ngang mũi tên, 11 x cỡ chữ)`, chữ cao hơn box thì box bị kéo giãn. Chọn bố cục để **không có đường cắt nhau** (đặt hộp trung gian như Gateway ngay trên khe giữa các máy, gom kho theo cột) và kiểm nhãn không chạm box, đường kẻ, viền khung. Mở file trong Obsidian một lần trước khi commit (D15 gặp cả hai lỗi ngày 2026-11-26, đã vẽ lại).

## 3c. Quy tắc bắt buộc cho `sandbox/`: mã định danh và status tracking

**Strictly follow — không có ngoại lệ.** Mọi plan và handoff phải có mã định danh ở **tên folder** và phải được theo dõi trong [[sandbox/status-tracking|Status Tracking]].

| Loại | Mã định danh | Tên folder | Vị trí |
|---|---|---|---|
| Plan | `PLAN-M<n>-<NN>` | `plan-m<n>-<NN>-<slug>/` | `sandbox/planning/plan-milestone-<n>/` |
| Handoff | `HO-M<n>-<NN>` | `ho-m<n>-<NN>-<slug>/` | `sandbox/handoffs/handoffs-milestone-<n>/` |

1. **Mỗi plan/handoff = một folder** mang mã định danh (ví dụ `sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/`). Tên file bên trong không bắt buộc có mã, nhưng frontmatter của file chính và của `00-index.md` trong folder phải có `id: <MÃ>`. Không đặt file plan/handoff trực tiếp trong folder milestone.
2. `NN` tăng dần trong từng milestone và loại, **không tái sử dụng** kể cả khi plan/handoff bị hủy. Trước khi cấp mã mới, đọc `sandbox/status-tracking.md` để lấy số kế tiếp. **Handoff đi kèm một plan lấy cùng số với plan đó** (PLAN-M2-07 ↔ HO-M2-07, chốt 2026-12-19) và link chéo với plan; chỉ handoff không gắn plan nào mới lấy số kế tiếp chưa dùng.
3. Mỗi folder có `00-index.md` (MOC) link ⬆ lên index milestone; index milestone liệt kê folder theo cột ID.
4. **`sandbox/status-tracking.md` là một bảng duy nhất** chứa mọi plan và handoff. Bất cứ khi nào tạo plan/handoff, đổi trạng thái, đổi owner, hoàn thành hay hủy → cập nhật dòng tương ứng **cùng đợt** với thay đổi. Có plan nào thì phải có dòng ở đây; không xóa dòng cũ.
5. Trạng thái chỉ dùng: ⚪ Draft · 🟡 In Progress · 🔴 Blocked · 🟢 Done · ⚫ Cancelled. Owner và tiến độ chỉ ghi khi có căn cứ/xác nhận (theo §1); chưa có thì `[CẦN ĐIỀN]`.
6. Plan và handoff liên quan nhau thì liên kết chéo bằng mã (cột "Liên kết liên quan" và trong nội dung note).
6b. **Plan/handoff có đầu ra nằm ngoài `sandbox/`** (slide, tài liệu, sơ đồ, file xuất) thì `00-index.md` và note chính phải có mục `## 📦 Output` link tới mục lục của đầu ra và từng file chính: wikilink cho note `.md`, link Markdown đường dẫn tương đối cho `.html`, `.pptx`, `.pdf`. Không chỉ ghi tên file dạng code. Mẫu: [[sandbox/handoffs/handoffs-milestone-1/ho-m1-08-progress-meeting-slides/00-index\|HO-M1-08]].
7. **Pending questions tập trung một chỗ.** Mỗi plan có câu hỏi mở / quyết định chờ duyệt thì gom vào **một folder** `NN-pending-questions/` trong folder plan (ví dụ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|PLAN-M1-02 Pending Questions]]), chia note theo nhóm người chốt, mã `PQ-NN`. Note design / walkthrough **không** giữ bảng câu hỏi riêng, chỉ để một dòng trỏ về folder này.
8. **Sau mỗi giai đoạn trong plan hoàn thành** (ví dụ xong walkthrough một design D-NN, xong một sprint, hay nhận trả lời giảng viên / CP): rà và **cập nhật toàn bộ pending questions** cùng đợt - thêm câu hỏi mới phát sinh, đổi trạng thái, chuyển mục đã chốt sang lịch sử kèm nguồn chốt, cập nhật dashboard (số mục mở, design bị chặn) và bảng tra mã gốc. Chưa cập nhật pending questions thì giai đoạn chưa được coi là xong.
9. **Plan mới phải có mục `## 🧭 Design Source`** trong `00-index.md` trỏ về PLAN-M1-02; thay đổi design sửa trong PLAN-M1-02, không mở plan mới (§3k).

## 3d. Quy tắc bắt buộc: đọc và ghi `clarifications/`

**Strictly follow — không có ngoại lệ.** `assignment-requirements/clarifications/` lưu các lượt hỏi – đáp làm rõ yêu cầu với giảng viên.

1. **Mỗi phiên làm việc**, trước khi thiết kế, review, lập kế hoạch hay trả lời câu hỏi về yêu cầu: đọc [[assignment-requirements/clarifications/00-index|Clarifications]] và các note liên quan tới việc đang làm.
2. **Thứ tự ưu tiên khi diễn giải yêu cầu:** câu trả lời đã có của giảng viên trong `clarifications/` hoặc `forum-qna/` (§3e) > bản gốc PDF trong `assignment-requirements/` > bản dịch `vi/` > giả định của nhóm. Nếu clarification khác bản gốc, làm theo clarification và trích dẫn mã `CL-NN` trong tài liệu/rationale liên quan.
3. Với chỗ mơ hồ (§3b.4): kiểm tra `clarifications/` trước; chỉ khi chưa có câu trả lời mới chọn cách hiểu Ultimo chặt hơn và ghi giả định — đồng thời đề xuất người dùng hỏi giảng viên.
4. Ghi mỗi lượt làm rõ thành một note `NN-YYYY-MM-DD-<chu-de>.md` với `id: CL-NN`, theo quy ước trong index của folder: câu hỏi và câu trả lời giữ **nguyên văn**, tách riêng phần "Cách hiểu đã chốt" và "Tác động". Cập nhật bảng trong `clarifications/00-index.md`.
5. Khi một clarification làm thay đổi cách hiểu yêu cầu: cập nhật tài liệu bị ảnh hưởng (`technical-documents/`, `design-rationales/`, plan trong `sandbox/`) cùng đợt và đổi trạng thái note sang 🔁 Đã áp dụng.
6. Không tự ghi câu trả lời của giảng viên khi chưa có bằng chứng từ người dùng.

## 3e. Quy tắc bắt buộc: forum Q&A cũng là requirement

**Strictly follow — không có ngoại lệ.** [[assignment-requirements/forum-qna/00-index|Forum Q&A]] lưu thread forum giữa giảng viên và sinh viên. **Câu trả lời của giảng viên trên forum được tính là requirement** khi thiết kế, review, lập kế hoạch, viết report và trả lời câu hỏi về yêu cầu — kể cả khi người hỏi là nhóm/squad khác.

1. **Mỗi phiên làm việc** đọc `forum-qna/00-index.md` và note `03-interpretation.md` của các thread liên quan, cùng lúc với `clarifications/` (§3d.1).
2. Mức ưu tiên ngang `clarifications/` (§3d.2). Nếu forum và clarification mâu thuẫn, lấy câu trả lời **mới hơn**; không rõ ngày thì hỏi người dùng. Trích dẫn thread bằng tên folder (ví dụ `Forum D02 §3d`) trong tài liệu/rationale liên quan.
3. Mỗi thread = folder `discussion-NN/` gồm `00-index.md`, câu hỏi và câu trả lời **nguyên văn** (chỉ sửa định dạng Markdown), và `03-interpretation.md` (Cách hiểu đã chốt + Tác động). Cập nhật `forum-qna/00-index.md` khi thêm thread.
4. Khi thread mới làm thay đổi cách hiểu: cập nhật tài liệu bị ảnh hưởng (`technical-documents/`, `design-rationales/`, `sandbox/`, AGENTS.md) cùng đợt như §3d.5.
5. Các điểm đã chốt từ forum đang có hiệu lực (chi tiết trong từng `03-interpretation.md`):
   - **D01 — Data model:** một ký hiệu ERD thống nhất với team CP; ERD chia boundary theo microservice; tham chiếu liên service vẽ nhất quán; squad data model dạng **gộp CP + PP** (quá lớn thì ảnh + hyperlink).
   - **D02 — PMS:** cả 4 team của 2 squad phải đóng góp và **kết nối** PMS; PP phải publish phòng lên PMS; PMS contract riêng với squad partner, mỗi bên giữ một bản trong repo; được dùng mock app cho partner nếu partner trễ.
   - **D02 — Teamwork:** mọi task giao qua **GitHub Project** (link với issue); biên bản stand-up đặt ở cột **Documentation**, retrospective ở cột **"Retrospective Meeting"** của GitHub Project — bản Markdown trong `meeting-minutes/` chỉ là bản lưu, **không thay thế** việc đăng lên GitHub Project.
   - **D02 — Khác:** "≥ 2 quốc gia" = nơi chỗ ở tọa lạc; Máy 4 chung Kafka + API Gateway + Service Discovery là đủ; 5 máy là điều kiện HD (giữ theo §3b); thiết kế Ultimo ở M1 không bị ảnh hưởng nếu M2 không đạt Ultimo.
   - **D03 — Gói PMS và escrow:** "premium membership" ở PP-PMS-S02 là gói PMS 200 USD/năm của provider, không phải Premium của khách; gói hết hạn thì mọi nền tảng trên PMS không còn truy cập phòng đó. Escrow thay luồng thanh toán Medium ở Milestone 2; ở Milestone 1 escrow là tùy chọn, và khi chọn escrow thì không phải làm thêm luồng Medium cho các booking đó (PP SRS v1.2 §2.6.3).
   - **D04 — Thu hồi token và BE-M07, BE-M08:** mọi token backend cấp cho frontend, sau đăng nhập local hay SSO, phải bị thu hồi khi logout và kiểm qua Redis riêng (PP-LOGIN-M04); token đã logout không được dùng (cách nhóm đọc câu về giải mã ở `discussion-04/03-interpretation.md` §2). BE-M07, BE-M08 vẫn bắt buộc ở microservices.
   - **D05 — Search, PMS, quantity:** search trả CP **danh sách provider** (rating, khoảng giá) trước, phòng trống chỉ trả cho một provider đã chọn; CP tự quyết cách hiển thị. **PMS bắt buộc ở Ultimo**, không phải bonus. `quantity` của listing = số phòng của một loại phòng.
   - **D06 — Squad data model:** mỗi team nộp một squad data model và bản của CP, PP phải **giống hệt**. Nếu CP trễ: report ghi **deadline tích hợp** đã giao cho CP, và biên bản stand-up ngay trước và đúng ngày deadline phải ghi bị CP block; không ghi thì bị trừ teamwork.
   - **D07 — ARCH-D02:** ở Ultimo, service được chọn phải **tự** giao tiếp trực tiếp với partner (CP) và với hệ thống ngoài; PMS và storage ngoài on-premise (R2) là hệ thống ngoài; report M1 phải bao mọi tính năng M2. Chi tiết: `discussion-07/03-interpretation.md`.
   - **D08 — Headless:** được dùng Radix, Base UI, ShadCN; headless phải để Business UI tùy biến theo trang.
   - **Forum Discussion 09 — Mức chi tiết ERD:** quan hệ cross-team chỉ bắt buộc thể hiện rõ giữa entities; field tham gia quan hệ là khuyến khích để dễ đọc, không bắt buộc nếu làm diagram phức tạp.
   - **Forum Discussion 10 — Direct communication qua Gateway/Kafka:** API Gateway chỉ xác thực, giới hạn tốc độ và forward request vẫn được coi là giao tiếp trực tiếp với partner subsystem. Kafka request/response trực tiếp giữa partner và microservice PP cũng thỏa ARCH-D02. Catalogue qua PP-API-01 đạt điều kiện partner nếu Gateway không thêm service nghiệp vụ trung gian.
   - **Forum Discussion 11 — Ultra HD và PMS liên squad:** PMS "Ultra HD" thuộc Ultimo và **phải làm với squad khác**; mock **không** được tính cho PMS (thay phần mock của D02 cho riêng PMS). CP phải hiển thị provider và phòng của PP squad partner; team nào bỏ PMS cũng không ảnh hưởng team khác. Rating/review phải hiển thị cho khách nền tảng partner để đạt điểm tối đa. Thanh toán cho booking liên squad là Ultra HD: nhóm tự đề xuất rồi thảo luận với giảng viên.
   - **Forum Discussion 12a — Dữ liệu khách:** CP gửi kèm dữ liệu khách trong booking request; PP được lưu thông tin liên lạc tối thiểu trong Booking để khỏi hỏi lại CP; bỏ qua luật lưu giữ dữ liệu khách của Pháp, Đức.
   - **Forum Discussion 12b — Kafka thay REST:** search và booking request CP → PP giữ Kafka như SRS. Lý do: nhiều service nghe chung topic (ví dụ Room và Analytics), giảm coupling, scale bằng consumer group và partition thay vì discovery server.

## 3f. Quy tắc bắt buộc: deploy M2 làm tuyến tính theo PLAN-M2-01

**Strictly follow — không có ngoại lệ.** Mọi việc về deploy (hosting, VM, Docker, mạng, domain, CI/CD, Kubernetes, drill, môi trường demo) đi theo [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]] (giai đoạn GĐ0 → GĐ7, quyết định, PQ). **Chi tiết thực thi** (code pipeline, Compose từng máy, guide từng bước trên VM) viết ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/00-index|PLAN-M2-07 Rollout]]; PLAN-M2-01 chỉ nhắc và link sang (người dùng chốt 2026-12-15). Trạng thái từng mục chỉ ghi ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking|PLAN-M2-07 Plan Status Tracking]] (đổi trạng thái, ghi ngày, bằng chứng; không xóa dòng). Chỉ **một môi trường**, CI tự deploy khi merge vào `main`. Phạm vi PP: phần PP, phần chung (Kafka, Edge Proxy Máy 4) và PMS (Máy 5); **không động vào phần của CP**. Claude viết code, script qua PR; thao tác trên VM do người dùng làm theo guide, **hoặc Claude tự SSH làm trong phiên của Luong Chi Bach khi Luong Chi Bach đã cho phép việc đó** (đổi 2026-12-30; điều kiện ở mục 11 bên dưới). Không mở plan deploy thứ ba; muốn đổi hướng thì sửa hai plan này.

| Context | Giá trị (cập nhật 2026-12-15) |
|---|---|
| Tài liệu nguồn | "RoomScanner – Kế hoạch phân bổ và sử dụng VM (Ultimo)" (`@Neko`, 23/11/2026, **bản chốt 25/11/2026**), file ở thư mục cha của repository, không được Git theo dõi; nội dung đã đưa vào PLAN-M2-01. Khi hai bên khác nhau thì **theo PLAN-M2-01** (đã đối chiếu DR-01 → DR-24; điểm 🔴 còn chờ PQ). File đổi thì đối chiếu lại và cập nhật plan cùng đợt |
| Phương án | ✅ **Oracle Cloud** (chốt 2026-12-13, PQ-121; [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure\|PLAN-M2-01 §10]]; [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale\|Rationale Hosting]] H8): 10 VM A1.Flex ARM trên 3 tài khoản, 2 của anh Ngọc (CP), 1 của Tran Dinh Hai (PP). Phương án A (thuần GCP, chốt 2026-11-25, PQ-104) và B (AWS + GCP) **không dùng**, giữ làm lịch sử |
| Phân bổ máy | ✅ **Mọi DB của PP ở Máy 6**: 15 PostgreSQL + 4 Redis + 1 Elasticsearch, không standby (PQ-44, PQ-119 (d), chốt 2026-11-25, Tran Dinh Hai xác nhận trực tiếp; [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale 04]]). 10 VM, region asia-southeast1. Mỗi team: Máy 1, 2 (backend, e2-standard-2), Máy 3 (frontend, e2-small), Máy 6 (DB/cache, e2-standard-2); chung squad: Máy 4 (Kafka + Gateway + Discovery, e2-standard-2), Máy 5 (PMS, e2-medium) |
| Tài khoản và mạng | Tài khoản CP (anh Ngọc): Máy 4, Máy 6 PP (12 GB), Máy 1, 2, 3 CP, Máy 5 (6 GB). Tài khoản PP (Tran Dinh Hai, Singapore West): Máy 1, 2, 3 PP và máy database CP (6 GB). 10 VM nối nhau qua Tailscale (PQ-125, chốt 2026-12-14: tailnet gói Free, tag `tag:pp`, `tag:cp`, `tag:shared`); **10/10 VM đã vào tailnet (2026-12-14)**; tên máy theo mẫu `<team>-<số máy>-<vai trò>` (`pp-m1-services`, `shared-m4-gateway`, `pp-m6-db`...), xem [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/05-machine-access-guide\|HO-M2-01 05 Tra cứu máy]]. SSH cổng 22 chỉ nhận khóa; internet chỉ vào FE Máy 3 PP (80, 443), Edge Proxy 443 và Kafka 9093 ở Máy 4. VPC peering, IAP, Cloud NAT của phương án A không dùng |
| CPU Máy 6 | ✅ Ngân sách team duyệt 2026-11-30 (PQ-62) · 📝 **số ước tính, chưa đo**, đo ở GĐ2: 18% của 2 vCPU ở demo, 50% ở trần contract, mức cao 111%. Máy 6 không nâng tại chỗ được (tài khoản B hết 8 vCPU); thiếu thì chuyển Elasticsearch sang C, phải hỏi người dùng. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#3.2. CPU\|D05 §3.2]] và mục CPU ở §6.4 |
| Chi phí và lịch | **0 USD** phía PP: một tài khoản Pay-As-You-Go (PP; 2 tài khoản CP (anh Ngọc) cũng là Pay-As-You-Go (CP xác nhận 2026-12-14)), chỉ A1.Flex Always Free, quota chặn tài nguyên tốn tiền, budget báo 3 người (PQ-123). Máy chạy 24/7 từ khi dựng tới hết thời gian chấm (khoảng 09/02/2027); không Stop máy (Oracle có thể hết chỗ A1 khi bật lại) |
| Service PP | 7 service / 10 instance theo D03; Account, Booking, Search trên cả Máy 1 và 2 (đã chốt; Search ngày 2026-11-28, DR-01, PQ-117) |
| Giám sát PP | Cloud Monitoring, Cloud Logging, Ops Agent (GCP) không còn dùng. Đề xuất giám sát có sẵn của Oracle (OCI Monitoring, custom metrics, Alarms, Logging; không tự dựng Prometheus, Grafana), chờ PQ-124 ([[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09]] mục 0) |
| Compose và k3s | Docker Compose trước; k3s (DEP-U06) chỉ ở GĐ6 khi Compose đã ổn, không kịp thì bỏ (nguyên tắc đã chốt; điều kiện go/no-go chờ PQ-109) |
| Môi trường | **Chỉ một môi trường main** (PQ-122): dev chạy local bằng Docker Compose; quy tắc release R1 → R9 ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff#4.1. Quy tắc deploy (Luong Chi Bach chốt 2026-12-13, review PR #249)\|HO-M2-01 §4.1]] |
| Người phụ trách và runbook | Luong Chi Bach: CI/CD, dựng Máy 6 PP, phần chung Máy 4 (W6), giữ khóa CA nội bộ PP (từ 2026-12-15), quyền sudo user PP trên máy tài khoản anh Ngọc. Tran Nhat Minh: Máy 5 Shared PMS. Tran Dinh Hai: tailnet, 4 VM tài khoản PP, Console, chi phí. Việc từng người và danh sách TBD (T1 → T8): [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/00-index\|HO-M2-01 06 Runbook]] |
| Giai đoạn hiện tại | Xem [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap#1. Con trỏ hiện tại\|Roadmap §1]] (2026-12-14: **GĐ1** 🟡 theo Oracle; PQ-125 chốt Tailscale) |
| Đã chốt từ trước | Ultimo (§3b); Kafka 1 broker dùng chung CP; kho ảnh R2; 5 máy là điều kiện HD (Forum D02) |
| Sơ đồ và cấu hình deploy | ✅ D15 V1 → V3, V5 (2026-11-26): backup R2 private có bucket lock, locale, tên biến, TLS mọi chặng của PP (phần trên Máy 4 dùng chung CP đồng ý 2026-11-28, K78). ✅ V4 giám sát theo Rationale 09 GCP (Cloud Monitoring, Cloud Logging, Ops Agent trên Máy 1, 2, 6; Máy 4, 5 do chủ tài khoản C cài, CP K79); ✅ V6 → V12 team duyệt 2026-11-28, PQ-63 (circuit breaker cho service một instance, Edge Proxy chia 443 theo hostname, Cloud NAT và SSH qua IAP, Compose mỗi máy, GHCR, chỉ giữ backup ngoài GCP khi mất Máy 6, k3s). Sơ đồ chính thức: [[technical-documents/c4/08-deployment-provider-portal\|C4 Deployment]] |

1. **Thứ tự đọc mỗi phiên deploy:** `02-roadmap.md` §1 (con trỏ) → giai đoạn đang làm ở §3 → `09-pending-questions/` → note chuyên đề (03 → 08) của việc đang làm → [[technical-documents/devops/00-index|DevOps registry]]. Việc hạ tầng trên VM: đọc thêm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/00-index\|HO-M2-01 06 Runbook]] (context chung rồi folder của người làm). Vẫn đọc `clarifications/` và `forum-qna/` theo §3d, §3e.
2. **Tuyến tính:** chỉ làm giai đoạn đầu tiên chưa 🟢 trong GĐ0 → GĐ7; thiếu "Điều kiện vào" thì không bắt đầu. Việc của giai đoạn sau phát hiện sớm thì ghi vào checklist giai đoạn đó. Chỉ GĐ6 (Kubernetes) được bỏ qua, theo điều kiện go/no-go và phải ghi lý do.
3. **Đóng giai đoạn** khi đủ bằng chứng ra; cập nhật **cùng đợt**: con trỏ + bảng + nhật ký trong `02-roadmap.md`, toàn bộ pending questions (§3c.8), dòng PLAN-M2-01 trong [[sandbox/status-tracking|Status Tracking]], và §1 + bảng context ở trên nếu giá trị đổi.
4. Mã câu hỏi của PLAN-M2-01 bắt đầu từ **PQ-101** để không trùng PLAN-M1-02; điểm lệch của tài liệu nguồn dùng mã **DR-NN**, drill dùng **TNN** (`08-risks-and-drills.md`).
5. **Không tự tạo, xóa, nâng cấp tài nguyên cloud, mua domain hay mở port** khi người dùng chưa đồng ý; việc chốt phương án A **không** thay cho sự đồng ý này. Chỉ **một** tài khoản Pay-As-You-Go (tài khoản PP của Tran Dinh Hai) và **không đóng tiền**: chỉ tạo A1.Flex Always Free, không gỡ quota `squad9-free-limit`, không tạo Load Balancer hay ổ đĩa vượt 200 GB (PQ-123). Muốn tạo tài nguyên có phí phải hỏi người dùng trước. (Quy tắc cũ của phương án A: không nâng trả phí, ba tài khoản của ba người, DR-23.)
6. Trước GĐ3: khai báo biến vào DevOps registry (§4.4). Không đặt secret trong repository; IP public, IP Tailscale, khóa, auth key, mật khẩu chỉ ở env pool hoặc gửi riêng, không ghi vào repo, PR, issue. Bản sao cá nhân để ở `.local/` gốc repo (đã `.gitignore`); `~/.ssh/config` gọi `.local/ssh_config` bằng `Include`; lệnh trong repo chỉ dùng alias `m1` → `m6` hoặc tên Tailscale ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup|Setup secret cục bộ]], [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/02-command-cheatsheet|Cheatsheet]]). Mỗi bản clone bật hook `git config core.hooksPath .githooks`; không dùng `--no-verify` để vượt hook. **Agent không in hay chép nội dung `.local/`, env pool và file env thật** sang file trong repo, commit, PR, issue hay câu trả lời; chỉ được **đọc và dùng** trong phiên của Luong Chi Bach khi Luong Chi Bach đã cho phép việc đó (mục 11, đổi 2026-12-30); cần IP thì dùng alias hoặc `tailscale ip -4 <tên máy>` trong VM. Trong runbook HO-M2-01 06, mục chưa chốt ghi **TBD** kèm người chốt, chốt xong ghi ai và ngày, việc xong đổi trạng thái chứ không xóa dòng; repo phải public trong 24 giờ trước hạn nộp (TW-E02) nên cả lịch sử Git cũng phải sạch.
7. Sơ đồ deploy chính thức vẽ ở D15 bằng Excalidraw (§3a); Mermaid trong PLAN-M2-01 chỉ để lập kế hoạch.
8. Mọi ước tính RAM, CPU, chi phí, ngày trong plan là **đề xuất** tới khi đo hoặc được xác nhận.
9. Không cấu hình theo phương án A (GCP) hay B. Muốn đổi phương án: hỏi người dùng, sửa rationale, mở PQ mới (mã kế tiếp ghi ở index `09-pending-questions/`).
10. **Thiếu quyền truy cập thì dừng và hỏi.** Khi một việc cần quyền agent không có hoặc bị từ chối (SSH, token GitHub, tài khoản Oracle, Namecheap, Datadog, repo, trang cần đăng nhập): dừng việc đó, nói rõ thiếu gì và để làm gì, hỏi người dùng cung cấp credential hoặc tự làm bước đó. Không đoán mật khẩu, không thử đường vòng, không tự tạo tài khoản, token hay khóa thay người dùng. Credential người dùng cung cấp nằm ở `.local/` hoặc biến môi trường; agent dùng qua alias hay biến, không in ra, không ghi vào repo (§3f.6).
11. **Khi agent được SSH và dùng mật khẩu thật** (2026-12-30). Chỉ áp dụng cho phiên làm việc của **Luong Chi Bach**, leader và người phụ trách infra; phiên của thành viên khác vẫn theo luật cũ: không tự SSH sửa VM, không đọc mật khẩu thật. Luong Chi Bach phải cho phép rõ cho từng plan hoặc từng việc; được phép ở việc này không có nghĩa là được phép ở việc khác. Khi đã được phép: (a) chỉ vào máy của PP, Kafka và Edge Proxy ở Máy 4, PMS ở Máy 5, bằng alias và khóa có sẵn; không động vào phần của CP; (b) xem trạng thái và ghi lại cấu hình cũ trước khi đổi, có sẵn cách quay lại; (c) mật khẩu chỉ đi thẳng từ env pool sang `.env` hoặc GitHub secret, không hiện trong câu trả lời, log, commit hay tham số lệnh; (d) trước khi khởi động lại Kafka, xóa dữ liệu, xóa tài khoản hay làm dừng service đang chạy thì hỏi lại Luong Chi Bach ngay lúc đó, và với Kafka thì chờ CP trả lời; (e) làm xong thì ghi lại đã chạy gì, trên máy nào, kết quả ra sao vào plan.

## 3g. Quy tắc bắt buộc: report M1 đồng bộ từ PLAN-M1-02

**Strictly follow — không có ngoại lệ.** Report M1 viết theo [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/00-index|PLAN-M1-04]] trong bộ LaTeX `documents/reports/m1-report/`. Chi tiết R1 → R18 ở [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/02-source-sync-rules|Source Sync Rules]].

1. **Một nguồn:** nội dung kỹ thuật của report (chương 1 → 9, abstract, contract ở appendix) chỉ lấy từ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] (note walkthrough D01 → D18 và sổ PQ). Mỗi khối trong `.tex` có comment `% SRC:` trỏ về note nguồn; mỗi hình có mã `F-nn` trong sổ hình. Chương 10 (teamwork) là ngoại lệ, lấy từ board, biên bản, `communications-chanel/`.
2. **Upstream trước:** thiếu hoặc sai thì sửa walkthrough hoặc mở PQ trong PLAN-M1-02 trước, rồi mới sửa report. Không viết vào report điều walkthrough chưa có.
3. **Chỉ quyết định đã chốt** mới viết như quyết định; PQ mở viết là *proposed*; walkthrough chưa có thì giữ `\blocked{}`. Chỉ đồng bộ từ `main`.
4. **Hình** xuất từ file Excalidraw chính thức theo sổ hình, không vẽ lại cho report.
5. **Mốc đồng bộ:** viết xong chương thì ghi ngày + commit nguồn vào bảng chương; nguồn có commit mới hơn thì chương thành 🟠 và phải đồng bộ lại. Chỉ xuất PDF nộp khi không còn `\tofill`, `\blocked`, hình chờ, và mọi chương 🟢.
6. **Văn phong dễ hiểu, low level chỉ khi thật cần:** xuyên suốt report viết cho người đọc hiểu ngay (hệ thống làm gì, vì sao chọn vậy, đổi lại mất gì); giải thích thuật ngữ ở lần dùng đầu; không dùng mã nội bộ (PQ-NN, E11, V6...) trong câu văn. Chỉ đi vào chi tiết low level (field, topic, cấu hình, từng bước) khi nó là lý do của một quyết định, khi rubric/requirement bắt buộc thấy, hoặc khi giải thích edge case; ngoài ra để ở Appendix. Walkthrough là nguồn ý (mục 1), không phải mức độ chi tiết cần chép. Chi tiết: R13 và §3 của [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/02-source-sync-rules|Source Sync Rules]].
7. **Bỏ D11, dùng D20 (người dùng chốt 2026-12-03).** Report không lấy D11 (PMS Integration) làm nguồn, không nhúng hình C4 05, không có mục component diagram của PMS Integration Service. BE component diagram thứ hai của ARCH-D02 là D20 Catalogue Service (C4 10), theo quyết định 2026-12-02 (Forum D07, D10). Chỗ nào từng trích D11 thì thay bằng D20; nội dung tích hợp PMS lấy từ D06, D18. Chi tiết: R17.
8. **Pending questions đã clear (người dùng xác nhận 2026-12-03).** Mọi câu hỏi trong sổ PQ của PLAN-M1-02 coi là đã giải quyết khi viết report: viết như quyết định đã chốt, không ghi *proposed* hay `\blocked{}` chỉ vì PQ (thay phần PQ của mục 3). Không áp dụng cho PQ-201 → PQ-205 của PLAN-M1-04; số ước tính chưa đo vẫn ghi là ước tính. Chi tiết: R18.
9. **Report là tài liệu độc lập (người dùng chốt 2026-12-03).** Phần chữ người đọc thấy trong PDF không nhắc tới thư mục, file, đường dẫn hay tài liệu trên repo (không `assignment-requirements/...`, không "xem file X trong repository"), cũng không dẫn mã nguồn nội bộ như "Forum D06" trong câu văn. Mọi thứ người đọc cần phải nằm trong report hoặc Appendix; muốn dẫn chứng lời giảng viên thì dùng `\cite{forum}`. Tài liệu (biên bản họp...) và backlog task thì ghi vị trí là GitHub Project board (ví dụ cột Documentation của board), không ghi là nằm trong repository. Comment `% SRC:` trong `.tex` không bị ảnh hưởng vì không in ra PDF.

## 3h. Quy tắc bắt buộc: `meeting-minutes/` là nguồn gốc về task, board và contribution là bản nộp

**Strictly follow — không có ngoại lệ.** Người dùng quyết định ngày 2026-12-02.

1. **Nguồn nội bộ chuẩn:** task thực tế (ai làm gì, đã xong chưa, bị chặn gì) lấy từ biên bản trong [[meeting-minutes/00-index|Meeting Minutes]]. Khi cần biết trạng thái thật của một task, đọc biên bản trước.
2. **Bản nộp cho giảng viên:** GitHub Project Board và Contribution Declaration (`group-contract/pool/`, `TeamworkContribution.xlsx`) là bản trình bày để chấm điểm, **chép từ biên bản**, không phải nơi quyết định task.
3. **Không được lệch sự thật:** bản nộp chỉ được trình bày lại (đặt tên, gom nhóm, định dạng theo rubric), không thêm task, người làm, ngày xong hay đóng góp mà biên bản và GitHub không có bằng chứng (giữ §1, §3 Contribution Declaration). Board và biên bản khác nhau thì sửa board theo biên bản; biên bản thiếu thì hỏi người dùng, không tự suy.
4. Quy tắc này **không** bỏ yêu cầu Forum D02 (§3e.5): task vẫn phải giao qua GitHub Project, stand-up và retrospective vẫn đăng lên board.

## 3i. Quy tắc bắt buộc: `submissions/` chứa bản nộp cuối

**Strictly follow — không có ngoại lệ.** Người dùng tạo thư mục ngày 2026-12-02.

| Bản nộp M1 (Canvas) | Mẫu | Nguồn nội dung | File trong `submissions/milestone-1/` |
|---|---|---|---|
| Report PDF (M1-D01) | `templates/05-milestone-1-report-template/` | `documents/reports/m1-report/` (§3g) | PDF build từ `main`, đặt vào khi PLAN-M1-04 xong |
| Project Charter (M1-D02, TW-E04, P4) | `templates/03-team-charters/ProjectCharterTemplate.docx` | Nháp `group-contract/01-project-charter-milestone-1.md` | `ProjectCharter-Squad9-Team17.docx` |
| Contribution Declaration (TW-S09, TW-E01, P2) | `templates/04-milestone-1-contribution-forms/TeamworkContribution.xlsx` | Biên bản họp (§3h) + issue, PR GitHub | `TeamworkContribution-Squad9-Team17.xlsx` |

1. **Copy từ mẫu, không sửa mẫu.** Bản điền nằm ở `submissions/milestone-<n>/`; file trong `templates/` giữ nguyên.
2. **Một nguồn:** sửa nội dung ở nơi nguồn (nháp charter, report, biên bản) rồi xuất lại vào `submissions/`; không sửa tay bản nộp cho khác nguồn.
3. **Không bịa:** ô chưa có căn cứ ghi `[TO FILL: ...]`; chỉ nộp khi không còn ô này. Đóng góp chỉ ghi khi có biên bản và bằng chứng GitHub (§3h). Username GitHub không chứa họ tên nên luôn ghi họ tên đầy đủ kèm username (TW-E01): `lbibi1805-dot` = Luong Chi Bach, `Nekoishere` = Tran Nhat Minh, `hai0w0` (tên commit "Brian Tran") = Tran Dinh Hai.
4. Cập nhật `submissions/00-index.md` (trạng thái từng file) và dòng "Bản nộp M1" ở §1 cùng đợt với mỗi lần xuất lại. M2 nộp **hai** Contribution Declaration (mỗi team một bản).

## 3j. Quy tắc bắt buộc: breakdown sprint M2 (PLAN-M2-04) đi theo squad planning (PLAN-M2-03)

**Strictly follow — không có ngoại lệ.** Người dùng quyết định ngày 2026-12-09.

[[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/00-index|PLAN-M2-03 Squad Milestone Planning]] là **thượng nguồn** của lịch M2; [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/00-index|PLAN-M2-04 Sprint Task Breakdown]] chỉ chuyển lịch đó thành sprint, Epic/US theo sprint và task trên GitHub Project.

1. **PLAN-M2-03 đổi thì PLAN-M2-04 đổi cùng đợt.** Mọi thay đổi về tuần, ngày, cổng G1 → G5, phụ thuộc D-NN hay việc của Squad 9 trong một tuần phải được đồng bộ sang PLAN-M2-04 (bảng tuần → sprint, Sprint Allocation, backlog sprint đang chạy) **và** board (field Sprint, deadline, task) trong cùng đợt sửa. Chưa đồng bộ thì thay đổi ở PLAN-M2-03 chưa được coi là xong. Cách áp dụng từng loại thay đổi: [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/01-overview#3. Quy tắc đồng bộ với PLAN-M2-03|PLAN-M2-04 Overview §3]].
2. **Một chiều:** không đổi lịch ngay trong PLAN-M2-04 hay trên board; sửa PLAN-M2-03 trước rồi đồng bộ xuống.
3. Mỗi lần đồng bộ ghi một dòng vào nhật ký ở Overview §5 của PLAN-M2-04 và cập nhật dòng PLAN-M2-04 trong [[sandbox/status-tracking|Status Tracking]].
4. Task bỏ không xóa issue: đóng "not planned" kèm lý do. Việc mới không có US thì mở PQ trong PLAN-M2-04 (từ PQ-401), chỉ tạo US khi người dùng đồng ý.
5. Assignee và reviewer chỉ điền khi có biên bản (§3h); task tạo mới để trống.
6. PLAN-M2-02 (Epic, US) đổi phạm vi thì Sprint Allocation của PLAN-M2-04 cũng phải cập nhật cùng đợt.

## 3k. Quy tắc bắt buộc: PLAN-M1-02 là nguồn chuẩn về design và logic

**Strictly follow — không có ngoại lệ.** Người dùng quyết định ngày 2026-12-10.

[[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 System Design Walkthrough]] (walkthrough D01 → D20, sổ PQ, `terms/`) là **source of truth** về design và logic của hệ thống cho mọi việc: thiết kế, code, deploy, lập kế hoạch, report, review và trả lời câu hỏi về hệ thống.

1. **Tra trước khi làm:** trước khi làm bất kỳ việc gì đụng tới design/logic, đọc walkthrough D-NN liên quan trong PLAN-M1-02. Tài liệu khác (`technical-documents/`, `design-rationales/`, plan khác, code) khác PLAN-M1-02 thì theo PLAN-M1-02, rồi sửa tài liệu lệch hoặc báo người dùng. Thứ tự ưu tiên về requirement vẫn theo §3d, §3e (clarification, forum đứng trên design).
2. **Plan mới phải link về PLAN-M1-02:** mọi plan mới tạo (§3c) phải có trong `00-index.md` của plan đó một mục `## 🧭 Design Source` link tới [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] và tới walkthrough D-NN cụ thể mà plan dựa vào. Plan chỉ dẫn chiếu design, không chép lại hay định nghĩa design riêng.
3. **Đổi design thì sửa PLAN-M1-02, không mở plan mới:** mọi thay đổi về design/logic sửa thẳng vào walkthrough D-NN tương ứng (chưa có D-NN phù hợp thì thêm folder `dNN-<slug>/` mới **trong** PLAN-M1-02); câu hỏi hay quyết định chờ duyệt ghi vào `03-pending-questions/` (§3c.7). Không tạo plan mới chỉ để chứa thay đổi design.
4. **Đồng bộ xuôi cùng đợt:** sửa PLAN-M1-02 xong thì cập nhật cùng đợt các nơi dùng nó: sơ đồ và đặc tả trong `technical-documents/`, rationale, D-NN phụ thuộc theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix|Dependency Matrix]] (và §6.11 với D19), plan đang dẫn chiếu, report theo §3g.

## 3l. Quy tắc bắt buộc: việc có trang trí phải theo design guideline của branding

**Mọi việc cần đến trang trí (decorations) phải theo [[documents/system-branding/01-roomscanner-design-guideline|RoomScanner Design Guideline]], không có ngoại lệ.** Người dùng quyết định ngày 2026-12-12. Bộ file gốc là RoomScanner Brand v2 ở `documents/system-branding/media-assets/roomscanner-ui-v2/`.

1. **Phạm vi:** soạn tài liệu có trình bày (slide, report LaTeX, HTML, artifact, poster, `.docx`, `.pptx`), vẽ sơ đồ và chart (Excalidraw, Obsidian Charts), và code frontend (theme, CSS token, component). Việc không có phần trình bày (note Markdown thuần, biên bản họp) không bị ràng buộc.
2. **Đọc trước khi làm:** đọc guideline, và mở SVG gốc (`pp-0N-*` cho Provider Portal, `cp-0N-*` cho Customer Portal) khi cần chi tiết component. Note và SVG khác nhau thì theo SVG, rồi sửa note.
3. **Chỉ dùng token của guideline:** màu, font Inter, spacing 4pt, radius, elevation, icon. Không tự thêm màu ngoài bộ token; tương phản chữ/nền ≥ 4.5:1. Logo lấy từ `logo-assets/`, không vẽ lại, không đổi màu.
4. **Thứ tự ưu tiên:** ký hiệu C4 vẫn theo §3a và `c4-rules/`; quy chuẩn viết tài liệu vẫn theo §3 (`obsidian-skills/`, cấm em-dash). Về token hình ảnh (màu, font, logo), guideline đứng trên [[design-rationales/frontend-design-rationales/01-ui-styles-rationale|UI Styles Rationale]] và mọi bộ màu tự đặt trước đây.
5. **Code frontend:** khai báo token thành biến theme light và dark trong repo ứng dụng ở `codebase/`, không hard-code mã màu trong component.
6. **Chữ Thái:** Inter không có chữ Thái (D12, PQ-51, S1-25); font dự phòng là **Noto Sans Thai**, stack `"Inter", "Noto Sans Thai", system-ui, sans-serif` (chốt 2026-12-12, PQ-806). Chi tiết: [[documents/system-branding/01-roomscanner-design-guideline#4.1. Font chữ Thái (fallback)|Guideline §4.1]].

## 3m. Quy tắc bắt buộc: review PR và folder `pr-review`

**Strictly follow, không có ngoại lệ.** Người dùng quyết định ngày 2026-12-24. Áp dụng cho mọi đợt review PR về sau.

**Ai làm gì, ở đâu:**

| Nơi | Dùng để | Ai được viết |
|---|---|---|
| `NN-pr-review/` trong folder plan | Reviewer lên kế hoạch review và tự audit | **Chỉ reviewer** (và Claude khi reviewer yêu cầu) |
| PR trên GitHub | Comment chính thức gửi PIC, PIC trả lời, approve | Reviewer và PIC |
| `NN-pr-review-qna/` trong handoff cùng số với plan | Log hỏi đáp của reviewer khi review (với Claude hay với bất kỳ ai) | Chỉ reviewer (và Claude khi reviewer yêu cầu) |

1. **PIC (tác giả PR) không được viết vào `pr-review/`.** PIC chỉ sửa code trên branch của PR và trả lời comment ngay trên PR. Claude làm việc cho PIC cũng theo quy tắc này: không tạo, sửa hay xóa file trong folder đó.
2. **Luồng comment:** reviewer ghi nháp vào bảng trong `pr-review/` → duyệt lại → đưa lên PR → PIC sửa và trả lời trên PR → reviewer kiểm lại rồi cập nhật bảng. Claude chỉ đăng comment, approve hay request changes lên PR khi reviewer yêu cầu rõ.
3. **Comment trong `pr-review/` bắt buộc dạng bảng**, mỗi comment một dòng, không viết thành đoạn văn hay danh sách. Đủ các cột: Mã (`RC-NN`), File:dòng, Khía cạnh (K1 → K10), Mức (🔴 / 🟡 / ⚪), Vấn đề, Đề xuất sửa, Link PR, Trạng thái. Mỗi PR một note `NN-<repo>-pr-<số>.md`. Hỏi đáp không trộn vào bảng comment: mỗi câu hỏi hay chủ đề một file `qa-NN-<slug>.md` trong `NN-pr-review-qna/`, kèm một dòng trong bảng `01-qna-log`.
4. **Khía cạnh và mức** theo [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]. Còn 🔴 đang mở thì không approve.
5. **Trạng thái review** của từng PR chỉ ghi ở note `02-summary` của folder; thêm hay đóng comment thì cập nhật cùng đợt.

**Bắt đầu một đợt review mới** (mẫu: [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PLAN-M2-11 PR Review]]):

1. Tạo `NN-pr-review/` trong folder plan của domain, gồm `00-index.md`, `01-pr-list-and-merge-order.md` (PR, branch, commit, thứ tự merge, điều kiện trước khi merge) và `02-summary.md` (quy trình, bảng trạng thái, mẫu bảng comment).
2. Tạo `NN-pr-review-qna/` trong handoff cùng số với plan (chưa có handoff thì tạo theo §3c), link hai chiều với `02-summary`.
3. Checkout branch của từng PR trong `codebase/`, đối chiếu commit với head của PR trên GitHub.
4. Cập nhật index của plan, index handoff và `sandbox/status-tracking.md`, rồi review theo checklist K1 → K10.

## 3n. Quy tắc bắt buộc: mọi sơ đồ vẽ bằng Excalidraw, không dùng Mermaid

**Strictly follow, không có ngoại lệ (Luong Chi Bach chốt 2026-12-31).** Mọi sơ đồ mới trong dự án vẽ bằng Excalidraw: luồng, sequence, trạng thái, mindmap, cây quyết định, timeline. Áp dụng cho mọi note, gồm plan, handoff và QnA. Quy tắc này thắng các chỗ còn cho phép Mermaid trong `obsidian-skills/`. Sơ đồ C4 theo thêm §3a.

1. **Sơ đồ Mermaid cũ:** khi sửa một note còn Mermaid thì chuyển hết sơ đồ của note đó sang Excalidraw trong cùng đợt. Không cần mở lại các note không đụng tới.
2. **File:** `<tên-note>-<số>-<slug>.excalidraw.md` nằm cạnh note, kèm bản `.excalidraw.png` cùng tên, frontmatter có `excalidraw-autoexport: png`. Sơ đồ C4 giữ chỗ lưu và bản SVG theo §3a.
3. **Trong note:** nhúng bản PNG bằng đường dẫn đầy đủ, dưới hình có một dòng chú thích và link tới bản Excalidraw để sửa.
4. **Nội dung hình:** một hình trả lời một câu hỏi; chọn loại hình hợp với nội dung, không chỉ hộp và mũi tên; chữ tương phản với nền; không emoji hay icon; chữ và mũi tên không đè nhau.
5. **Kỹ thuật:** dữ liệu `json` thường, xuống dòng LF, id của text đúng 8 ký tự (§3a.6, §3a.7). Đang mở file trong Obsidian thì không ghi đè bằng script.
6. **Trước khi báo xong:** mở ảnh PNG ra xem, và kiểm id của text khớp giữa `## Text Elements` và JSON.
7. **Chart số liệu** (bar, line, radar, pie) vẫn dùng plugin `chart` hoặc `chartsview`, vì đó là biểu đồ số, không phải sơ đồ. Không dùng `pie` của Mermaid.

Mẫu: [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design|Design của PLAN-M2-48]].

## 4. Quy trình cập nhật và lưu vết

1. Với yêu cầu/ý định thay đổi kỹ thuật, tạo hoặc cập nhật rationale trong `design-rationales/`; ghi bối cảnh, quyết định/đề xuất, lựa chọn thay thế, trade-offs, tác động quality attributes và trạng thái phê duyệt.
2. Cập nhật các tài liệu liên quan trong `technical-documents/` cùng đợt với thay đổi code/thiết kế. Ghi rõ nguồn yêu cầu và liên kết rationale; không khẳng định điều chưa được xác minh.
3. Với planning hoặc giao việc, ghi kế hoạch trong `sandbox/planning/`; khi chuyển công việc/tạo rationale cần handoff trong `sandbox/handoffs/` với link tới tài liệu liên quan. Mọi plan/handoff phải có folder mang mã định danh và dòng tương ứng trong `sandbox/status-tracking.md` (§3c).
4. Trước khi deploy, cập nhật variable registry trong `technical-documents/devops/`; không đặt secret thật trong tài liệu, source code hoặc repository.
5. Đối chiếu mọi thiết kế/triển khai với yêu cầu chính thức và rubric; ưu tiên phương án có bằng chứng cho functional requirements, architecture requirements, trade-offs, teamwork và khả năng giải trình trong presentation.

## 5. Milestone Tracking

| Index | Status |
|---|---|
| Milestone-1 | Active |
| Milestone-2 | N/A |

## 6. Thứ tự làm việc tuyến tính

Mục tiêu: làm lần lượt theo phụ thuộc, không làm trùng, không ghi đè. Với S1-27 của Minh, dùng §6.6 để xác định bước đủ đầu vào tiếp theo. **Sổ PQ ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]]) là nguồn trạng thái duy nhất của câu hỏi**, [[sandbox/status-tracking|Status Tracking]] là nguồn trạng thái của plan / handoff; mục này chỉ ghi thứ tự.

### 6.0. Quy tắc giữ tuyến tính

1. **Cấp mã mới** (PQ, số rationale, số sơ đồ C4, HO, PLAN): fetch rồi kiểm **mọi nhánh trên `origin`**, không chỉ `main`. Đã trùng Rationale 09, PQ-63 và sơ đồ C4 08 vì chỉ nhìn một nhánh.
2. **Danh sách việc trong comment PR hay issue có thể đã cũ:** đối chiếu bản mới nhất của handoff trên đúng nhánh trước khi sửa.
3. **Nguồn chốt nằm ở nhánh chưa merge:** ghi tên design và PR (ví dụ "V6 của D15, PR #89"), ghi rõ chưa vào `main`; không dùng mã PQ đang trùng.
4. **Việc tiếp theo của từng người** ghi ở handoff hoặc issue; AGENTS chỉ giữ quy tắc chung và hàng đợi của cả team (§6.3).

Lệnh kiểm mã đã dùng (Git Bash). Số cao nhất có thể là "mã kế tiếp" ghi trong sổ, mở sổ để đối chiếu:

```bash
git fetch origin
refs=$(git for-each-ref --format="%(refname)" refs/remotes/origin)
codes=$(git grep -h -o -E "PQ-[0-9]+" $refs -- sandbox | sort -u -t- -k2 -n)
echo "$codes" | grep -E "^PQ-[0-9]{2}$" | tail -3   # PLAN-M1-02
echo "$codes" | tail -3                            # PLAN-M2-01 (từ PQ-101)
for b in $refs; do git ls-tree -r --name-only $b design-rationales sandbox/handoffs technical-documents/c4; done | sort -u
```

### 6.1. Quy trình một việc

| Bước | Làm gì | Xong khi |
|---|---|---|
| 1. Đồng bộ | Kiểm tra nhánh và `git status`, rồi `git fetch origin`. Nhánh mới tạo từ `origin/main`; nhánh design đang làm đồng bộ với nhánh từ xa tương ứng và merge `origin/main` khi cần lấy đầu vào mới | Nhánh đúng việc, đã biết các thay đổi đang có và commit đầu vào cần dùng |
| 2. Nhận việc | Chọn dòng trên cùng ở §6.3 thuộc người làm và đủ cột "Cần trước". Nếu thiếu đầu vào, giữ mã PQ hoặc deliverable đang chờ và chuyển sang dòng đủ đầu vào. Dùng bảng ngoại lệ bên dưới để biết phần nào có thể chuẩn bị với nhãn đề xuất | Mỗi người làm một việc tại một thời điểm. Issue đang làm ghi người phụ trách và trạng thái In Progress trên board |
| 3. Đọc đầu vào | AGENTS → sổ PQ → `clarifications/`, `forum-qna/` (§3d, §3e) → mục "📥 Đầu vào đã chốt" trong index của design → rationale liên quan | Biết phần nào đã chốt, phần nào mới là đề xuất |
| 4. Kiểm tra đã có chưa | Tra [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history\|Đã chốt]], contract, repo CP và PMS **sau khi fetch** | Không mở lại điều đã chốt, không hỏi trùng |
| 5. Làm | Nhánh `feature/<tên>/...` cho design; discussion, requirement và sổ PQ đi thẳng `main` (Stand-up 24/11) | Trace được tới ID requirement |
| 6. Ghi cùng đợt | Rationale → design index → state machine / field guide → sổ PQ (02, 03 → 04, dashboard) → dependency matrix → status-tracking (§3c.8, §4) | Không còn tài liệu nào nói trạng thái cũ |
| 7. Commit và push | Xem diff đã stage, chạy kiểm tra rồi commit. Fetch lại trước khi push. Nếu nhánh từ xa có commit mới, merge và kiểm tra lại. Khi có conflict, đối chiếu thay đổi hai phía rồi chạy lại kiểm tra | Nhánh làm việc trên remote chứa commit đã kiểm tra. Dùng push thường |
| 8. Bàn giao và chọn việc tiếp | Ghi đầu ra, phần chờ review và đầu vào cho việc sau vào handoff. Cập nhật issue và quay lại bước 2 | Có thể tiếp tục từ hàng đợi và handoff mà không cần suy lại trạng thái của việc trước |

**Cách ghi một quyết định:** tên lựa chọn, lý do, các lựa chọn đã loại và vì sao, ai chốt, ngày. Không ghi trống "phương án A/B". Việc giao cho người khác ghi **chờ xác nhận**; phần cần CP hoặc Squad 10 đồng ý ghi **PP đề xuất**.

### 6.2. Nguồn ngoài repo

| Nguồn | Quy tắc |
|---|---|
| Contract squad | Mọi thay đổi đi qua **PR #3** (đề nghị của CP 2026-11-24), không push thẳng `main` |
| Repo PMS | Chỉ ghi "Đã chốt" khi **mọi squad** xác nhận; trước đó ghi đề xuất và tên squad |
| Canvas | Câu hỏi mới ghi `forum-qna/discussion-NN/` trạng thái ⚪ → ⏳ → ✅; chỉ ✅ là requirement |

### 6.3. Hàng đợi tới hạn M1 (cập nhật 2026-11-28)

**Việc kế tiếp của từng người** không ghi ở đây (§6.0 quy tắc 4). Tran Nhat Minh: [[sandbox/handoffs/handoffs-milestone-1/ho-m1-13-d11-d14-follow-up/00-index|HO-M1-13]]. Tran Dinh Hai: [[sandbox/handoffs/handoffs-milestone-1/ho-m1-11-d15-deployment-view/01-d15-deployment-view-handoff#8. Việc kế tiếp của Tran Dinh Hai|HO-M1-11 §8]]. Người chưa có handoff chứa hàng đợi thì lọc cột "Ai" ở bảng dưới và xem issue trên board.

Hạn lấy từ [[meeting-minutes/sprint-1-22-11-2026/02-2026-11-24-daily-stand-up|Stand-up 24/11]] và PLAN-M1-01; phụ thuộc chi tiết ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix|Dependency Matrix]].

**Việc nối tiếp của S1-27** ghi ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-13-d11-d14-follow-up/00-index|HO-M1-13]]. Bảng dưới giữ toàn bộ việc tới hạn M1 và phụ thuộc của chúng. Dùng HO-M1-10 cho #11 (D18), #12 (D17) và #5f (S2-08) theo điều kiện từng dòng.

| # | Việc | Ai | Hạn | Cần trước | Trạng thái |
|---|---|---|---|---|---|
| 1 | Chốt sổ PQ của PP (S1-32) | Hải | 25/11 09:00 | - | ✅ Chốt 09:00; sau D05 (PQ-46 → PQ-51, PQ-51 đã đóng) xem sổ PQ để lấy số đếm hiện hành, gồm PQ-52–55 của D06 |
| 2 | Nhắc giảng viên về Forum D03, D04 (S1-32) | Hải | 25/11 09:00 | - | ⚪ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/02-outgoing-messages-2026-11-25\|Tin soạn sẵn §4]] |
| 3 | Xác nhận PQ-16, PQ-30, PQ-38 (phần kiểm mạng Máy 1 - Máy 2 hết cần từ PQ-44) | Bách, Minh | 25/11 | #1 | ✅ PQ-16, PQ-30 duyệt 2026-12-02 (người dùng); PQ-38 ✅ 2026-11-29 |
| 4 | D05 (S1-26) | Minh | 25/11 21:00 | D03, D04, PQ-22, 27, 43 | 🟡 Nội dung xong, ở `main` từ 2026-11-26; PQ-51 (tên chữ Thái) sửa thêm 25/11; CPU và ngưỡng ES → B1 thêm 26/11 (#4e); ✅ #4b, #4e xong 2026-11-30 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|Walkthrough]]) |
| 4b | Review PR gộp D05 và D06, duyệt giao thức G1 → G11 (PQ-48), báo Bách phạm vi vẽ thêm vào ERD (PQ-46) | Minh mở PR, Bách review, cả team duyệt | [CẦN ĐIỀN] | #4, #4c | ✅ [PR #84](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/84) vào `main` ngày 2026-11-26, kèm bảng "Thay đổi truy vết" của D05 §10. Team PP duyệt G1 → G11 ngày 2026-11-30, PQ-48 đóng; PQ-46 duyệt 2026-12-02, vẽ thêm vào ERD ở #13. Phần review D06 ở #4d |
| 4c | D06 (S1-26) | Minh | 25/11 21:00 | D03, #4 (D05 §6), PQ-32 | 🟡 Có nội dung [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|Walkthrough]], rationale 03 và catalog JSON; đã gộp với D05 trong [PR #84](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/84), xem #4d |
| 4d | Review D06: giao thức và recovery (PQ-52), chuyển ERD cho vòng review (PQ-54), thông tin partner theo #7c/PQ-55 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | #4c | 🟡 PQ-52 ✅ team PP duyệt 2026-11-30; còn vẽ ERD ở #13 (PQ-54 ✅ duyệt 2026-12-02); PQ-55 ✅ 2026-12-02. [[sandbox/handoffs/handoffs-milestone-1/ho-m1-05-d06-messaging-integration/00-index\|HO-M1-05]]; đầu vào có thể dùng kèm nhãn §6.5 |
| 4e | Review PR #85: duyệt ngân sách CPU Máy 6, ngưỡng ES → B1 (G12), ngưỡng vận hành (PQ-62); chốt số ngưỡng, người gỡ cờ `MANUAL`, bảng `search_engine_flag` (gộp PQ-46) | Minh mở PR; Bách review (chờ xác nhận); cả team duyệt | [CẦN ĐIỀN] | #4 | ✅ [PR #85](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/85) vào `main` ngày 2026-11-25. Team PP duyệt 2026-11-30 theo đúng D05 §3.2, §7.8, §9.5: người vận hành gỡ cờ `MANUAL`, bảng `search_engine_flag` chuyển sang PQ-46; PQ-62 đóng. Số đo ở GĐ2 |
| 4f | Rà D07 theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#3.2. CPU\|D05 §3.2]]: quota byte Kafka không chặn được 50 search/s, cần trần worker và bulkhead | Hải (chờ xác nhận) | [CẦN ĐIỀN] | #4e, #5b | ⚪ Mở từ 2026-11-30 (#4e xong) |
| 5 | D07, D09, D12, D13 (S1-29) | Hải | 25/11 21:00 | D03; D07 thêm #4 (D05 §8, §9) và #4c (D06 §8); D12 thêm #4 (D05 §7.1), xem bảng dưới | 🟡 D07 có nội dung ([[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/00-index\|HO-M1-06]]), team duyệt 2026-11-28 (PQ-61); D09 có nội dung và sơ đồ v1 ([[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/02-d09-frontend-container-handoff\|D09 Handoff]]), team duyệt 2026-11-28 (PQ-58); D12, D13 có nội dung ([[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/03-d12-d13-frontend-components-handoff\|D12, D13 Handoff]]), team duyệt 2026-11-28 (PQ-59) |
| 5b | Review D07: duyệt E3 → E10, E12, E13 (PQ-61); xác nhận prompt theo DoD #78 | Bách review; cả team duyệt | [CẦN ĐIỀN] | #5 (D07), #4b | 🟡 Bách review lần 1 (2026-11-25), đã sửa theo góp ý, nội dung vào `main` ngày 2026-11-26; đồng bộ D08 qua [PR #86](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/86) (vào `main` 2026-11-26); ✅ team duyệt 2026-11-28 (PQ-61 đóng; E4 giữ đề xuất). [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/00-index\|HO-M1-06]]; design sau dùng theo §6.7 |
| 5c | Review D09: duyệt F1 → F10 và frontend container v1 (PQ-58); dùng luôn cho S1-21 (#25, hạn 28/11) | Bách review; cả team duyệt | [CẦN ĐIỀN] | #5 (D09) | ✅ Team duyệt 2026-11-28 (PQ-58 đóng). [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/02-d09-frontend-container-handoff\|D09 Handoff]]; design sau dùng theo §6.8 |
| 5d | Review D12, D13: duyệt B1 → B7, H1 → H7 (PQ-59); sơ đồ D12 dùng cho S2-07 (#36) | Bách review #78; Minh review S2-07; cả team duyệt | [CẦN ĐIỀN] | #5 (D12, D13) | ✅ Team duyệt 2026-11-28 (PQ-59 đóng). [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/03-d12-d13-frontend-components-handoff\|D12, D13 Handoff]] |
| 5e | Xác nhận API REST cho PP FE khi làm D10 (PQ-60) | Minh | 26/11 22:00, cùng #9 | #5 (D12 §5) | ✅ Tran Nhat Minh chốt 2026-11-26 ở D10 ([[technical-documents/c4/04-component-booking-service#4. API REST cho frontend (PQ-60)\|C4 L3 §4]]) |
| 5f | S2-08 (#37): vẽ sơ đồ headless chính thức, số `07`, từ D13 §2 | Hải (2026-11-30) | 01/12 | #5 (D13), #5d | 🟡 Tran Dinh Hai vẽ [[technical-documents/c4/07-component-headless\|C4 07]] ngày 2026-11-30 từ D13 §2 → §6, chờ review |
| 6 | Gửi CP đề xuất PMS (PQ-42, PQ-41), kèm báo tên có thể là chữ Thái (PQ-51; phần thêm chờ Hải xác nhận) | Hải | 26/11, trước T64 | #1 | ⚪ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/02-outgoing-messages-2026-11-25\|Tin soạn sẵn §3]]. Trước khi gửi, bổ sung bốn điểm D11 cần ([[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/01-d11-pms-integration-handoff#2. Việc cần làm tiếp\|HO-M1-09 §2]]): thời gian chờ PM5, đối soát commit muộn (PQ-55), khóa rating snapshot (PQ-65, đã đóng theo D18-2), cách module Listing Publication của Squad 10 xác nhận publish |
| 7 | Review PR #3 contract (PQ-09, S1-15) | Hải | 26/11 22:00 | - | ⚪ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/02-outgoing-messages-2026-11-25\|Comment soạn sẵn §2]] |
| 7b | Gửi CP ba điểm của D05 qua PR #3 (PQ-47; điểm tên chữ Thái chỉ báo, không sửa schema) | [CẦN ĐIỀN] | 26/11, cùng #7 | #4 | ✅ Không cần gửi: người dùng chốt 2026-12-02, CP không phản đối là đủ (PQ-47 đóng) |
| 7c | Gửi CP hai điểm còn lại của PQ-53 (PP duyệt 2026-12-02; lookup booking theo `orderId`, deadline cho `rs.booking.*`) qua **PR mới** trên contract repo vì PR #3 đã merge; phần quota ✅ K75, phần PMS chuyển S1-16/PQ-55 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | #4c, #7 | 🟡 CP đồng ý chữ 2026-12-03 (người dùng xác nhận); chưa thấy commit sửa contract trên repo (`d290c63`), còn lại là ghi commit đó khi có. Bản nháp tại [[sandbox/handoffs/handoffs-milestone-1/ho-m1-05-d06-messaging-integration/00-index\|HO-M1-05]] |
| 7d | Gửi CP phần D07 qua PR #3: số chia quota (PQ-53), mã `503` cho PP-API-01 (PQ-57); gửi cùng lượt với #7c | [CẦN ĐIỀN] | [CẦN ĐIỀN] | #5 (D07), #7 | ✅ CP trả lời 2026-11-28 (K74, K75): PP-API-01 thêm `LOCATIONS_UNAVAILABLE`, quota là trần tổng; contract ở PR #3 (commit `bdbe8b7`, `c8db3a7`), PP review trước 01/12 |
| 8 | D15 (S1-30) | Hải | 26/11 21:00 | #4 (D05 §3, §7.8, §9.5, §12), #4c (D06 §5–6), #5 (D07 §4, §9, §12; D09 §11), #3; D08 và #4e xem bảng dưới; chốt PQ-50 (backup, biến devops, `lc_ctype`) | ✅ v1 vào `main` ngày 2026-11-28 qua [PR #89](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/89) (`ce2f323`) ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index\|D15 Index]]: walkthrough, 4 view; [[technical-documents/c4/08-deployment-provider-portal\|C4 Deployment]]; [[sandbox/handoffs/handoffs-milestone-1/ho-m1-11-d15-deployment-view/00-index\|HO-M1-11]]). PQ-50 đóng; V6 → V12 team duyệt 2026-11-28 (#8b) |
| 8b | Review D15: duyệt V6 → V12 (PQ-63); gửi CP Edge Proxy, CA cho Kafka `SASL_SSL` cùng PLAN-M2-01 PQ-110 | Bách, Minh trả lời; Tran Dinh Hai chốt các điểm được giao | 2026-11-28 | #8 | ✅ PQ-63 đóng 2026-11-28 (V6 thêm circuit breaker, V11 chỉ giữ backup ngoài GCP). CP trả lời phần Máy 4, 5 dùng chung 2026-11-28 (K76 → K80, [[sandbox/handoffs/handoffs-milestone-1/ho-m1-11-d15-deployment-view/00-index\|HO-M1-11 §4]]) |
| 9 | D08, D10, D11, D14 (S1-27) | Minh | 29/11 00:00 (gia hạn 28/11) | #4 (D14 thêm D05 §7.8), #4c, #5 (D07, §6.7; D12 §5 cho D10); D11 và #4e xem bảng dưới | 🟡 D08 v2 và D10 v1 vào `main` qua [PR #88](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/88) (2026-11-26), đề xuất D05, D06 còn chờ duyệt; nhãn D07 đã bỏ 2026-11-29. D11 v1 (2026-11-26) có sơ đồ, đặc tả, walkthrough, rationale 12, HO-M1-09 trên nhánh `feature/minh/d11-d14`, [PR #92](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/92) chờ review; mở PQ-64, PQ-65 (PQ-64 đóng theo D18-7, PQ-65 theo D18-2). D14 v1 (2026-11-27) có [[technical-documents/c4/09-sequence-feature-flows\|C4 Note 09]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough\|walkthrough D14]], [[design-rationales/architecture-design-rationales/10-feature-flow-traces-rationale\|rationale 10]], [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/00-index\|HO-M1-10]] trên cùng nhánh và PR. Chờ review (§6.6) |
| 10 | Review data model S1-17 → S1-19, gồm PQ-43 và phần D05 thêm (PQ-46) | Bách, Minh, Hải | 27/11 22:00 | D04, #4 | ⚪ |
| 11 | D18 (S1-31) | Hải | 27/11 21:00 | D04, #4 (D05 §12), #4c, #6 | ✅ Xong cho M1 2026-12-02: PMS contract phần 2, 3 merge trên `pms-master` (draft 0.1 Proposed), PQ-42, PQ-55 đóng. Bắt đầu 2026-11-28 trên nhánh `feature/hai/d18-S1-31` (tách từ `main` sau PR #89). Đầu vào: PMS plan 0.1 của CP (`pms-master` PR #3, CP đồng ý PM1 → PM13 kèm điều kiện), D11 (PR #92, vào `main` 2026-11-29). PQ-55 CP đồng ý 2026-11-28 (4 điều kiện của CP, Tran Dinh Hai chấp nhận). D18-1 → D18-4 Tran Dinh Hai chốt 2026-11-28. Bách review lần 1 ngày 2026-11-29 (PR #100), đã sửa; D18-5, D18-6 Tran Dinh Hai chốt cùng ngày. Sau merge, kiểm luồng với CP: D18-7 → D18-12 chốt 2026-11-29 (PQ-64 đóng), D18-13 (K88) chốt 2026-11-30, sửa contract, SM-08, SM-16, SM-17, ERD 05, 06 và ERD tổng; message nội bộ và phần chữ D03, D05, D06, D08, D11, D14 sửa 2026-11-30, chờ Minh review (HO-M1-12 §8); hình C4 05 (D11-10), D14 S6, D03 View 2 sửa 2026-11-30, chờ Minh review. Đã có [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/01-pms-shared-design-walkthrough\|walkthrough]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft\|bản nháp PMS contract]], [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale\|Rationale tích hợp 04]], [[sandbox/handoffs/handoffs-milestone-1/ho-m1-12-d18-pms-shared-design/00-index\|HO-M1-12]]. Squad 10 chưa xác nhận. 2026-11-30, trong PR #116 (chờ Luong Chi Bach, Minh review): D18-14 (lưu lời từ chối trước khi trả lời create quá hạn), D18-15 (giữ `pms.booking.outcome` ít nhất 7 ngày và gửi lại được), D18-16 (mỗi provider chỉ một đơn mua gói chờ trả tiền) và R16 (mỗi phòng khách nhìn thấy có 1 đến 10 ảnh); sửa thêm các bước hủy của SM-08, SM-17 và D10 §5. Team 18 và Squad 10 chưa đồng ý D18-14, D18-15. 2026-11-30, trong PR #121 (chờ review), trả lời Team 18 ở `pms-master` PR #6: D18-17 (`deadlineAt` gửi chủ phòng là `sentAt` + 30 s, dung sai 5 s; PMS vẫn chỉ chuyển tiếp trong 10 s), D18-18 (`BOOKING_NOT_FOUND` chỉ là kết quả cuối khi chủ phòng bảo đảm), D18-19 (gửi lại outcome theo `squadCode`, `orderId`, ba câu trả lời khi không thấy; 2026-12-01 bổ sung kiểm người nhờ bằng danh sách GitHub và Teams, chi tiết đơn qua chat riêng Teams); Luong Chi Bach giao toàn quyền phần PMS cho Tran Dinh Hai nên SM-17 T1 và D11 §4 sửa cùng PR, chờ Bách, Minh review. Squad 10 chưa trả lời. 2026-12-01: Tran Dinh Hai mở `pms-master` PR #11 (phần 3 của PMS contract, phần Provider Portals của Team 17) và chốt D18-20 (`BOOKING_NOT_FOUND` có `keyClosed` là kết quả cuối); Team 20 đã xác nhận 30 s + 5 s ở `pms-master` PR #6 |
| 12 | D17 (S1-28) | Minh | 29/11 00:00 (gia hạn 28/11) | D05 §3.2, §7, §9, §11; D06 rationale §3; D07 §9, §13 và rationale 07 §4, §5; D09 §12 và rationale FE 02 §4, §5; D12 §10, D13 §5, §10 và rationale FE 03 §4, §5; D14, D15; D16 bổ sung sau | 🟡 v1 xong 2026-11-29 (thêm ví dụ D16 từ bản đang gộp) trên nhánh `feature/minh/d17`, [PR #101](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/101) ([[sandbox/handoffs/handoffs-milestone-1/ho-m1-14-d17-quality-attributes/00-index\|HO-M1-14]]), chờ review. Trích [[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts\|CL-02]] trong report. Chuẩn bị giải thích vai trò của chỉ mục Elasticsearch, PostgreSQL và B1 theo D05 §9.4 |
| 13 | ERD (PQ-38, gồm PQ-46). Phần đã chốt (CP P1, PQ-43, D18-2) đã vẽ ở hình ERD v0.2.1 (Tran Dinh Hai vẽ 2026-11-29, Bách approve, merge ở PR #102 ngày 2026-11-29); không làm bản v03 riêng; đề xuất PQ-46, PQ-54, PQ-62 đã duyệt (PQ-46, PQ-54 ngày 2026-12-02), việc vẽ thêm vào cùng bộ hình còn lại | Bách | Ngay sau #10 | #3, #4b, #4e (`search_engine_flag`), #10; rà PQ-54 (gồm index `refresh_token (revoked_at)` của D07) với PQ-38/46 | ✅ PR #102 merge 2026-11-29 (Bách approve), PQ-38 đóng |
| 13b | SDD phần lưu trữ D05 (PQ-49) | Bách (người dùng chốt 2026-12-02) | Trước 01/12 | #4b | ✅ [[technical-documents/sdd/02-data-storage\|SDD Data Storage]] viết và người dùng duyệt 2026-12-02 |
| 14 | S1-22 traceability | Minh | 28/11 | Ma trận D01 được cập nhật theo PR (PQ-30) | ⚪ |
| 15 | D16 / S2-04 squad data model, đổi tên stub (PQ-40) | Bách + CP | 01/12 | #13, CP gửi tên bảng (28/11) | 🟡 2026-11-29: phần PP gửi CP đã sửa (PQ-40 ✅, ERD v0.2.1 bản tổng `json`); chờ CP ghép ở `cps-customer-portal-master` PR #126. 2026-11-30: CP đã ghép xong; Tran Nhat Minh review phần của mình trên PR #126 ([comment](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/pull/126#issuecomment-7268106617)); còn chờ Bách review và CP gỡ conflict; E6 đã chốt ở PP: xóa dòng (PQ-66), chưa trả lời trên PR #126 |
| 16 | Freeze sơ đồ · S2-14 kiểm traceability cuối | Cả team · Minh | 01/12 · 02/12 | #4b, #4e, #9, #11, #13b, #15 | ⚪ |
| 17 | Nộp M1 | Cả team | 04/12 18:00 | #16 | ⚪ |

**Hạn lệch phụ thuộc, xử lý như sau:**

| Design | Cần | Nhưng | Cách làm |
|---|---|---|---|
| ~~D12 (25/11)~~ | D10 | Đã xử lý 2026-11-26 | D10 xác nhận D12 §5 (PQ-60 ✅); không còn lệch |
| ~~D15 (26/11 21:00)~~ | D08 | Đã xử lý 2026-11-26 | D08 v2 vào `main` (PR #88) trước khi tách nhánh D15; D15 dùng id của D08 |
| D11, D14 (26/11) | D18 | D18 hạn 27/11 | Dùng [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|PMS Shared Design Rationale]] và D11 đặc tả §4 (PP đề xuất, PQ-42), rà lại sau D18 |
| D17 (27/11) | D16 | D16 hạn 01/12 | Viết theo D14, D15 trước, bổ sung ví dụ từ D16 sau |
| ~~D07, D12 (25/11), D08, D10, D11, D14, D15 (26/11), D18 (27/11)~~ | D05 được duyệt (#4b) | Đã xử lý 2026-11-30 | PQ-48 đã duyệt; nhãn đề xuất D05 (PQ-48) đổi thành ✅ |
| ~~D14, D15 (26/11), D17 (27/11)~~ | CPU và ngưỡng của D05 được duyệt (#4e) | Đã xử lý 2026-11-30 | PQ-62 đã duyệt; số vẫn là ước tính, không ghi thành số đo chính thức trước GĐ2 |
| ~~D09, D12, D13 (25/11), D08, D10, D11, D14, D15 (26/11), D17 (27/11)~~ | D07 | Đã xử lý 2026-11-28 | PQ-61 đã duyệt; design của Minh đã bỏ nhãn đề xuất D07 ngày 2026-11-29 |
| ~~D12, D13 (25/11), D14, D15 (26/11), D17 (27/11)~~ | D09 | Đã xử lý 2026-11-28 | PQ-58 đã duyệt; dùng tên container của D09 như đã chốt |
| ~~D10, D14 (26/11), D17 (27/11), S2-08 (01/12)~~ | D12, D13 | Đã xử lý 2026-11-28 | PQ-59 đã duyệt (#5e đã xong) |

### 6.4. Dùng D05 cho các việc sau

**D05 là nguồn chuẩn về lưu trữ dữ liệu.** Chỗ nào D03, D04, ERD v0.2 hay hình Excalidraw cũ khác D05 thì theo D05. Đổi nội dung D05 thì sửa [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|walkthrough]], [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|rationale 06]] và sổ PQ cùng đợt, không sửa rải rác ở design sau.

| Phần | Trạng thái | Được làm gì |
|---|---|---|
| 15 PostgreSQL (`vn`, `th`, `global` riêng), 4 Redis, 1 Elasticsearch, ở Máy 6, không standby | ✅ Chốt (PQ-22, PQ-44, PQ-119) | Dùng thẳng; không mở lại, không đổi số instance |
| Elasticsearch cho `ANY` 🎁, lùi FTS PostgreSQL. `ALL` bằng `pg_trgm`. Cache theo phiên bản city | ✅ Chọn (Q5, Q7). Giảng viên xác nhận công nghệ FTS ([[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts\|CL-02]], PQ-56) | Dùng Elasticsearch làm chỉ mục dẫn xuất. PostgreSQL giữ dữ liệu gốc. D17 giải thích lựa chọn và đường lùi |
| Tên provider, branch, phòng bằng **chữ Latin hoặc chữ Thái**; `q` tiếng Thái tách từ bằng ICU4J trong Search Service | ✅ Chốt (Q3, PQ-51) | Dùng thẳng; bản "chỉ chữ Latin" hết hiệu lực. PQ-47 đóng 2026-12-02 (CP không phản đối). Luật ký tự chi tiết là G11 (✅ PQ-48) |
| Giao thức ghi nhiều instance, outbox / inbox, SM-04, reconciler, cột và bảng mới, cách khớp tiếng Thái (G1 → G11) | ✅ Team PP duyệt 2026-11-30 (PQ-48) | Dùng thẳng; cột và bảng mới vẽ vào ERD ở #13 (PQ-46) |
| Port, pool, timeout, RAM, chu kỳ backup | 📝 Ước tính (PQ-50) | Không ghi thành số chính thức; đo ở GĐ2 |
| Ngân sách CPU Máy 6 (D05 §3.2), ngưỡng ES → B1 (G12, §7.8), ngưỡng vận hành (§9.5) | ✅ Team PP duyệt 2026-11-30 (PQ-62, PR #85) · 📝 số ước tính | Dùng cách tính và ngưỡng như đã chốt; ghi số là ước tính, đo và hiệu chỉnh ở GĐ2. `search_engine_flag` vẽ vào ERD ở #13 (PQ-46) |

| Design | Đọc ở D05 | Phải làm |
|---|---|---|
| D06 | §6 | Consumer group theo shard, `parked_event`, DLT, event mang `country_code`, `source_version` |
| D07 | §3.2, §8, §9 | ACL Redis, Token Revocation Store lỗi, TLS Elasticsearch, `503` khi `account_global` chết, token mang `providerId` |
| D08 | §2, §12 | **Vẽ chính thức** 15 PostgreSQL, 4 Redis, Elasticsearch bằng Excalidraw (D05 cố ý không vẽ); relay, indexer, applier, `SearchTermParser` (ICU4J) là component |
| D10, D11 | §5.3, §5.4 | Repository theo shard, ghi directory trước, `request_response` |
| D12 | §7.1 | Form tên kiểm bộ chữ Latin / Thái, gợi ý ghi cả tên Latin; S1-25 (branding) chọn font có chữ Thái |
| D14 | §5, §7, §9 | ✅ Đã truy qua [[technical-documents/c4/09-4-sequence-search-es-fallback.excalidraw\|S4]] (ES chậm → B1 tạm → B1 hẳn → quay lại) và [[technical-documents/c4/09-3-sequence-booking-failover.excalidraw\|S3]] (CP gửi lại). [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|Walkthrough §7]] ghi login cache miss, SM-04, mất Máy 6 và chi tiết booking gửi lại. Ngưỡng ✅ PQ-62 (số đo ở GĐ2) |
| D15 | §3, §7.2, §7.8, §9, §12 | Máy 6, giới hạn RAM / CPU (`cpus`, `cpu_shares`), ngưỡng cảnh báo, nơi đặt công cụ đo, thứ tự khởi động, encoding `UTF8` và `lc_ctype`, backup (PQ-50). ✅ Đã đưa vào D15 v1 (walkthrough §3, §5, §6) |
| D17 | §3.2, §7.8, §9.3, §9.4, §11 | Trade-off và câu vấn đáp |
| D18 | §12 | Tên phòng publish lên PMS có thể là chữ Thái (UTF-8) |
| ERD (vẽ thêm khi duyệt) | §12 | Cột và bảng mới (PQ-46), gồm `search_engine_flag` (PQ-62 đã duyệt) |

#### CPU Máy 6 và ngưỡng ES → B1 (✅ PQ-62, số ước tính)

Tóm tắt để tra nhanh. **Số gốc ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#3.2. CPU|D05 §3.2]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.8. Ngưỡng chuyển ES → B1|§7.8]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#9.5. Ngưỡng vận hành Máy 6|§9.5]]**; đổi số thì sửa D05 trước rồi mới sửa ở đây.

> CPU Máy 6 (vCPU) = phần nền + Σ (số thao tác mỗi giây x ms CPU mỗi thao tác) / 1000

| Hạng mục | Giá trị mức cơ sở (ước tính, chưa đo) |
|---|---|
| Phần nền | 0.30 vCPU |
| ms CPU mỗi thao tác | Search `ALL` 6 · `ANY` qua ES 13 · `ANY` qua B1 14 · tạo booking 12 · đổi phòng 12 · event 9 · login 2.5 · request FE 2 |
| Demo (5 search/s) | 0.35 / 2 vCPU (18%); mức cao 31% |
| Trần contract (search 50, booking 10, event 5 mỗi giây; cache hit 0%) | 1.00 / 2 vCPU (50%); mức cao **111%** |
| Trần contract, mọi `ANY` qua B1 | 1.03 / 2 vCPU (51%); mức cao 121% |
| Search tối đa khi giữ CPU ≤ 70% | Khoảng 91/s (mức cao: 16/s) |
| Ngưỡng CPU | Vàng 70%, đỏ 85%, mỗi mức trong 5 phút |
| `cpu_shares` | Booking, Account, Redis 1024 · Search và DB còn lại 512 · Elasticsearch 256 |
| ES → B1 tạm | ≥ 50% lỗi hoặc ≥ 50% chậm hơn 200 ms trong 20 lần gọi: 30 s |
| ES → B1 hẳn | Breaker mở 3 lần trong 10 phút, hoặc ≥ 20% chậm suốt 5 phút, hoặc index trễ > 45 s |
| Quay lại ES | ≥ 15 phút và 20 lần thử đạt; `SLOW` lần hai trong 60 phút thì người vận hành gỡ. Index trễ thì tự gỡ khi bắt kịp |

1. **Không ghi 50 search/s là cam kết** trước khi đo ở GĐ2; report và D17 phải nêu cả mức cao.
2. **Design nào thêm tải lên Máy 6** (container, job nền, chu kỳ quét, truy vấn hoặc consumer mới) thì tính phần thêm bằng công thức trên, ghi vào D05 §3.2 cùng đợt. Vượt 70% ở demo hoặc 85% ở trần contract thì báo người dùng, không tự bỏ bớt thành phần.
3. **Không tăng pool để chữa chậm**: pool hiện cho tối đa khoảng 106 kết nối trên 2 vCPU. Giới hạn bằng bulkhead Search (3 mỗi shard mỗi instance, B1 ít hơn một chỗ).
4. **Không nói ES giảm tải cho Máy 6**: ES cùng máy nên tổng CPU gần như không đổi.
5. Thứ tự làm: #4e duyệt số và ngưỡng (✅ 2026-11-30) → #4f rà D07 → #8 D15 đưa vào deploy → #12 D17 → GĐ2 đo, thay số trong D05 §3.2 và hiệu chỉnh ngưỡng §7.8 ([[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|Roadmap GĐ2]]). CPU các máy khác chưa tính.

**D05, D06 đã ở `main` từ 2026-11-26:** nhánh design mới tách từ `main`; nhánh đang mở thì lấy `main` mới về (nhánh đã push thì merge, không rebase, vì rebase phải `push --force`). Mục "📥 Đầu vào đã chốt" của index D06 → D08, D10 → D12, D14, D15, D17, D18 trỏ tới đúng phần cần đọc.

**#4b xong 2026-11-30** (đã làm các bước dưới). **Khi #4b xong:** chuyển PQ-48 sang Đã chốt, đổi rationale 06 `proposed` → `approved`, bỏ nhãn đề xuất ở các design đã dùng, cập nhật §1, dòng #4, #4b và status-tracking.

**#4e xong 2026-11-30** (đã làm các bước dưới). **Khi #4e xong:** chuyển PQ-62 (phần được duyệt) sang Đã chốt, ghi G12 đã duyệt ở rationale 06 §7, báo Bách thêm `search_engine_flag` vào PQ-46, bỏ nhãn đề xuất ở D14, D15, D17, cập nhật §1, dòng #4, #4e, mở #4f và status-tracking. Số đo GĐ2 theo PLAN-M2-01 Roadmap.

### 6.5. Dùng D06 cho các việc sau

**Nguồn giao thức Kafka:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Walkthrough]] và [[technical-documents/external-systems/01-pp-kafka-message-catalog|catalog JSON]]. D05 vẫn là nguồn chuẩn lưu trữ (§6.4). Khi sửa giao thức ảnh hưởng D05, đồng bộ hai walkthrough, hai rationale, state machine và sổ PQ cùng đợt. Contract CP/PMS đã ký hoặc được các bên xác nhận ưu tiên hơn mọi đề xuất nội bộ.

| Phần | Trạng thái | Cách dùng |
|---|---|---|
| Bảy service, Kafka một broker chung CP, đường biên PMS Integration | ✅ D03; D05 `df89cdd` đã tích hợp vào D06 | Dùng làm topology. Booking failover cấp instance, broker RF1 |
| `rs.*` | 📌 Bản contract PR #3 ở `5e71144`, gồm một DLT do PP đề xuất | Đối chiếu lại PR trước khi chốt hoặc gửi thay đổi |
| `pp.*`, projection/offset, retry/DLT, schema và recovery | ✅ PQ-52 (2026-11-30), PQ-54 (2026-12-02) | Dùng thẳng; trường mới vẽ vào ERD theo #13 |
| Quota/ACL và order CP bất định | ✅ PQ-53 (PP duyệt 2026-12-02, CP đồng ý 2026-12-03) | D07 làm định lượng, D10/D14 giữ nhánh đối soát; gửi qua PR mới ở #7c |
| `pms.*` và late commit | ⏳ PQ-32/33/41/42/55 | D11/D14 theo đề xuất; D18/S1-16 chốt ngoài squad, dùng mock nếu partner trễ |

| Design | Đọc | Việc nối tiếp |
|---|---|---|
| D07 → D08 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#8. ACL và phân vùng tin cậy\|D06 §8]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#3. Topic và group PP\|§3]] | D08 đã vẽ topology từ D03/D05/D06. Khi có quyết định D07, cập nhật D08 theo §6.6. |
| D10/D11 → D14 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4. Request/response, thời gian và idempotency\|D06 §4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#7. PMS — giao thức phía PP đề xuất\|§7]] | Booking idempotency/failover, PMS quote/create/cancel, sequence ack/offset và late commit |
| D15 → D17 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#5. Consumer, lỗi, DLT và broker outage\|D06 §5]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#6. Phục hồi bản sao và thứ tự publish\|§6]] | D15 chuyển thành runbook và đo GĐ2; D17 dùng bằng chứng và trade-off |
| D18/S1-16 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#7. PMS — giao thức phía PP đề xuất\|D06 §7]] | Chốt schemas bên ngoài, ngân sách deadline, đối soát và mock với các bên |
| ERD (vẽ thêm khi duyệt) | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index\|PQ-54]] | Gộp review với PQ-38/PQ-46 |

**Khi #4d và #7c có kết quả:** ghi nguồn chốt vào sổ PQ, cập nhật rationale/catalog và các design đã dùng rồi đổi trạng thái ở §1, §6.3 và status-tracking. Handoff [[sandbox/handoffs/handoffs-milestone-1/ho-m1-05-d06-messaging-integration/00-index\|HO-M1-05]] giữ bản nháp câu hỏi cho CP và thứ tự downstream.

### 6.6. Thứ tự thực hiện S1-27

D08 và D10 đã vào `main` ngày 2026-11-26 qua [PR #88](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/88) (`0c9e8df`) từ nhánh `feature/minh/d08-d10-d11-d14` (trước tên `feature/minh/d08-d10`); nhánh đó không nhận thêm commit. D11 và D14 làm trên nhánh `feature/minh/d11-d14`, tách từ `main` ở `0c9e8df`. Nhánh đã push thì lấy `main` mới bằng merge, không rebase (giống §6.4). Dùng [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/01-backend-container-walkthrough|D08 Walkthrough]] để tra ranh giới container. Đối chiếu §6.4, §6.5 và §6.7 để giữ đúng trạng thái của các đề xuất D05, D06 và D07.

D08 v2 và D10 v1 đã qua rà soát cấu trúc note, mục lục, wikilink và tệp Excalidraw/SVG. D11 v1 dùng D10 v1 trong thời gian team review. Khi review thay đổi điểm giao Booking (D10 §5) hoặc tên component của D11, cập nhật D11 và đầu vào D14 cùng đợt. D14 lấy lifeline theo đúng tên component ở HO-M1-07 §1 và HO-M1-09 §1.

| Bước | Trạng thái | Đầu vào và việc cần làm |
|---|---|---|
| D08 từ D03/D05/D06/D07 | 🟡 v2 xong 2026-11-26, chờ review (D07 đã duyệt, PQ-61) | Sơ đồ thể hiện 7 service nghiệp vụ, 15 PostgreSQL theo chủ sở hữu, 4 Redis, Elasticsearch, Gateway, Discovery và các luồng REST/Kafka. D07 nằm ở mô tả box và nhãn: Gateway rate limit, kiểm JWE và partner key, breaker theo instance; Discovery credential theo service; Gateway chỉ đọc `revoked:*`. Bảng đổi nhãn ở đặc tả §2. D10 và D11 dùng các ranh giới này. |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/00-index\|D10 — Reservation & Payment]] | 🟡 v1 xong 2026-11-26, chờ review | [[technical-documents/c4/04-component-booking-service\|C4 L3 Booking Service]] (18 component theo L1, 9 element ngoài ranh giới), [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|walkthrough]] tám mục, [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale\|rationale 08]] và [[sandbox/handoffs/handoffs-milestone-1/ho-m1-07-d10-booking-component/00-index\|HO-M1-07]]. Sơ đồ sinh bằng script từ spec JSON ở note đặc tả §5; đổi component thì sửa spec rồi sinh lại. PQ-60 đã chốt. Phần D05/D06 giữ nhãn đề xuất; D07 đã duyệt (PQ-61). PQ-53 (PP duyệt 2026-12-02, CP đồng ý 2026-12-03) và PQ-55 đã đóng. |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index\|D11 — PMS Integration]] | 🟡 v1 xong 2026-11-26, chờ review | [[technical-documents/c4/05-component-pms-integration-service\|C4 L3 PMS Integration Service]] (18 component theo L1 từ D11-10, 6 element ngoài ranh giới, bảng chuyển trạng thái SM-14 → SM-17 ở đặc tả §3), [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|walkthrough]] chín mục, [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale\|rationale 12]] và [[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/00-index\|HO-M1-09]]. Q1 → Q4 do Tran Nhat Minh chốt. Sơ đồ sinh bằng script từ spec JSON ở đặc tả §5, dữ liệu vẽ `json` thường. Bản vẽ dùng mũi tên nét liền và nhãn động từ ngắn. Họ topic và tên đầy đủ ở đặc tả §4, kênh ở §3 và §5. Giao thức với Shared PMS là **PP đề xuất** (PQ-42); kết quả chưa biết PQ-55 (CP đồng ý, chờ Squad 10); PQ-64 (nguồn dữ liệu phòng khi gói kích hoạt) đóng theo D18-7; PQ-65 đóng theo D18-2. |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/00-index\|D14 — Feature Flow Traces]] | 🟡 v1 (2026-11-27), chờ review | [[technical-documents/c4/09-sequence-feature-flows\|C4 Note 09]] dùng lifeline container của D08/D09 và tên component trong HO-M1-07/08. S1 dùng D10 §1, §3 và D12 §6. S2, S3 dùng D07 §6 → §8. S4 dùng D05 §7.8. S5, S6 dùng D11 §2 → §4, gắn nhãn phần chờ PQ-42/55/64/65 và rà sau D18/S1-16. [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/00-index\|HO-M1-10]] dẫn tiếp D15, D17, D18, S2-08 |

**Lượt tiếp theo của S1-27.** Rà D11 trước vì D14 S5/S6 lấy tên component, topic và trạng thái từ D11. Sau đó rà D14 từ đặc tả đến sơ đồ và ma trận D01. Nếu review đổi đầu vào, sửa tài liệu nguồn rồi cập nhật các bước D14 bị ảnh hưởng trong cùng đợt. Ghi kết quả review khi có bằng chứng. Giữ nhãn đề xuất ở từng bước cho tới khi PQ tương ứng được chốt trong sổ PQ.

| Việc nhận đầu ra | Bắt đầu từ | Khi nào cập nhật lại |
|---|---|---|
| #8 · D15 | D08 v2 để map container. D14 S3/S4 và [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/01-feature-flow-traces-handoff#2. D15 chuẩn bị số đo và phục hồi\|HO-M1-10 §2]] để lập cách đo và phục hồi | Backup đã chốt ở D15 V1 (PQ-50 đóng); rà PQ-62 cho ngưỡng. Số đo xác nhận ở GĐ2 |
| #11 · D18 | D04, D06 và [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/01-feature-flow-traces-handoff#3. D18 rà lại S5 và S6\|HO-M1-10 §3]] để đối chiếu S5/S6 với bản nháp PMS | Sau khi S1-16 chốt với partner, áp dụng quyết định có ảnh hưởng vào D11, D14 và sổ PQ |
| #12 · D17 | D14 S1 và [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/01-feature-flow-traces-handoff#1. D17 lấy bằng chứng theo luồng\|HO-M1-10 §1]] để gom ví dụ cho report và vấn đáp | Bổ sung phần deploy từ D15 và ví dụ squad data model khi D16 có đầu ra |
| #5f · S2-08 | D13 §2 → §6 để vẽ sơ đồ số `07`. D14 S1/S2 dùng để đối chiếu điểm vào Page theo [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/01-feature-flow-traces-handoff#4. S2-08 và các quyết định còn chờ\|HO-M1-10 §4]] | PQ-59 đã duyệt 2026-11-28; vẽ theo H1 → H7 đã chốt |

**D07 đã vào D08 (v2, 2026-11-26).** Không đổi topology vì v1 đã khớp D07 §12. Mô tả box, nhãn và bảng đổi nhãn ở [[technical-documents/c4/02-container-provider-portal#2. Truy vết qua các container|đặc tả §2]]; breaker, rate limit, readiness, bảo mật ở đặc tả §4 mục 3, 6.

**#5b đã xong (2026-11-28, PQ-61):** nhãn đề xuất D07 ở D08, D10, D11, D14 đã bỏ ngày 2026-11-29, E11 theo K75; nhãn kênh đổi theo D15 V5. Đổi một quyết định D07 thì sửa mô tả box và nhãn trong Excalidraw, SVG (nhãn có nền trắng giữ độ dài không vượt nhãn cũ, hoặc nới nền trắng cùng lúc), đặc tả và walkthrough cùng đợt, rồi rà D10/D11/D14 đã dùng. Cách chia quota (PQ-53) đổi thì cập nhật mô tả Kafka.

### 6.7. Dùng D07 cho các việc sau

**D07 là nguồn chuẩn về Gateway, Discovery, rate limit, token, circuit breaker và failover cấp service.** Con số, mã lỗi, ACL chỉ sửa ở [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]]; lý do ở [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Rationale 07]]; hành vi khi hỏng ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|Walkthrough]]. Đổi một điểm thì sửa cả ba cùng sổ PQ. Lưu trữ theo D05 (§6.4), giao thức Kafka theo D06 (§6.5); contract đã xác nhận thắng mọi đề xuất.

| Phần | Trạng thái | Cách dùng |
|---|---|---|
| E1: Token Revocation Store lỗi thì từ chối, trả `503` | ✅ Tran Dinh Hai 2026-11-25 | Dùng thẳng, không mở lại |
| E2: access JWE 15 phút trong bộ nhớ, refresh 7 ngày ở cookie HttpOnly; cùng domain gốc, có CORS | ✅ Tran Dinh Hai 2026-11-25 | Dùng thẳng, không mở lại |
| E3 → E10, E12, E13 | ✅ Team PP 2026-11-28 (PQ-61); E4 giữ đề xuất (PP-LOGIN-M03, M04) | Dùng thẳng; con số là mặc định, đo ở GĐ2 |
| E11: chia quota Kafka; mã `503` của PP-API-01 | ✅ CP đồng ý 2026-11-28 (K74, K75) | Dùng thẳng; contract sửa ở PR #3, chờ merge |
| Ngưỡng, timeout, quota (trừ 15 phút, 7 ngày và ngưỡng có trong contract) | 📝 Ước tính chưa đo | Làm mặc định, đo ở GĐ2 |
| Số instance, số Redis, số PostgreSQL | Không đổi so với D03, D05 | Không thêm Redis cho rate limit |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/02-edge-security-view.excalidraw\|Edge Security View]] | Bản làm việc | Đầu vào của D08; **không nộp** thành container diagram thứ hai (ARCH-D01) |

| Design | Đọc | Phải làm |
|---|---|---|
| D08 | D07 §2, §12 và Edge Security View | Gateway x 1, `Discovery Service` x 2, mũi tên Gateway → Token Revocation Store **chỉ đọc**; Event không có route REST; Search có `/search/**` cho provider từ 2026-12-01 (CL-04). ✅ Đã làm ở D08 v2 (2026-11-26) |
| D09 | D07 §6, SDD §6, §9 | Nơi giữ token, refresh một tab, xử lý từng mã lỗi, CORS |
| D10, D11 | D07 §4.3, §7.2, §8 | Readiness không gồm DB, timeout SQL 1 s, thao tác ghi lặp lại an toàn |
| D12, D13 | D07 §8, SDD §9 | `504 OUTCOME_UNKNOWN` thì đọc lại trạng thái, không tự gửi lại |
| D14 | D07 §6 → §8 | ✅ Đã vẽ [[technical-documents/c4/09-2-sequence-login-refresh-logout.excalidraw\|S2]] (login, refresh, logout, fail-closed) và [[technical-documents/c4/09-3-sequence-booking-failover.excalidraw\|S3]] (Gateway chuyển instance và Kafka rebalance). E1, E2 chốt 2026-11-25, các điểm khác duyệt ở PQ-61 |
| D15 | D07 §4, §9, §12; SDD §7, §10 | TLS nội bộ, domain cho cookie, PLAN-M2-01 PQ-118 theo (a), tắt self-preservation. ✅ Đã làm ở D15 v1 (V5, V7) |
| D17 | D07 §9, §13; Rationale 07 §4, §5 | Trade-off và câu vấn đáp |
| ERD | PQ-61, PQ-54 | Chỉ thêm index `refresh_token (revoked_at)`, không thêm cột; ghi ở field guide Account (hình ERD không vẽ index) |

**D05, D06, D07, D09, D12, D13 đã ở `main` từ 2026-11-26.** Phần D05, D06 giữ nguyên commit của Minh tới `1ce58da`. Phần S1-29 (`49312de`) bị push thẳng lên `main` do nhầm khi PR #83 còn review; Luong Chi Bach revert (`76bd654`) rồi khôi phục (`62c5d7b`). Có mặt trên `main` **không** có nghĩa là các đề xuất đã duyệt. PR #83 đóng sau khi trả lời review; phần đồng bộ với D08 (id `token_revocation_store` ở D03, D07; màu chữ và tiêu đề sơ đồ theo D08; redirect sang Google, PayPal chỉ vẽ ở D09) đi qua nhánh `feature/hai/d07-S1-29` (dựng lại từ `main` ngày 2026-11-26) và [PR #86](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/pull/86), vào `main` ngày 2026-11-26 (`e6637fa`). Thay đổi vào `main` luôn qua PR, không push thẳng. D06 đổi thì rà lại D07 §8, §10. Nhánh `feature/minh/d08-d10` tách từ `c5194b5`, đã rebase lên `main` (`16ced19`) rồi merge `main` có PR #86 (`e6637fa`) ngày 2026-11-26, giữ nội dung của cả hai; sau đó đổi tên thành `feature/minh/d08-d10-d11-d14` (§6.6). Mã câu hỏi mới cấp theo quy tắc ở §6.0 (kiểm mọi nhánh đang mở). Nhánh đã push thì lấy `main` mới bằng **merge**, không rebase (giống §6.4).

**#5b đã xong (2026-11-28):** PQ-61 đã chuyển sang Đã chốt, Rationale 07 và SDD Edge `approved`. **#7d đã xong (2026-11-28):** PQ-57 đã chuyển sang Đã chốt; quota E11 CP đồng ý (K75), cách chia không đổi. Design của Minh (D08, D10, D11, D14) đã bỏ nhãn đề xuất D07 ngày 2026-11-29 (PR #92).

### 6.8. Dùng D09 cho các việc sau

**D09 là nguồn chuẩn về kiến trúc frontend.** Sơ đồ chính thức là [[technical-documents/c4/03-container-frontend|Frontend Container]] (**duy nhất**, ARCH-D01; không vẽ bản thứ hai). Lý do ở [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|Rationale FE 02]], cách dùng ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough|Walkthrough]]. Mã lỗi và token theo [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]] (§6.7), không chép lại số.

| Phần | Trạng thái | Cách dùng |
|---|---|---|
| Nơi giữ token | ✅ D07 E2 | Dùng thẳng |
| Tên 12 container và 7 gói Business Components | ✅ Team PP 2026-11-28 (PQ-58) | D12, D13, D14 dùng **đúng tên này**; đổi tên thì sửa sơ đồ trước |
| Headless không import service, State, gói nghiệp vụ; hai gói không import nhau | ✅ F8 (PQ-58) | Giữ làm ràng buộc khi vẽ D12, D13 |
| Vite, React, TypeScript, React Router, Redux Toolkit, Axios | ✅ F3 (PQ-58) | Dùng thẳng |
| Polling 15 s, khóa refresh giữa các tab, URL lúc chạy | ✅ F5, F9, F10 (PQ-58) | Làm mặc định; đo, thử ở M2 |

| Design | Đọc | Phải làm |
|---|---|---|
| D12 | D09 §3 → §5, §8 | Phóng to **Booking Components**; UI không gọi service |
| D13 | D09 §5 | Phóng to **Headless Components**, trọng tâm `useHeadlessTable`; là headless **của** D12 (ARCH-D03) |
| D14 | D09 §7, §9 | Luồng bắt đầu từ Page; mở trang, refresh, duyệt booking |
| D15 | D09 §11, C4 note §5.2 | nginx x 1 ở Máy 3, `PP_API_BASE_URL`, CSP. ✅ Đã làm ở D15 v1 (Web Server ở Máy 3) |
| D16 | D09 §11 | Frontend không có data model riêng |
| D17 | D09 §12; Rationale FE 02 §4, §5 | Trade-off và câu vấn đáp |
| S2-10 | C4 note §6 | Đối chiếu tên với D08, D12, D13 rồi lên v2 |

**Sơ đồ v2, 2026-11-30 (Tran Dinh Hai, S2-10).** Sơ đồ D09 là một trang dọc rộng 1200 px, chữ nhỏ nhất 16 px: in rộng 170 mm còn khoảng 6,4 pt (v1 khoảng 1,6 pt); build thử report thật thì hình và caption vừa một trang ở bề rộng hết trang. Khung ghi chú F1 → F10 bỏ khỏi hình (luật ở [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|Rationale FE 02]]). Đã đối chiếu tên, loại, công nghệ và kênh với D08, C4 06, C4 07: loại của ba hệ thống ngoài theo D08, Reusable → Headless là `[props]` và có cả hộp thoại, nhãn quan hệ dưới 6 từ. Element và hai đầu mũi tên giữ như v1. **Giữ một hình, không chia view:** [[assignment-requirements/clarifications/03-2026-11-30-c4-diagram-views|CL-03]] cho chia nhưng không bắt buộc, và nhóm đọc CL-03 là muốn chia Container diagram thì hỏi thêm. v2 chưa được team review. Sửa hình thì giữ khổ dọc, cỡ chữ này, và kiểm lại tên, kênh với ba sơ đồ kia.

**Đa ngôn ngữ, 2026-12-01 (Tran Dinh Hai, theo yêu cầu của Luong Chi Bach).** F11: `en`, `vi`, `th`, chỉ ở client; ngôn ngữ ở đầu URL; nhãn trong container **Locale Messages** (sơ đồ v2.1). Backend, contract CP và PMS không đổi. Không có ID requirement nên report ghi là phần mở rộng. Chờ team review. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/02-i18n-design|D09 i18n]].

**#5c đã xong (2026-11-28):** PQ-58 đã chuyển sang Đã chốt, Rationale FE 02 `approved`, sơ đồ bỏ nhãn "pending team review"; §1, dòng #5, #5c và status-tracking đã cập nhật.

### 6.9. Dùng D12, D13 cho các việc sau

**D12 là nguồn chuẩn về màn hình booking, D13 về hành vi headless.** Sơ đồ D12 chính thức: [[technical-documents/c4/06-component-booking-components|Booking Components]]. Sơ đồ D13 trong sandbox là **bản làm việc**; bản nộp là [[technical-documents/c4/07-component-headless|C4 07]] (S2-08), không tạo bản thứ ba. Lý do: [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale|Rationale FE 03]].

| Phần | Trạng thái | Cách dùng |
|---|---|---|
| Luật hủy từ ngày check-in, `OWNER_COLLECTED` (contract PMS phần 4, thay PQ-13), danh sách đọc hai shard | ✅ PQ-37, PQ-24 | Dùng thẳng |
| B1 → B7, H1 → H7 | ✅ Team PP 2026-11-28 (PQ-59); chi tiết API của B7 đã chốt ở PQ-60 | Dùng thẳng |
| API REST cho PP FE | ✅ PQ-60 (Tran Nhat Minh, 2026-11-26) | Dùng theo [[technical-documents/c4/04-component-booking-service#4. API REST cho frontend (PQ-60)\|C4 L3 Booking Service §4]]; **không** đưa vào contract với CP |
| Số file C4: 04, 05 cho D10, D11; 06 Booking Components; 07 headless; 08 Deployment (D15, PR #89); 09 sequence (D14) | 📝 Quy ước | Giữ để không trùng |

| Design | Đọc | Phải làm |
|---|---|---|
| D10 | D12 §5, §6 | Xác nhận API; duyệt và hủy lặp lại an toàn; `409` khi lệch `version` |
| D14 | D12 §6 | Rà nhánh duyệt booking và `504` trong [[technical-documents/c4/09-sequence-feature-flows#2. S1. CP tạo booking, lễ tân duyệt và release escrow 🎁\|S1]] khi D12 có thay đổi |
| S2-07 | C4 note Booking Components | Hoàn thiện sau review |
| S2-08 | D13 §2 → §6 | Vẽ sơ đồ chính thức, giữ tên component và mũi tên gọi ngược |
| S2-10 | D12, D13 | Đối chiếu tên với frontend container |
| D17 | D12 §10; D13 §5, §10 | Ví dụ maintainability, extensibility, resilience |

**Sơ đồ D12 v2, 2026-11-30 (Tran Dinh Hai).** Một trang dọc, in rộng 170 mm chữ nhỏ nhất khoảng 6,4 pt (v1 khoảng 1,6 pt). Box component nền `#1F618D`, chữ trắng như D10, lệch [[c4-rules/03-excalidraw-c4-drawing#2. Ký hiệu element|C4 Rules §2]] (ghi ở note C4); khung ghi chú B1 → B7 bỏ khỏi hình (luật ở [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale|Rationale FE 03]]). v2 thêm container `Assets` như D09, ghi Gateway → Booking `[REST/HTTPS]` như D08, và rút các nhãn còn dưới 6 từ (mũi tên Hook → Utility ghi `Validates and formats` như D09). **Giữ một hình, không chia view:** đã thử tổng quan cộng hai view, chữ chỉ lên khoảng 7,5 đến 7,9 pt, đổi lại thêm hai hình phải giải thích. v2 chưa được team review.

**Sơ đồ headless chính thức 2026-11-30 (Tran Dinh Hai).** [[technical-documents/c4/07-component-headless|C4 07]] vẽ từ bản làm việc D13: 11 component, 3 container hàng xóm, 16 quan hệ (14 của D13 và 2 quan hệ Booking, Property → Reusable đã có ở D09, để sơ đồ là một khối liền); thêm khung UI, Hook và Provider Portal như C4 06; một trang dọc, chữ nhỏ nhất khoảng 6,4 pt. Headless chỉ có tầng UI và hook (H2); tầng service và state nhìn thấy ở C4 06, nên caption và đoạn giải thích trong report phải nói đúng như vậy. Chưa review.

**#5d đã xong (2026-11-28):** PQ-59 đã chuyển sang Đã chốt, Rationale FE 03 `approved`; §1, dòng #5, #5d và status-tracking đã cập nhật. (#5e đã xong 2026-11-26: PQ-60 chốt, D12 §5 đã sửa theo D10.)

### 6.10. Dùng D15 cho các việc sau

**D15 là nguồn chuẩn về việc container nào chạy ở máy nào và cấu hình deploy.** Sơ đồ chính thức: [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment]] (sinh bằng script từ spec ở note §4; đổi thì sửa spec rồi sinh lại). Lý do: [[design-rationales/architecture-design-rationales/11-deployment-view-rationale|Rationale 11]]. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough|Walkthrough]]; 4 view làm việc (mạng, Máy 6, backup, thứ tự bật) ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index|D15 Index]], không nộp thay sơ đồ chính thức. Phân bổ máy và phương án A vẫn theo PLAN-M2-01 (§3f); lưu trữ theo D05 (§6.4), edge theo D07 (§6.7).

| Phần | Trạng thái | Cách dùng |
|---|---|---|
| V1 backup R2 private `pp-db-backups`, `pg_dump` mỗi đêm, bucket lock và lifecycle 8 ngày, cảnh báo khi bản mới nhất quá 26 giờ, snapshot trước demo | ✅ Tran Dinh Hai 2026-11-26 (đề xuất của Minh, PQ-50) | Dùng thẳng; RPO tới 24 giờ khi hỏng đĩa |
| V2 `UTF8`, `LC_COLLATE=C`, `LC_CTYPE=en_US.UTF-8` | ✅ Tran Dinh Hai 2026-11-26 | Dùng thẳng; GĐ2 chạy `show_trgm('โรงแรม')` và ghi kết quả |
| V3 mẫu tên biến `PP_DB_<DATASOURCE>_*`, `PP_REDIS_<STORE>_*`, `PP_SEARCH_ES_*`, `PP_KAFKA_*`, `PP_BACKUP_R2_*` (bỏ `GRAFANA_CLOUD_*` ngày 2026-11-28) | ✅ Tran Dinh Hai 2026-11-26 | Biến mới theo đúng mẫu; khai báo ở DevOps registry trước khi dùng |
| V4 Cloud Monitoring, Cloud Logging và Ops Agent trên Máy 1, 2, 6 theo [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09]]; không có Prometheus, Grafana | ✅ Tran Dinh Hai chốt 2026-11-28 theo đề xuất của Tran Nhat Minh ở Rationale 09 (2026-11-27) · 📝 ngưỡng (PQ-62) | RAM, CPU của Ops Agent đo ở GĐ2/GĐ3; log không chứa mật khẩu, token, email, số điện thoại |
| V5 TLS mọi kết nối giữa các VM của PP, một CA nội bộ; Kafka `SASL_SSL` 9093 và TLS Eureka chung trên Máy 4 | ✅ phần của PP (Tran Dinh Hai 2026-11-26) · ✅ phần Máy 4 dùng chung CP đồng ý 2026-11-28 (K78) | Dùng thẳng; CP để CA của PP trong truststore riêng cho Kafka, Eureka; PP báo trước khi đổi CA hoặc chứng chỉ broker |
| V6 → V12 (phân bổ 1-instance service có circuit breaker ở Gateway, Edge Proxy, Cloud NAT, Compose, GHCR, chỉ giữ backup ngoài GCP khi mất Máy 6, k3s) | ✅ Team PP 2026-11-28 (PQ-63) | Dùng thẳng; phần trên Máy 4 dùng chung CP đồng ý 2026-11-28 (K76, K77, K80) |

| Design / việc | Đọc | Phải làm |
|---|---|---|
| D14 | Walkthrough §2 | Luồng failover dùng đúng instance theo máy |
| D17 | Walkthrough §2, §5, §6; Rationale 11 §4, §5 | Ví dụ scalability, resilience, security; nêu RPO 24 giờ và Máy 6, Máy 4 là điểm lỗi đơn |
| S2-10 | C4 note §2 | Web Server nginx ở Máy 3 thuộc D15, không vẽ trong frontend container |
| PLAN-M2-01 GĐ1 → GĐ3 | HO-M1-11 §5 | Giá Cloud NAT, phí Cloud Monitoring và Logging, bucket backup; đo RAM, CPU kèm TLS; điền biến V3 |
| D08 / S2-09 (backend container v2) | Rationale 11 V5 | ✅ 2026-11-29 (PR #92): nhãn trên D08 đã đổi thành `[HTTPS]` (Gateway → service, service → Discovery) và `[Kafka, SASL_SSL]` theo V5 |

**#8b đã xong (2026-11-28):** PQ-63 đã chuyển sang Đã chốt, Rationale 11 `approved`, sơ đồ bỏ nhãn chờ duyệt (sửa spec, sinh lại); §1, dòng #8, #8b, HO-M1-11 và status-tracking đã cập nhật.

Xong một dòng: cập nhật sổ PQ và status-tracking trước, rồi đổi trạng thái ở bảng §6.3. Dòng mới thêm vào đúng vị trí phụ thuộc; chèn giữa thì dùng hậu tố `b`, `c` để không đổi số các dòng khác.

### 6.11. D19 phụ thuộc tài liệu khác: đổi nguồn thì sửa D19 cùng đợt

**D19 là nguồn chuẩn về luồng ảnh và logo** (upload, resize, lưu R2, ai giữ object key, consumer lấy ảnh thế nào). Tài liệu: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|Walkthrough D19]] và ba sequence S7 → S9 trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/00-index|D19 Index]]. D19 chỉ **ghi lại** quyết định của các design khác, nên khi nguồn đổi thì D19 sai theo.

**Quy tắc bắt buộc:** ai sửa một mục ở cột "Nguồn" dưới đây thì sửa phần D19 tương ứng **trong cùng PR**, và ghi vào mô tả PR "đã cập nhật D19 §...". Không sửa được ngay (ví dụ chưa rõ tác động) thì ghi một dòng vào [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough#15. Việc đồng bộ ra ngoài D19|walkthrough §15]] kèm tên người và PR, rồi báo Luong Chi Bach (owner D19). Reviewer của PR kiểm mục này trước khi approve.

| Nguồn thay đổi | Ví dụ | Sửa ở D19 |
|---|---|---|
| D03 SD11, R9; DevOps registry biến `R2_*` | Đổi bucket, quyền access key, URL công khai, nhà cung cấp kho ảnh | Walkthrough §2, §3.1, §7, §12; lifeline Cloudflare R2 ở S7 → S9 |
| D01 G07; D04 field guide Account, Catalogue, Search | Đổi nơi resize, kích thước WebP, cột `logo_object_key`, `room_image`, `cover_thumbnail_key`, `image_object_keys`, mẫu key | §2, §3.2, §3.3, §8; S7 bước 4, S8 bước 5 |
| SM-05 (T2, T4, T5); D18 R16 | Đổi guard xóa, thứ tự ghi R2 trước DB, giới hạn 1 → 10 ảnh | §5, §9, §10; S8 bước 4, 7 và nhánh lỗi |
| Kafka catalog; D05 §5 (outbox, chuyển shard, PQ-48); D06 (PQ-52) | Đổi trường ảnh của `provider-changed`, `listing-changed`, giao thức outbox, khóa khi chuyển shard | §3.2, §9; S7 bước 6 → 9, S8 bước 7, 9 → 10; nhãn ✅ / 📝 theo trạng thái PQ |
| D07 | Đổi route, kiểm JWE, giới hạn body, rate limit, breaker | §3.1, §7, §8, §9 |
| D08 (C4 02), D09 (C4 03) | Đổi tên container, số instance, cạnh tới R2, route `/providers/**`, `/rooms/**` | Tên và số instance trên lifeline S7 → S9; §3.1, §11 |
| D15 | Đổi CSP `img-src`, máy chạy Account, Catalogue | §6, §8 |
| Contract PR #3 (PP-API-02 → 05, gợi ý sự kiện); PMS contract (D18) | Đổi `logoUrl`, `imageUrls`, thêm thumbnail, đổi số ảnh | §3.2, §6, §11 (I7 → I9); S9 bước 6 → 11 |
| S2-06 (component #2) | Chọn Catalogue làm BE component diagram | §11 I14; tên component ảnh đề xuất ở §8 |
| PQ-68 được trả lời | Team duyệt hoặc bỏ đề xuất 📝 của D19 | Đổi nhãn ở §4 → §10, §14; mục bị bỏ thì sửa luôn sequence |

**Cách sửa sơ đồ S7 → S9:** tắt "Compress Excalidraw JSON in Markdown" trước khi mở (vault `D:\RMIT\system-architecture` đang bật, 2026-12-01). Text id giữ đúng 8 ký tự và khớp `## Text Elements`; trước khi commit chạy `grep -c compressed-json` trên ba file, kết quả phải là 0 (§3a.6, §3a.7). Sửa xong thì đổi dòng `Updated:` trên sơ đồ.

**Chiều ngược lại:** D19 đổi một đề xuất thì việc sửa tài liệu nguồn đi theo danh sách ở walkthrough §15; không tự sửa tài liệu của người khác khi chưa báo owner (§6.0).

## 🔗 Liên kết kiến thức
- [[00-index|Project Index]]
- [[obsidian-skills/obsidian-skills/00-index|Obsidian Skills]]
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
- [[assignment-requirements/milestone-1/02-milestone-1-progress-meeting|Milestone 1 Progress Meeting (Week 5)]]
- [[technical-documents/devops/00-index|DevOps Documentation]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]]
- [[c4-rules/00-index|C4 Rules]]
- [[documents/system-branding/01-roomscanner-design-guideline|RoomScanner Design Guideline]]
- [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Edge, Security & Resilience Rationale (D07)]]
- [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|Frontend Architecture Rationale (D09)]]
- [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale|Booking & Headless Components Rationale (D12, D13)]]
- [[design-rationales/architecture-design-rationales/11-deployment-view-rationale|Deployment View Rationale (D15)]]
- [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment - Provider Portal (D15)]]
- [[communications-chanel/00-index|Communications Channel]]
- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[templates/05-milestone-1-report-template/00-index|Milestone 1 Report Template]]
- [[sandbox/status-tracking|Sandbox Status Tracking]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|PLAN-M1-02 Pending Questions]]
- [[templates/01-meeting-minutes/01-meeting-minutes-template|Meeting Minutes Template]]
