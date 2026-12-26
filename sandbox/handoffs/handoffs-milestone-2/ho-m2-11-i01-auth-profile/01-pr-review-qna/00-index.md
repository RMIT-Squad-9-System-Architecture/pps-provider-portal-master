---
id: HO-M2-11
tags: [moc, handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 HO-M2-11 - PR Review QnA (Mục lục)

> [!abstract] Phạm vi
> Log mọi hỏi đáp trong quá trình review PR I01, với Claude hay với bất kỳ ai. Comment về code nằm ở folder PR Review của plan, không ghi ở đây.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/00-index|HO-M2-11]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log\|QnA Log]] | Bảng hỏi đáp theo thời gian |
| QA-01 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-01-branch-checkout\|Các branch đã checkout đúng chưa?]] | Giải thích đầy đủ, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-01-branch-checkout.excalidraw\|sơ đồ Excalidraw]] |
| QA-02 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-02-deploy-27-summary\|PR pps-deploy#27 làm gì?]] | Giải thích đầy đủ, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-02-deploy-27-summary.excalidraw\|sơ đồ Excalidraw]] |
| QA-03 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-03-account-kafka-topics\|create-topics.sh và hai topic của Account là gì?]] | Giải thích đầy đủ, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-03-account-kafka-topics.excalidraw\|sơ đồ Excalidraw]] |
| QA-04 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-04-kafka-in-compose\|Phần Kafka trong các file compose lưu thông tin gì?]] | Giải thích đầy đủ, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-04-kafka-in-compose.excalidraw\|sơ đồ Excalidraw]] |
| QA-05 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-05-eureka-rc-01\|RC-01 của Eureka nghĩa là gì?]] | Giải thích đầy đủ, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-05-eureka-rc-01.excalidraw\|sơ đồ Excalidraw]] |
| QA-06 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-06-dns-cache-ttl\|networkaddress.cache.ttl = 5 trong Discovery để làm gì?]] | Giải thích đầy đủ, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-06-dns-cache-ttl.excalidraw\|sơ đồ Excalidraw]] |
| QA-07 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-07-discovery-data-flow\|Luồng dữ liệu trong Discovery Service đi như thế nào?]] | Giải thích đầy đủ, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-07-discovery-data-flow.excalidraw\|sơ đồ Excalidraw]] |
| QA-08 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-08-discovery-module-flow\|Luồng dữ liệu bên trong repo Discovery đi qua các file nào?]] | Giải thích đầy đủ, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-08-discovery-module-flow.excalidraw\|sơ đồ Excalidraw]] |
| QA-09 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-09-account-rc-01\|RC-01 của Account: vì sao đăng xuất có thể sót phiên?]] | Luồng code, so sánh hai method, cách sửa, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-09-account-rc-01.excalidraw\|sơ đồ Excalidraw]] |
| QA-10 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-10-account-rc-02\|RC-02 của Account: vì sao vài logo nhỏ có thể làm sập đăng nhập?]] | Vì sao tốn RAM, luồng code, số đo thử, cách sửa, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-10-account-rc-02.excalidraw\|sơ đồ Excalidraw]] |
| QA-11 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-11-client-rc-01\|RC-01 của Client: vì sao mở hai tab hai tài khoản lại gửi nhầm?]] | Tình huống, cách đọc luồng theo module, cách sửa, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-11-client-rc-01.excalidraw\|sơ đồ Excalidraw]] |
| QA-12 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-12-token-states\|Access token và refresh token có những trạng thái nào?]] | Trạng thái, ví dụ một phiên, hai lỗi RC-01 theo trạng thái, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-12-token-states.excalidraw\|sơ đồ Excalidraw]] |
| QA-13 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-13-own-application-interceptor\|OwnApplicationInterceptor chặn service mạo danh như thế nào?]] | Logic từng bước, bốn loại quyền READ, APPLICATION, PEER, SHARED, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-13-own-application-interceptor.excalidraw\|sơ đồ Excalidraw]] |
| QA-14 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-14-gateway-modules\|Gateway chỉ có access, config và filter thì đã đủ chưa?]] | Vai trò ba folder, vì sao khác Account, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-14-gateway-modules.excalidraw\|sơ đồ Excalidraw]] |
| QA-15 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-15-client-rc-02\|RC-02 của Client: vì sao tải logo lúc mạng chậm lại báo lỗi sớm?]] | Dòng thời gian trước và sau khi sửa, kèm [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-15-client-rc-02.excalidraw\|sơ đồ Excalidraw]] |
