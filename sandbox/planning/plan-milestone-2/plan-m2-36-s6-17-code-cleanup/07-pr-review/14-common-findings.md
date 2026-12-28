---
id: PLAN-M2-36
tags: [architecture, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-28
---
# 🧩 S6-17 - Comment chung và phương án

> [!abstract] TL;DR
> 4 vấn đề nằm ở nhiều repo, không có 🔴. **C-01 và C-03 đã sửa ngày 28/12** trên các PR đợt 2. Còn chờ chọn: C-02 (đề xuất ghi nợ kỹ thuật) và C-04 (sửa mô tả PR).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/13-pps-pms-integration-service-pr-6|pps-pms-integration-service-pr-6]]

## 1. Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| C-01 | `FencedSender.java:85` ở Booking, Catalogue, Rating | K7, K8 | 🟡 | Kafka báo `InvalidTxnStateException` thì `FencedSender` không gửi lại ngay. Test `twoSendersWithTheSameIdTakeTurns` của Booking đã đỏ một lần vì lỗi này (28/12), chạy lại thì xanh. Trên server tin không mất, vì outbox gửi lại sau | Phương án 1B | Chưa đăng | Đã sửa (28/12), chờ reviewer |
| C-02 | `FencedSender`, `KafkaSender`, `KafkaSendException`, `MessageQuarantine`, `Envelope` | K6 | 🟡 | Giống hệt nhau ở 2 tới 4 repo. Sửa C-01 là phải sửa ba nơi | Phương án 2B | Chưa đăng | Nháp |
| C-03 | Cả 5 repo ở đợt 2 | K2, K8 | 🟡 | Chưa có gì tự chặn khi có người viết lệch tầng lại. Luật chỉ nằm trong `package-info` và note 04 | Phương án 3A | Chưa đăng | Đã sửa (28/12), chờ reviewer |
| C-04 | Mô tả của 11 PR | K10 | ⚪ | Thiếu requirement ID mà K10.5 yêu cầu | Thêm `BE-S02` và `BE-U01`. Không dùng `Closes #310` ở từng PR, vì issue sẽ đóng khi mới merge PR đầu | Chưa đăng | Nháp |

C-01 và C-02 có từ trước, không do 11 PR này gây ra.

## 2. Phương án

### Phương án cho C-01: `FencedSender`

| | Cách làm | Được | Mất |
|---|---|---|---|
| 1A | Giữ nguyên, CI đỏ thì chạy lại | Không tốn công | CI đỏ ngẫu nhiên, có thể chặn một lần deploy |
| **1B, đề xuất** | Coi `InvalidTxnStateException` như trường hợp bị producer khác chiếm: mở producer mới, đọc lại dữ liệu, gửi lại **một** lần | Hết lỗi ngẫu nhiên này. Đọc lại dữ liệu trước khi gửi nên không gửi bản cũ | Một PR nhỏ cho mỗi repo trong ba repo. Phải xem lại D06 §6.2 khi làm |

### Phương án cho C-02: code Kafka chép nhiều nơi

| | Cách làm | Được | Mất |
|---|---|---|---|
| 2A | Làm thư viện chung như `pps-security-lib` ngay trong Sprint 6 | Sửa một nơi | Thêm repo, thêm bước phát hành; đổi thư viện là phải deploy lại nhiều service |
| **2B, đề xuất** | Giữ bản chép, ghi nợ kỹ thuật. Làm thư viện khi phải sửa chung lần thứ hai | Không thêm rủi ro lúc này; mỗi service vẫn deploy riêng | Sửa C-01 phải làm ba lần |

### Phương án cho C-03: giữ đúng tầng về sau

| | Cách làm | Được | Mất |
|---|---|---|---|
| **3A, đề xuất** | Mỗi repo một test ArchUnit kiểm ba luật: điểm vào không gọi `repository`, `messaging` không gọi `service`, `domain` không phụ thuộc thư mục khác | CI tự báo đỏ khi viết lệch; là bằng chứng tốt khi vấn đáp | Thêm một thư viện chỉ dùng cho test |
| 3B | Dựa vào người review | Không tốn công | Đợt này đã phát hiện 5 chỗ lệch mà các lần review trước không thấy |

### Phương án merge 11 PR

Các repo chỉ cho merge kiểu merge commit, nên khi PR đợt 2 vào `main` thì GitHub tự đánh dấu PR đợt 1 bên dưới là đã merge.

| | Cách làm | Số lần deploy | Được | Mất |
|---|---|---|---|---|
| M-A | Merge đủ từng PR: đợt 1, PayPal, đợt 2 | 12 | Quay lại từng bước nhỏ | Deploy gần gấp đôi để đưa lên cùng một hành vi |
| **M-B, đề xuất** | Event Notification, Rating, Search, Catalogue: merge thẳng PR đợt 2. Booking: #8, rồi #7, rồi #9. PMS Integration: #6 | 8 | Ít deploy hơn. PayPal vẫn đứng riêng, quay lại riêng được | Reviewer phải duyệt cả hai PR của mỗi service trước khi merge |

```mermaid
flowchart TB
    A["Event Notification#8"] --> B["Rating#9"] --> C["Search#8"] --> D["Catalogue#8"] --> E["Booking#8"]
    E --> K["deploy#30 và 2 key PayPal"] --> F["Booking#7 PayPal"] --> G["Booking#9"]
    H["PMS Integration#6<br/>lúc nào cũng được"]
    style F fill:#6C3483,stroke:#4A235A,color:#ffffff
    style H fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 3. Đã sửa ngày 28/12

| Mã | Đã làm | Khớp spec |
|---|---|---|
| C-01 | `FencedSender` coi `InvalidTxnStateException` như bị producer khác chiếm: mở producer mới, đọc lại dữ liệu, gửi lại đúng một lần. Lần hai vẫn lỗi thì để outbox gửi lại. Thêm `FencedSenderTests` (3 test) ở Booking, Catalogue, Rating | D06 §6.2: producer mới phải fence xong rồi mới đọc lại dữ liệu và gửi; chỉ đánh dấu xong khi Kafka đã commit |
| C-03 | Thêm `LayerRulesTests` (4 luật) ở 5 repo, thư viện ArchUnit 1.5.1 chỉ dùng cho test | L1; ngoại lệ Outbox Relay đọc `repository` ở C4 04 §7; D10, D20 |

Bốn luật: điểm vào không dùng `repository`; tầng dưới không dùng ngược điểm vào; `messaging`, `client`, `repository`, `indexing`, `imaging` không dùng `service`; `domain` không phụ thuộc thư mục khác của service.

Đã thử ngược: chạy cùng test trên code trước khi sửa L1 thì Booking, Rating và Search đều báo đỏ, đúng chỗ lệch đã tìm ra bằng tay.

**Còn lại:** PMS Integration chưa có test này vì chưa có code nghiệp vụ; thêm khi viết component đầu tiên. Lỗi Kafka gốc xảy ra ngẫu nhiên nên chưa tái hiện được với Kafka thật, chỉ kiểm bằng producer giả.

## 4. Đã đối chiếu với spec

Code còn thiếu hai việc của design. Cả hai đã có người theo dõi, không thuộc S6-17.

| Thiếu | Design | Theo dõi ở |
|---|---|---|
| Booking chưa chuyển tiền cho provider ngày nhận phòng | D10, SM-09 T2 | S6-10, TD-I05-02 |
| Catalogue chưa có job dọn dòng thừa ở `room_directory`, `branch_directory` | D20 §3, D05 §5.4 | TD-I03-02 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/04-module-architecture|Module architecture]]
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
