---
id: HO-M2-11
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 QA-15 - RC-02 của Client: vì sao tải logo lúc mạng chậm lại báo lỗi sớm?

> [!abstract] TL;DR
> Web chỉ chờ **15 giây** cho mọi request, còn Gateway cho tải logo tới **30 giây**. Mạng chậm thì web báo lỗi trước, trong khi logo có thể vẫn được lưu. Sửa bằng cách cho riêng tải ảnh chờ khoảng 35 giây.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-14-gateway-modules|QA-14]]

**PR:** [pps-provider-client#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8) · **Comment:** [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/07-pps-provider-client-pr-8|RC-02]] · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-15-client-rc-02.excalidraw]]

Mốc 20 giây là ví dụ, không phải số đo.

> [!tip] Cách nhớ
> Bưu điện nói kiện hàng có thể mất tới 30 phút. Bạn chỉ đợi 15 phút rồi về báo "gửi thất bại", nhưng hàng có thể vẫn tới nơi.

## 2. Chuyện gì xảy ra

| Giây | Web | Phía server |
|---|---|---|
| 0 | Gửi ảnh | Bắt đầu nhận |
| 15 | **Bỏ cuộc, báo lỗi** | Gateway vẫn đang chờ |
| 20 | Đang hiện lỗi | Nếu đã nhận đủ ảnh, có thể vẫn lưu xong |
| Sau đó | Tải lại trang có thể thấy logo mới | |

## 3. Trong code

| Chỗ | Con số | Áp dụng cho |
|---|---|---|
| Web: [HttpUtil.ts:40](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/blob/d915fde92975e7f29427da193749e5733ad1b428/src/http/HttpUtil.ts#L40) | 15 giây | Mọi request |
| Gateway: `application.yaml`, route `/providers/me/logo` | 30 giây | Tải logo |
| Gateway: `application.yaml`, route `/providers/**` | 5 giây | Xem, lưu hồ sơ |

Với việc thường, 15 giây của web là đủ vì Gateway chỉ chờ 5 giây. Chỉ tải ảnh là không đủ.

## 4. Cách sửa

Giữ 15 giây cho mọi việc. Riêng tải ảnh đặt khoảng **35 giây**, dài hơn Gateway một chút để web luôn nhận được câu trả lời thật.

## 5. Mức độ

- **Nhẹ:** chỉ gặp khi mạng chậm, không mất dữ liệu.
- **Có từ trước PR này:** dòng 15 giây có từ lúc tạo repo (2026-12-12).
- **Spec:** SDD Edge cho tải logo và ảnh phòng 30 giây ở Gateway, không nói web phải chờ bao lâu.
- **Nên sửa sớm** vì tải ảnh phòng sau này cũng sẽ gặp đúng lỗi này.

## 6. Phải cập nhật spec

> [!warning] Chưa làm
> [[technical-documents/sdd/01-edge-security-resilience|SDD 01]] §2 chỉ ghi Gateway chờ bao lâu. Cần bổ sung quy tắc "web phải chờ lâu hơn Gateway" và con số cho tải ảnh. Đã nhờ PIC trong [comment RC-02](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8#issuecomment-8038781410).

## 🔗 Liên kết kiến thức
- [[technical-documents/sdd/01-edge-security-resilience|SDD 01 Edge, Security & Resilience]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/07-pps-provider-client-pr-8|Review pps-provider-client#8]]
