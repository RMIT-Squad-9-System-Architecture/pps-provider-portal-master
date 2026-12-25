---
id: HO-M2-11
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 QA-06 - networkaddress.cache.ttl = 5 trong Discovery để làm gì?

> [!abstract] TL;DR
> TTL là thời gian Java nhớ kết quả đổi tên máy sang địa chỉ IP. Đặt 5 giây thay cho 30 giây mặc định, để hai Eureka nhận ra nhau nhanh sau khi một bên được tạo lại.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log|QnA Log]]

**PR:** [pps-discovery-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/4) · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-06-dns-cache-ttl.excalidraw]]

## Chi tiết

```java
Security.setProperty("networkaddress.cache.ttl", "5");
SpringApplication.run(DiscoveryServiceApplication.class, args);
```

**TTL (time to live)** là hạn dùng của một kết quả đã nhớ. Hỏi `eureka-2` ở địa chỉ nào, Java nhớ câu trả lời trong thời gian này, hết hạn mới hỏi lại.

## Vì sao cần

1. Hai Eureka chép danh sách service cho nhau bằng user `eureka-peer`. User này có toàn quyền ghi, nên `RegistryAccess` chỉ chấp nhận khi request đến đúng từ địa chỉ của peer.
2. Mỗi lần deploy, container được tạo lại và có thể nhận IP mới.
3. Nếu Java còn nhớ IP cũ, peer thật bị từ chối cho tới khi kết quả cũ hết hạn.

| TTL | Peer có IP mới bị từ chối tối đa |
|---|---|
| Mặc định | Khoảng 30 giây |
| Trong PR | Khoảng 5 giây |

Dòng này đặt trước `SpringApplication.run` vì Java chỉ đọc giá trị một lần, ở lần tra tên đầu tiên.

## Đánh đổi và điểm cần để ý

- Tra tên nhiều hơn, tối đa một lần mỗi 5 giây cho mỗi tên. Không đáng kể.
- Cài đặt này chỉ áp dụng cho lần tra **thành công**. Tra **thất bại** (peer đang tắt) theo `networkaddress.cache.negative.ttl`, mặc định 10 giây, PR chưa đổi. Vì vậy peer vừa bật lại vẫn có thể bị từ chối tới khoảng 10 giây. Ảnh hưởng nhỏ, có thể góp ý đặt thêm giá trị này.

**Vị trí:** `DiscoveryServiceApplication.java:15`, dùng ở `RegistryAccess.java`, hàm `comesFromAPeer`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]
