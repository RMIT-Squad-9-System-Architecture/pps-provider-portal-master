---
id: HO-M2-11
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 QA-14 - Gateway chỉ có access, config và filter thì đã đủ chưa?

> [!abstract] TL;DR
> **Đủ.** Gateway là bảo vệ ở cổng: kiểm tra request rồi chuyển tới đúng service. Nó không xử lý nghiệp vụ và không có database riêng, nên không cần các lớp Controller, Service, Domain, Repository như Account.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-13-own-application-interceptor|QA-13]]

**PR:** [pps-gateway-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5) · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-14-gateway-modules.excalidraw]]

> [!tip] Cách nhớ
> Gateway giống **bảo vệ tòa nhà**. `filter/` là các chốt kiểm, `access/` là cuốn nội quy để chốt kiểm tra theo, `config/` là phần cài đặt. Việc của từng văn phòng thì văn phòng đó tự làm.

## 2. Ba folder làm gì

| Folder | Vai trò | Ví dụ |
|---|---|---|
| `filter/` | Các chốt kiểm mà request phải đi qua | [ApiRequestFilter](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/blob/0e634b5c3a096dd0bdae5332a69dd2a6e1905a0b/src/main/java/com/roomscanner/pps/gateway/filter/ApiRequestFilter.java): chốt chính, gọi lần lượt các bước kiểm |
| `access/` | Luật: ai được làm gì | [PathClassifier](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/blob/0e634b5c3a096dd0bdae5332a69dd2a6e1905a0b/src/main/java/com/roomscanner/pps/gateway/access/PathClassifier.java): đường dẫn này cần đăng nhập không. [RevocationChecker](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/blob/0e634b5c3a096dd0bdae5332a69dd2a6e1905a0b/src/main/java/com/roomscanner/pps/gateway/access/RevocationChecker.java): token bị thu hồi chưa. [RateLimiter](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/blob/0e634b5c3a096dd0bdae5332a69dd2a6e1905a0b/src/main/java/com/roomscanner/pps/gateway/access/RateLimiter.java): có gọi quá nhiều không |
| `config/` | Nối các phần lại, giữ các con số giới hạn | [EdgeProperties](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/blob/0e634b5c3a096dd0bdae5332a69dd2a6e1905a0b/src/main/java/com/roomscanner/pps/gateway/config/EdgeProperties.java): giới hạn số lần gọi, dung lượng. [LoadBalancerConfig](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/blob/0e634b5c3a096dd0bdae5332a69dd2a6e1905a0b/src/main/java/com/roomscanner/pps/gateway/config/LoadBalancerConfig.java): gọi lại thì bỏ qua bản service vừa lỗi |

## 3. Vì sao không có Controller

Đường dẫn nào đi tới service nào được khai báo trong [application.yaml](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/blob/0e634b5c3a096dd0bdae5332a69dd2a6e1905a0b/src/main/resources/application.yaml), không cần viết code Java.

| | Account | Gateway |
|---|---|---|
| Việc chính | Xử lý nghiệp vụ: đăng ký, đăng nhập, hồ sơ | Kiểm tra rồi chuyển tiếp |
| Database riêng | Có | Không, chỉ đọc danh sách token bị thu hồi ở Redis |
| Cách chia folder | Controller → Service → Domain ← Repository | `filter/`, `access/`, `config/` |

## 4. Đánh giá khi review

- **Cấu trúc ổn, không cần comment.** `filter/` dùng `access/` và `config/`, `config/` dùng `access/`, còn `access/` không gọi ngược lại. Không có vòng lặp.
- `filter/internal/` chỉ chứa phần các filter dùng riêng.
- README của repo mô tả đúng cấu trúc và thứ tự request đi qua.
- **Điểm cần để ý:** `ApiRequestFilter` dài 299 dòng, là file dài nhất của Gateway. Đây là chuyện dễ đọc, không phải sai kiến trúc.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-08-discovery-module-flow|QA-08 Luồng bên trong repo Discovery]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Edge, Security & Resilience]]
