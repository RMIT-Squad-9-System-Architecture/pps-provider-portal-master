---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🔀 PLAN-M2-13 - I03 Luồng end-to-end

> [!abstract] TL;DR
> Mỗi thay đổi ghi dữ liệu và event trong cùng một transaction của shard. Một relay gửi event lên Kafka sau đó, nên Kafka sập không làm mất event.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/00-index|03-design]]

## Luồng màn

```mermaid
flowchart LR
    L["Properties<br/>bảng phòng"] -->|"+ Chi nhánh mới"| B["POST /branches"]
    L -->|"+ Phòng mới"| R["POST /rooms"] --> I["POST images<br/>từng ảnh, S5-32"] --> D["Room detail"]
    L -->|"mở phòng"| D
    D --> E["PUT chi tiết,<br/>tiện nghi"]
    D --> A["POST archive"]
    style D fill:#1F618D,stroke:#154360,color:#ffffff
```

## Sequence FE → Gateway → service → DB/Redis/Kafka → CP/PMS

Tạo phòng; tạo, sửa chi nhánh và các thay đổi khác đi cùng một kiểu.

```mermaid
sequenceDiagram
    participant W as Web
    participant G as Gateway
    participant C as Catalogue
    participant GL as catalogue_global
    participant S as catalogue_vn hoặc th
    participant K as Kafka
    W->>G: POST /api/v1/rooms
    G->>C: chuyển tiếp, giữ nguyên đường dẫn
    C->>S: chi nhánh có thuộc provider này không
    C->>GL: ghi room_directory (phòng nằm ở shard nào)
    C->>S: một transaction: room_listing + outbox_message
    C-->>W: 201, thông tin phòng
    C->>S: relay đọc outbox mỗi giây, rồi đọc lại phòng
    C->>K: pp.catalogue.listing-changed, bản mới nhất
    K-->>C: broker đã nhận
    C->>S: ghi mốc phiên bản, đánh dấu PUBLISHED
```

Vì sao relay đọc lại phòng: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/06-outbox-relay|Outbox relay]].

**Số phòng trống và lưu trữ.** Booking (I05) gửi `pp.booking.inventory-changed`. Catalogue lưu hai số cho mỗi phòng: số booking đang hoạt động (lớn hơn 0 thì chặn lưu trữ) và số phòng bị đặt ở **đêm đông nhất** sắp tới. Số trống trên màn là số provider đặt trừ đi số thứ hai.

## Luồng Search (S5-34 → S5-37)

Search không hỏi service khác khi khách tìm phòng. Nó giữ sẵn một bản sao, dựng từ event.

```mermaid
flowchart LR
    E["5 topic pp.*<br/>provider, chi nhánh, phòng,<br/>số phòng đã đặt, rating"] --> P["PostgreSQL<br/>search_vn, search_th"]
    P --> Q["index_outbox"] --> I["Elasticsearch<br/>pp-rooms-vn, pp-rooms-th"]
    CP["CP: rs.search.*.request"] --> S["SearchService"]
    P --> S --> R["rs.search.*.response"]
    style P fill:#1F618D,stroke:#154360,color:#ffffff
    style I fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

1. **Nhận event.** Mỗi shard một consumer group. Event có `sourceVersion` không lớn hơn bản đang lưu thì bỏ, nên gửi trùng hoặc đến trễ không làm sai. Provider và rating vào cả hai shard; chi nhánh, phòng, tồn kho chỉ vào shard của nước đó. Phòng đến trước chi nhánh vẫn được lưu, và hiện ra khi đủ thông tin.
2. **Dựng index.** Phòng đổi thì ghi một dòng `index_outbox` trong cùng transaction. Mỗi giây một job đọc lại PostgreSQL rồi ghi Elasticsearch kèm phiên bản. Mất index thì job tự dựng lại từ PostgreSQL. Lệnh dựng lại bằng tay: chạy service với `--rebuild-index`.
3. **Trả lời CP.** `cityCode` cho biết ngay shard. Chỉ có `providerId` hoặc `roomId` thì tra `search_global`. `ALL` chỉ dùng PostgreSQL, nên Elasticsearch sập thì CP vẫn tìm được.

**Phòng được hiện khi:** phòng, chi nhánh, provider đều `ACTIVE`; có ít nhất 1 ảnh (R16); và đêm đông nhất của kỳ ở còn đủ số phòng khách cần.

Elasticsearch trong Sprint 5 mới được ghi, chưa được đọc. Tìm `ANY` đọc nó ở Sprint 6 (M2-06.4).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough|D20 Catalogue]]
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/01-flows|I05 Luồng]]
