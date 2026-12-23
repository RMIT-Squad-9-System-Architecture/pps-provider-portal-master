---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-23
---
# 🛠️ PLAN-M2-13 - I03 Triển khai

> [!abstract] TL;DR
> Backend xong cả Catalogue (S5-28 → S5-33, S5-38) và Search (S5-34 → S5-37). Mỗi PR service đi sau PR `pps-deploy` tương ứng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/00-index|PLAN-M2-13]]

## Việc theo lớp BE / FE / infra

| Lớp | Xong | Còn |
|---|---|---|
| BE Catalogue | S5-28, S5-29, S5-30, S5-31, S5-32, S5-33, seed | Đổi thứ tự ảnh (TD-I03-10) |
| BE Search | S5-34, S5-35, S5-36, S5-37 | Kiểm với CP thật; `ANY` ở Sprint 6 |
| FE | Nhãn USD, đường dẫn, loại giường, 12 thành phố | Bỏ mock sau khi I01 lên server; 3 câu dịch lỗi |
| Infra | Biến database, topic của I03 đến I06 (22 dòng trong `topics.txt`, chung PR #26) | Chạy trên server |

## Branch và PR

| Repo | Nhánh | PR |
|---|---|---|
| `pps-deploy` | `feature/hai/s5-38-catalogue-shards-topics` | [#26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26) |
| `pps-catalogue-service` | `feature/hai/s5-28-branches-rooms-seed` | [#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4) |
| `pps-search-service` | `feature/hai/s5-34-search` | [#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5) |
| `pps-provider-client` | `fix/hai/s5-29-price-usd` | [#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/9) |

Mỗi repo một PR. S5-28 → S5-33 và gói giảm giá của I04 đi chung PR #4.

> [!warning] Đụng PR S5-09
> Catalogue #5 của I01 xóa `SecurityConfig`, còn #4 có sửa file này. Merge #5 trước, rồi chuyển #4 sang dùng `pps-security-lib` và bỏ `PartnerSecurityConfig`, `DevTokenSecurityConfig`.

## Thứ tự làm và phụ thuộc

```mermaid
flowchart LR
    A["S5-28, S5-29<br/>PR #4"] --> B["S5-30, S5-31, S5-33<br/>PR #4"] --> C["S5-32 ảnh"]
    BK["I05 inventory"] --> B
    A --> S["S5-34 read model"]
    BK --> S
    RT["I06 rating"] --> S
    PR["I01 ProviderChanged"] --> S
    S --> Q["S5-35, S5-37"]
    style A fill:#1F618D,stroke:#154360,color:#ffffff
    style S fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

Cần từ I01: route (S5-07), security filter (S5-09), partner key (S5-11), tài khoản mẫu giữ đúng `providerId` của mock (S5-25). Chưa có thì dùng token giả ở local.

## Bản đồ code

`pps-catalogue-service`, gói `com.roomscanner.pps.catalogue`:

| File | Làm gì |
|---|---|
| `controller/BranchController`, `RoomController`, `LocationController` | Nhận request, đổi sang dữ liệu trả về |
| `controller/CurrentProvider` | Lấy `providerId` từ token |
| `controller/ApiExceptionHandler` | Đổi mọi lỗi thành một mẫu; CP nhận mẫu của contract |
| `domain/Branch`, `RoomListing`, `Texts` | Luật kiểm dữ liệu |
| `service/BranchService`, `RoomListingService`, `LocationService` | Nghiệp vụ, transaction |
| `service/CatalogueEvents` | Tạo nội dung event, ghi vào outbox |
| `service/OutboxRelay` | Mỗi giây gửi outbox lên Kafka |
| `service/InventoryListener` | Nhận số phòng đã đặt từ Booking |
| `service/CatalogueSeeder` | Dữ liệu mẫu |
| `repository/ShardRegistry` | Mở kết nối, chạy Flyway cho `catalogue_vn`, `catalogue_th` |
| `repository/*Repository` | SQL, dùng `JdbcClient` với shard chỉ định rõ |
| `config/PartnerSecurityConfig` | Kiểm `X-Gateway-Auth` cho route của CP |
| `config/DevTokenSecurityConfig` | Token giả ở laptop, xóa khi có S5-09 |

`pps-search-service`, gói `com.roomscanner.pps.search`:

| File | Làm gì |
|---|---|
| `service/ProjectionListener` | Nhận event, lưu bản sao |
| `service/RoomIndexer`, `RoomIndex` | Ghi và dựng lại index Elasticsearch |
| `service/CpRequestListener` | Nhận request của CP, gửi trả lời |
| `service/SearchService` | Kiểm bộ lọc, chọn shard, phân trang |
| `service/SearchView` | Tạo đúng các trường của contract |
| `repository/SearchRepository` | SQL tìm phòng, tính số trống |
| `domain/Texts` | Chuẩn hóa tên Việt, Thái để so (D05 §7.1) |

**Vì sao dùng `JdbcClient` thay cho JPA:** mỗi câu SQL phải nói rõ chạy ở database nào. JPA cần thêm lớp định tuyến ngầm, dễ ghi nhầm nước mà khó thấy. C4 của Catalogue cũng ghi JDBC.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
