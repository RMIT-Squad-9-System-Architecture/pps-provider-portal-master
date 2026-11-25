---
id: PLAN-M1-02
design: D06
tags: [moc, planning, milestone-1, design-walkthrough, kafka, pps]
aliases: [PLAN-M1-02 D06, Messaging & Integration (Kafka)]
---
# D06 - Messaging & Integration (Kafka) - Mục lục

> [!abstract] Phạm vi
> Danh mục topic Kafka, cặp kênh request/response, correlation, resend, và các trao đổi với Customer Portal và PMS dùng chung.
>
> **Requirement:** BE-U02, BE-U09, INT-U01 → INT-U03, PP SRS §3 · **Đầu ra cuối:** `technical-documents/external-systems/`, API/PMS contract

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|Messaging & Integration Walkthrough]] | Danh mục CP/PP/PMS, retry, lỗi, phục hồi, ACL và traceability |
| ↗ | [[technical-documents/external-systems/01-pp-kafka-message-catalog\|Catalog Kafka PP]] | JSON mẫu cho các topic PP và DLT |
| ↗ | [[design-rationales/integration-design-rationales/03-messaging-integration-rationale\|Rationale D06]] | Lựa chọn và trade-off, trạng thái proposed |
| ↗ | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-05-d06-messaging-integration/00-index\|HO-M1-05]] | Bàn giao tuyến tính và bản nháp PR #3 |

## 📥 Đầu vào đã chốt

| PQ | Nội dung | Trạng thái |
|---|---|---|
| PQ-32 | Topic `pms.*`, broker, correlation, gửi lại ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale#4. Topic đề xuất\|Rationale PMS §4]]) | 🟡 PP đề xuất, chờ CP + Squad 10 |
| PQ-33 | CP trả lời PMS về rating; PP không gửi kèm rating | 🟡 PP đề xuất, chờ CP + Squad 10 |
| D05 | Outbox/inbox, shard routing và `parked_event` ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#6. Outbox và inbox\|D05 §6]]) | 📝 PQ-48; đối chiếu D06 §3–6 theo PQ-52 |
| D06 | Q0–Q5 là đầu vào plan đã duyệt; giao thức, schema, ACL và phục hồi ở walkthrough/catalog | 🟡 Có nội dung review; xem PQ-52–55 trong sổ PQ |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
