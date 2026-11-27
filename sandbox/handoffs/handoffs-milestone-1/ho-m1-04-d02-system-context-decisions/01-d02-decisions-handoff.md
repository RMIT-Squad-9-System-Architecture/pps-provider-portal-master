---
id: HO-M1-04
tags: [handoff, milestone-1, c4, context, decision, pps]
aliases: [Handoff D02 Decisions, HO-M1-04 Handoff]
status: Draft
created: 2026-11-24
---
# 🤝 Handoff - D02 System Context: quyết định đã chốt 2026-11-24

> [!abstract] Tóm tắt
> Ngày 2026-11-24 người dùng chốt các việc mở của [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/01-system-context-walkthrough#5. Câu hỏi mở và việc tiếp theo|D02 §5]]: **N1** duyệt hết C2, C3, C5, C7; **N2** xác nhận PayPal + tài khoản platform dùng chung với CP; **N5** duyệt cập nhật cột "Phủ" trong ma trận D01; **N6** chốt CP **làm cả 3 bonus** CL-01. Kết quả: G02 và G11 đóng, D02 v0.3 thành bản đã duyệt. Còn mở **N3** (PR contract PMS) và **N4** (PMS lưu bản sao hay forward).

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-04-d02-system-context-decisions/00-index|HO-M1-04]] · [[sandbox/status-tracking|Status Tracking]] · [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|Rationale]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Quyết định đã chốt]] |
| 2 | [[#2. Tài liệu đã cập nhật]] |
| 3 | [[#3. Gửi team CP]] |
| 4 | [[#4. Việc còn mở]] |
| 5 | [[#5. Cập nhật phương án giám sát]] |

## 1. Quyết định đã chốt

| # | Việc | Quyết định | Hệ quả |
|---|---|---|---|
| N1 | Duyệt C2, C3, C5, C7 | ✅ Duyệt hết | C2 vẽ Guest nối CP; C3 SSO = **Google**; C5 = "Email Service [SMTP]", tên sản phẩm chọn sau; C7 PMS chuyển booking squad đối tác về PP (chi tiết vẫn chờ N4) |
| N2 | PayPal + tài khoản platform dùng chung với CP (C4) | ✅ Xác nhận | Khớp CP K15, R-03; **G02 đóng** (đủ email, SSO, payment) |
| N5 | Cập nhật cột "Phủ" ma trận D01 cho ID của D02 | ✅ Duyệt | PP-REG-S03, PP-REG-U01, PP-LOGIN-U01, PP-MONEY-U01, PP-PMS-S02, PP-EVENT-S01 → 🟡. PP-PMS-S01 giữ ⚠ G05 vì G05 thuộc D03, chưa duyệt |
| N6 | CP có làm 3 bonus CL-01 không | ✅ **Làm hết**: CP-MONEY-U04, CP-EVENT-U03, CP-SEARCH-M01 | **G11 đóng**; Q-D03-7 đóng; sơ đồ L1 giữ nguyên quan hệ escrow, `rs.event.*`, search Kafka; mock CP (Forum D02) chỉ dự phòng khi CP trễ |

## 2. Tài liệu đã cập nhật

| Tài liệu | Thay đổi |
|---|---|
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/01-system-context-walkthrough\|D02 Walkthrough]] | Abstract → v0.3 đã duyệt; C2, C3, C4, C5, C7 → ✅; §4 dòng Bonus → ✅; N1, N2, N5, N6 gạch và ghi ngày chốt |
| [[technical-documents/c4/01-context-provider-portal\|C4 L1 - System Context]] | Trạng thái → đã duyệt; traceability Google, PayPal → chốt; O1, O2, O3, O4 cập nhật |
| [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale\|Rationale D02/D03]] | Phần D02 (SD2) đã duyệt; phần D03 vẫn đề xuất; phụ thuộc CP đã xác nhận |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix\|D01 Traceability Matrix]] | Cột "Phủ" của 6 ID → 🟡; G02, G11 → đóng |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough\|D03 Walkthrough]] | Q-D03-7 đóng |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix\|Dependency Matrix]] | Dòng D02 cập nhật |
| [[AGENTS\|AGENTS.md]] §3b.5 | Ghi CP làm cả 3 bonus |

## 3. Gửi team CP

| # | Nội dung | Vì sao |
|---|---|---|
| 1 | PP xác nhận dùng PayPal sandbox, một tài khoản platform dùng chung, mỗi team một REST app; ghi vào contract mục "open item: gateway choice" | S1-14; trước đây là lập trường một phía của CP |
| 2 | Ghi cam kết CP làm CP-MONEY-U04, CP-EVENT-U03, CP-SEARCH-M01 vào API contract (bằng chứng TW: issue / biên bản) | Luồng escrow và thông báo sự kiện của PP cần CP làm đối tác thật (INT-U01 → INT-U03) |
| 3 | Gợi ý CP dùng Google cho SSO để chung client library | Không bắt buộc (D02 §4) |

## 4. Việc còn mở

| # | Việc | Owner | Chặn design nào |
|---|---|---|---|
| 1 | **N3** - Mở PR contract PMS draft 0.2.1 ở repo contract, nhờ CP duyệt. 2026-11-24 rà lại: `04-cross-ecosystem-pms.md` đã khớp K36, K37 và Forum D02; sửa thêm ví dụ extensibility còn lệch trong `03-quality-attributes.md` §6 (5 file thay đổi, chưa commit) | [CẦN ĐIỀN] (S1-15, S1-16) | D06, D11 |
| 2 | **N4** - Chốt PMS lưu bản sao hay forward (Q3) trong PMS contract với squad đối tác | [CẦN ĐIỀN] (S1-16, S2-11) | D06, D11, D18 |
| 3 | Bỏ dấu `*` của Google và PayPal trên sơ đồ Excalidraw L1 (R2 và PMS forward giữ `*`), export lại SVG | [CẦN ĐIỀN] | - |
| 4 | Cloudflare R2 (C12, SD11) chưa nằm trong N1 → vẫn chờ team review | Team PP | D05, D08 |
| 5 | Ghi bằng chứng quyết định (biên bản họp / comment issue S1-06 #10) cho teamwork evidence; quyết định hiện chỉ ghi theo xác nhận của người dùng | [CẦN ĐIỀN] | - |

## 5. Cập nhật phương án giám sát

Người dùng chọn Cloud Monitoring, Cloud Logging và Ops Agent cho Provider Portal trên GCP. [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09]] ghi lý do và các bước kiểm chứng trong kế hoạch M2. D15 áp dụng quyết định này khi hoàn thiện Deployment View.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/00-index|D02 Index]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index|HO-M1-01 API Contract]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01 Bonus Feature]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]
