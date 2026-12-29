---
id: HO-M2-30
tags: [handoffs, milestone-2, qna, infrastructure, pps]
aliases: [QA-02 PQ-3001 Tài khoản Kafka]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 💬 QA-02 - PQ-3001: ai tạo tài khoản Kafka riêng cho từng service?

> [!abstract] TL;DR
> Muốn mỗi service chỉ dùng topic của mình thì cần **tài khoản riêng** và **danh sách quyền**. Hai nửa này đang giao cho hai người. Đã chốt **A** ngày 30/12: Luong Chi Bach làm cả hai trong đợt nợ này.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/00-index|Decision QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-kafka-overview|QA-01 Vụ Kafka]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-03-cp-permission-list|QA-03 PQ-3003]]

**Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude · **Trạng thái:** PQ-3001 đã chốt A ngày 30/12.

## 1. PQ-3001 hỏi gì?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-02-1-two-halves.excalidraw.png]]

*Chìa khóa và ổ khóa đang thuộc hai nợ khác nhau. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-02-1-two-halves.excalidraw|mở bản Excalidraw]]*

- **Nửa 1, [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/08-technical-debt|TD-M2-I1-07]]:** tạo `pp-account`, `pp-catalogue`, `pp-search`, `pp-booking`, `pp-rating`, `pp-event`, `pp-pms` thay cho `pp`. Nằm trong I01-TD, issue [#311](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/311), ban đầu giao Tran Nhat Minh, từ 30/12 chuyển sang Luong Chi Bach.
- **Nửa 2, INF-TD-02:** bật kiểm quyền và cấp quyền. Issue [#322](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/322), giao Luong Chi Bach.

Issue #311 đã ghi rõ hai phần phải lên cùng lúc.

> [!question] PQ-3001 chỉ hỏi một câu
> Đợt này Luong Chi Bach có làm luôn nửa 1 thay Tran Nhat Minh không?

## 2. Làm một nửa có được không?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-02-2-quadrant-v2.excalidraw.png]]

*Hôm nay ở góc đỏ, cần tới góc xanh. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-02-2-quadrant-v2.excalidraw|mở bản Excalidraw]]*

## 3. Spec M1 đã trả lời tới đâu?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-02-4-spec-answers.excalidraw.png]]

*C bị loại, chỉ còn chọn A hay B. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-02-4-spec-answers.excalidraw|mở bản Excalidraw]]*

| Nguồn | Nói gì |
|---|---|
| Contract với CP, `00-conventions.md` §3 | Mỗi service kết nối bằng tài khoản riêng; ACL chỉ cho ghi topic mình tạo, đọc topic mình dùng |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history\|K75, đóng PQ-53 phần quota]] (28/11) | CP đồng ý mỗi service một tài khoản; tổng của PP tối đa 5 MiB mỗi giây. Bản K75 trong sổ quyết định của CP ghi rõ đã loại cách cả PP dùng chung một user |
| Code CP trên `main` (29/12) | CP đã làm xong phần mình: 6 service, 6 tài khoản |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06 §8]] | Bảng quyền từng service, mặc định từ chối |
| Phân công | Spec không ghi ai làm. Board đang giao nửa 1 cho Tran Nhat Minh |

D06 §8 từng để ngỏ việc dùng một tài khoản PP nếu CP chọn vậy. CP đã chọn mỗi service một tài khoản (K75), nên lối đó không còn.

## 4. So sánh các phương án

| | A. Một người làm cả hai | B. Mỗi người một nửa | C. Chỉ kiểm quyền |
|---|---|---|---|
| 7 service của PP tách nhau | Có | Có | Không |
| PP, CP, PMS tách nhau | Có | Có | Có |
| Đúng contract và D06 | Đúng | Đúng | **Trái**, nên bị loại |
| Số PR vào `pps-deploy` | 1 | 2, cùng sửa `compose.yaml` và `create-users.sh` | 1 |
| Phải chờ ai | Không | Chờ Tran Nhat Minh xong nửa 1 | Không |
| Nợ còn lại | Không | Không | TD-M2-I1-07 |

**Đề xuất A**, vì:

- Hai nửa sửa cùng một nhóm file trong `pps-deploy` và phải lên cùng lúc.
- Nửa 1 không phải sửa code service, chỉ đổi cấu hình ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-kafka-overview|QA-01 mục 6]]).
- Tới 30/12, trên GitHub chưa thấy nhánh hay PR nào cho nửa 1. Env pool và broker trên Máy 4 cũng chưa có tài khoản `pp-*` nào.

**C bị loại** vì trái contract đã thống nhất với CP. Nếu không kịp 01/01 thì dời hạn cả hai nửa, không làm C rồi coi là xong.

## 5. Làm theo A

1. Luong Chi Bach báo Tran Nhat Minh. Có thể dùng câu này:

> Minh ơi, mình đang làm phân quyền Kafka (INF-TD-02) nên nhận luôn việc tách tài khoản `pp` dùng chung thành 7 tài khoản riêng (TD-M2-I1-07), vì hai việc sửa cùng mấy file. Nếu bạn đã làm dở phần này thì gửi mình nhé. Các nợ khác của I01-TD bạn vẫn giữ.

2. ✅ Claude đã chuyển TD-M2-I1-07 sang Luong Chi Bach trong sổ nợ và tracker ngày 30/12. TD-M2-I1-02, 09, 10 vẫn của Tran Nhat Minh.
3. Claude viết phần `pps-deploy` ở bước S4, theo [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/01-config-and-secrets|Cấu hình và secret]].
4. Luong Chi Bach tạo mật khẩu và chạy trên Máy 4 ở bước S6.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/04-pending-questions/01-open-questions|Câu hỏi mở của PLAN-M2-30]]
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design|Design của PLAN-M2-30]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/08-technical-debt|TD-M2-I1-07]]
