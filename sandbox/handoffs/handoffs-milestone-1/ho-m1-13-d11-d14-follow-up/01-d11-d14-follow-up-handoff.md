---
id: HO-M1-13
design: [D11, D14]
tags: [handoff, milestone-1, c4, pps]
aliases: [HO-M1-13 Follow-up, PR 92 Follow-up]
updated: 2026-11-29
---
# HO-M1-13 - Việc nối tiếp sau D11 và D14

> [!abstract] Tóm tắt
> Làm bảng §3 trước vì có hạn 00:00 ngày 29/11, rồi §4 để đưa PR #92 vào `main`. Bước đang bị chặn thì giữ nguyên và làm bước kế tiếp đủ đầu vào. Xong một bước thì đổi cột Trạng thái cùng đợt. Quy tắc chung ở AGENTS §6.0, §6.1.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-13-d11-d14-follow-up/00-index|HO-M1-13]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/status-tracking|Status Tracking]]

## 1. Mốc và PR đang chờ

Cập nhật 2026-11-29. Team Meeting 2026-11-28 ([issue #98](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/98); biên bản ở [PR #99](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/99), chưa vào `main`): Batch 2, Batch 3 và D16 gia hạn tới **00:00 ngày 29/11**; bỏ Prometheus, Grafana và thay bằng hướng dẫn tích hợp ([#96](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/96)); lấy `main` về các nhánh đang mở ([#97](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/97)).

| PR | Nhánh | Mang gì | Trạng thái lúc cập nhật |
|---|---|---|---|
| [#89](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/89) | `feature/hai/d15-S1-30` | D15, sơ đồ C4 08, Rationale 11, HO-M1-11; đóng PQ-58, PQ-59, PQ-61 và PQ-63 (D15 V6 → V12) | Đã merge ngày 2026-11-28 (`ce2f323`) |
| [#92](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/92) | `feature/minh/d11-d14` | D11, D14; đóng PLAN-M2-01 PQ-117, bỏ phần D15 của PQ-52 | Bách đã comment (mục 2); đã lấy `main` về và giải conflict; chưa merge |

## 2. Review PR #92 của Luong Chi Bach (2026-11-28)

| Điểm | Xử lý | Trạng thái |
|---|---|---|
| PQ-63 trùng với PR #89 | Câu `pms.rating.snapshot` của D11 đổi thành PQ-65, mã kế tiếp PQ-66; PQ-64 giữ nguyên. Không sửa nhánh của PR #89 | ✅ |
| Sơ đồ C4 `08` trùng với D15 | Sequence của D14 đổi sang `09`, `09-1` → `09-6`. Không dùng `07` vì đã dành cho S2-08 | ✅ |
| Merge PR #89 trước rồi bỏ nhãn đề xuất, xuất lại SVG | Theo §4 bước B2 → B4 | ✅ 2026-11-29 |
| AGENTS chứa danh sách việc cá nhân | Chuyển hai bảng sang handoff này; AGENTS giữ quy tắc kiểm mã | ✅ |
| Rủi ro: S5, S6 dựa trên contract PMS chưa chốt (PQ-42, PQ-55) | Gợi ý của Bách: nếu cần thì bàn giao cho CP (Lam) kiểm. Gắn với AGENTS §6.3 #6 | ⚪ Chưa quyết |
| Rủi ro: S3, S4 rà lại sau khi PR #89 vào `main` | PR #89 đóng PQ-61; ngưỡng ở PQ-62 vẫn mở | ✅ Nhãn đã rà ở B4; PQ-62 vẫn mở |
| Trùng mã: nhánh `feature/hai/d18-S1-31` (D18) dùng `HO-M1-12`, commit `6b19d10` lên `origin` trước handoff này | Handoff này đổi từ `HO-M1-12` sang `HO-M1-13` theo AGENTS §6.0 quy tắc 1; D18 giữ `HO-M1-12`, không sửa nhánh của Hải | ✅ 2026-11-29 |

## 3. Việc có hạn, không phải chờ PR #89

| Bước | Việc | Cần trước | Xong khi | Trạng thái |
|---|---|---|---|---|
| A1 | D17 ([#77](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/77), AGENTS §6.3 #12) | D14 v1 trên `feature/minh/d11-d14`; D15 đọc ở nhánh PR #89 bằng `git show origin/feature/hai/d15-S1-30:<đường dẫn>`; ví dụ D16 bổ sung sau | Sáu quality attribute, mỗi cái 2 điểm mạnh, 2 hạn chế kèm ví dụ; đã push và gửi Bách review | ✅ 2026-11-29: v1 viết xong trên `feature/minh/d17` ([[sandbox/handoffs/handoffs-milestone-1/ho-m1-14-d17-quality-attributes/00-index\|HO-M1-14]]); đã push và gửi Bách review ở [PR #101](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/101). Hạn 29/11 00:00 đã qua |
| A2 | D16: kiểm cần gì từ CP và squad của Vinh (biên bản 28/11, việc #3). [#33](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/33) ghi owner Bách, hạn 01/12 | AGENTS §6.3 #15 | Danh sách đầu vào còn thiếu ghi vào index D16 hoặc sổ PQ | ⚪ Hạn 29/11 00:00 |
| A3 | S1-22 traceability (AGENTS §6.3 #14) | Ma trận D01 cập nhật theo PR (PQ-30) | Ma trận khớp D11, D14, D17 | ⚪ Hạn gốc 28/11, họp 28/11 không nhắc |
| A4 | S1-34 ([#96](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/96)): nhánh mới từ `main`, viết hướng dẫn tích hợp Prometheus + Grafana. Trên `main` hai tên này chỉ còn ở Rationale 09 (lựa chọn đã loại) | - | DoD của #96: hướng dẫn xong, Bách review, vào `main` | ⚪ Chưa có hạn |
| A5 | Review data model (AGENTS §6.3 #10) | D04, D05 | Có bằng chứng review của Bách, Minh, Hải | ⚪ Hạn gốc 27/11 |

## 4. Đưa PR #92 vào `main`

| Bước | Việc | Cần trước | Xong khi | Trạng thái |
|---|---|---|---|---|
| B1 | Đổi mã trùng (PQ-65, sơ đồ 09) và báo Hải: D11 đã nhường PQ-63, D14 đã nhường số 08 | - | Đã push, Hải biết | 🟡 Đã sửa và push; còn báo Hải |
| B2 | PR #89 vào `main` | Bách review | PR đã merge | ✅ 2026-11-28 |
| B3 | Lấy `origin/main` vào `feature/minh/d11-d14` và giải conflict (AGENTS, sổ PQ, status-tracking, index). Dùng merge theo AGENTS §6.4, §6.6; nhánh đã rebase và squash ngày 28/11, muốn viết lại lịch sử nữa phải hỏi người dùng | B2 | PR #92 mergeable; kiểm wikilink và sổ PQ đạt | ✅ 2026-11-29 (merge, không rebase) |
| B4 | Bỏ nhãn đề xuất D07, D09, D12/D13 (PQ-61, PQ-58, PQ-59) trong D08, D10, D11, D14, D17, HO-M1-07/09/10, C4 02, 04, 05, 09; xuất lại SVG. E11 bỏ nhãn theo K75 (CP đồng ý quota 2026-11-28); phần semantics của PQ-53 giữ nhãn lúc đó, đã bỏ sau khi CP đồng ý 2026-12-03. PQ-57 cũng đã chốt (K74) | B3 | Design của Minh không còn nhãn chờ ba mã này | ✅ 2026-11-29; D17 mới có index; sơ đồ 04, 05 không có nhãn cần đổi |
| B5 | Phần còn lại của HO-M1-11 §7 (bản mới nhất, sau B3) và rà mô tả cắt chuyển ở D05 §6.3, D06, message catalog theo V11 của D15 | B3 | Mỗi dòng §7 đã làm hoặc đã phản hồi owner | ✅ 2026-11-29, phản hồi ghi ở HO-M1-11 §7 |
| B6 | Cập nhật mô tả PR #92 (mã PQ mới, sơ đồ 09, đợt 28/11), lấy review rồi merge, đóng [#76](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/76) | B4, B5; Bách review | PR đã merge, status-tracking và AGENTS §1 cập nhật | 🟡 2026-11-29: mô tả PR đã cập nhật, đã nhờ Bách review lại; chờ approve rồi mới merge và đóng #76 |

## Cập nhật 2026-11-29: PQ-55 và khóa rating

Merge `main` (ERD v0.2.1, #102, #103) vào nhánh. D11 và D14 cập nhật theo câu trả lời của CP cho PQ-55 ([CP K81 → K85](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/blob/main/design-rationales/01-decisions-log.md), chờ Squad 10) và D18-2 (đóng PQ-65). Chưa làm: D18-3 (gói nối tiếp, D11 §7) theo đề nghị trong handoff D18 ([PR #100](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/100)), và nhãn PQ-55 ở D10.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/00-index|HO-M1-09]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/00-index|HO-M1-10]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]]
- [[AGENTS|Project Rules §6]]
