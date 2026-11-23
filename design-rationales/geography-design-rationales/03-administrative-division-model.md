---
tags: [design-rationale, geography, data-model, design-pattern, sharding, milestone-1, pps]
aliases: [Administrative Division Model, Mô hình địa lý, City Model]
status: proposed
created: 2026-11-24
updated: 2026-11-24
---
# 🗺️ Mô hình địa lý cho Việt Nam + Thái Lan

> [!abstract] Tóm tắt
> Cách đưa quyết định [[design-rationales/geography-design-rationales/01-country-selection-rationale|G1 → G8]] vào thiết kế: ánh xạ cấp hành chính VN/TH vào một mô hình chung (Country → City cấp 1 → cấp dưới), danh sách 12 `cityCode` đề xuất, Strategy + Registry theo quốc gia để kiểm tra địa chỉ, và quy tắc chọn shard cho branch và tài khoản. Trạng thái: **đề xuất**, đầu vào cho D04, D05 của PLAN-M1-02.

**Điều hướng:** [[design-rationales/geography-design-rationales/00-index|🏠 Geography Rationales]] · ← Prev [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Ánh xạ cấp hành chính]] |
| 2 | [[#2. Mô hình dữ liệu đề xuất]] |
| 3 | [[#3. Danh sách city đề xuất]] |
| 4 | [[#4. Design pattern theo quốc gia]] |
| 5 | [[#5. Quy tắc chọn shard]] |
| 6 | [[#6. Đầu vào cho PLAN-M1-02]] |

## 1. Ánh xạ cấp hành chính

| Cấp trong mô hình | Việt Nam (từ 01/07/2025) | Thái Lan | Dùng trong PP |
|---|---|---|---|
| Country | `VN` | `TH` | Tiền tố `cityCode`, khóa shard |
| **City (cấp 1)** | Tỉnh / thành phố trực thuộc TW (34) | Changwat / Bangkok (77) | `cityCode`: search, sự kiện, top 2 provider |
| Subdivision cấp 2 | Xã / phường / đặc khu (3.321) | Amphoe / khet (928) | Một phần địa chỉ branch |
| Subdivision cấp 3 | Không có | Tambon / khwaeng (7.436) | Một phần địa chỉ branch, chỉ TH |
| Địa chỉ chi tiết | Số nhà, đường | Số nhà, soi, thanon | `addressLine` |
| Mã bưu chính | 5 chữ số | 5 chữ số | `postalCode`, kiểm tra theo policy |
| Múi giờ | `Asia/Ho_Chi_Minh` (UTC+7) | `Asia/Bangkok` (UTC+7) | `CityRef.timeZone` |

```mermaid
flowchart TB
    C["Country<br/>VN / TH"] --> L1["City - cấp 1<br/>cityCode chung"]
    L1 --> VN2["VN: xã / phường / đặc khu"]
    L1 --> TH2["TH: amphoe / khet"]
    TH2 --> TH3["TH: tambon / khwaeng"]
    style L1 fill:#1F618D,stroke:#154360,color:#ffffff
    style VN2 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style TH2 fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style TH3 fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
```

Mọi luồng nghiệp vụ (search, sự kiện, shard, cache city) chỉ dùng **Country** và **City cấp 1** - phần giống nhau của hai nước. Phần khác nhau (cấp 2, cấp 3) chỉ nằm trong địa chỉ hiển thị và kiểm tra form.

## 2. Mô hình dữ liệu đề xuất

| Entity / Value object | Service | Trường | Ghi chú |
|---|---|---|---|
| `Country` (tham chiếu) | Catalogue | `countryCode` (ISO alpha-2), `name`, `shardId`, `addressLevels` (VN = 1, TH = 2) | Dữ liệu cấu hình, không sửa qua UI |
| `City` (tham chiếu) | Catalogue | `cityCode`, `name`, `localName`, `countryCode`, `timeZone`, `adminUnitName` | Nguồn của `CityRef` trong contract; cache trong bộ nhớ 24 h (Rationale API contract D13) |
| `BranchAddress` (value object trong `Branch`) | Catalogue | `countryCode`, `cityCode`, `subdivisionName`, `subdivisionLevel2Name` (null với VN), `addressLine`, `postalCode` | `countryCode` phải bằng tiền tố của `cityCode` |
| `country_shard_map` | Account | `countryCode` → `shardId` | Mọi nước trong danh sách cư trú; xem §5 |

`subdivisionName` lưu dạng chuỗi chứ không lưu danh mục 3.321 xã VN và 7.436 tambon TH: requirement không search theo cấp dưới tỉnh, và lưu danh mục đầy đủ sẽ phải cập nhật mỗi khi một nước sắp xếp lại đơn vị hành chính (như VN năm 2025).

## 3. Danh sách city đề xuất

`XXX` lấy mã IATA khi có (quyết định G4). Mã có dấu `*` là mã team tự đặt.

| `cityCode` | Tên hiển thị | Đơn vị cấp 1 | Điểm đến tiêu biểu | Lý do chọn |
|---|---|---|---|---|
| `VN-HAN` | Hanoi | Thành phố Hà Nội | Phố cổ | Thủ đô |
| `VN-SGN` | Ho Chi Minh City | Thành phố Hồ Chí Minh (đã gộp Bình Dương, Bà Rịa - Vũng Tàu) | Quận 1 cũ, Vũng Tàu | Đã có trong contract; ví dụ "Sài Gòn" của CP-SEARCH-S01 |
| `VN-DAD` | Da Nang | Thành phố Đà Nẵng (đã gộp Quảng Nam) | Biển Mỹ Khê, Hội An | Điểm biển lớn |
| `VN-HUI` | Hue | Thành phố Huế | Kinh thành Huế | Thành phố trực thuộc TW, không bị sáp nhập |
| `VN-DLI` | Da Lat (Lam Dong) | Tỉnh Lâm Đồng | Đà Lạt | Cho thấy điểm đến là phường nhưng city là tỉnh |
| `VN-PTO`* | Phu Tho | Tỉnh Phú Thọ | Đền Hùng, Việt Trì | Ví dụ sự kiện Lễ hội Đền Hùng trong CP SRS 2.7 |
| `TH-BKK` | Bangkok | Krung Thep Maha Nakhon (khu đặc biệt) | Trung tâm Bangkok | Thủ đô, ngang tỉnh như Hà Nội |
| `TH-CNX` | Chiang Mai | Changwat Chiang Mai | Phố cổ Chiang Mai | Điểm đến miền Bắc |
| `TH-HKT` | Phuket | Changwat Phuket | Patong | Điểm biển lớn, tỉnh = đảo |
| `TH-KBV` | Krabi | Changwat Krabi | Ao Nang | Điểm biển |
| `TH-URT` | Surat Thani (Koh Samui) | Changwat Surat Thani | Koh Samui | Tương tự Lâm Đồng: điểm đến nằm trong tỉnh |
| `TH-CBI`* | Chon Buri (Pattaya) | Changwat Chon Buri | Pattaya | Pattaya là thành phố đặc biệt nhưng vẫn thuộc tỉnh |

- Danh sách cần chốt với CP ở S1-14; đây là bản đề xuất.
- `name` trong `CityRef` viết không dấu tiếng Anh như ví dụ contract (`"Ho Chi Minh City"`); `localName` giữ tên tiếng Việt / tiếng Thái để hiển thị.

Ví dụ `CityRef` cho Thái Lan, cùng dạng với ví dụ đã có:

```json
{ "cityCode": "TH-BKK", "name": "Bangkok", "countryCode": "TH", "timeZone": "Asia/Bangkok" }
```

## 4. Design pattern theo quốc gia

Mục tiêu người dùng đặt ra: chọn nước giống nhau để **design pattern gọn**. Với VN + TH, chỉ cần **một** Strategy với hai implementation nhỏ.

| Pattern | Dùng ở đâu | Vai trò |
|---|---|---|
| **Strategy** | `CountryAddressPolicy` | Mỗi nước một class: số cấp dưới tỉnh, nhãn từng cấp, regex mã bưu chính, cách ghép địa chỉ hiển thị |
| **Registry** (có thể kèm Factory) | `CountryPolicyRegistry` | Trả policy theo `countryCode`; nước không có trong registry bị từ chối (PP-ROOM-S01: ngoài sub-region) |
| **Value Object** | `BranchAddress` | Bất biến, tự kiểm tra `countryCode` khớp tiền tố `cityCode` |
| **Strategy** (phía shard) | `ShardResolver` | `BranchShardResolver` theo country của branch; `AccountShardResolver` đọc `country_shard_map` |

```mermaid
classDiagram
    class CountryAddressPolicy {
        <<interface>>
        +countryCode() String
        +subdivisionLevels() int
        +labels() List~String~
        +validate(BranchAddress) ValidationResult
        +format(BranchAddress) String
    }
    class VietnamAddressPolicy {
        +subdivisionLevels() 1
    }
    class ThailandAddressPolicy {
        +subdivisionLevels() 2
    }
    class CountryPolicyRegistry {
        +policyFor(countryCode) CountryAddressPolicy
    }
    class BranchAddress {
        countryCode
        cityCode
        subdivisionName
        subdivisionLevel2Name
        addressLine
        postalCode
    }
    CountryAddressPolicy <|.. VietnamAddressPolicy
    CountryAddressPolicy <|.. ThailandAddressPolicy
    CountryPolicyRegistry o-- CountryAddressPolicy
    CountryAddressPolicy ..> BranchAddress
```

| Khác biệt | `VietnamAddressPolicy` | `ThailandAddressPolicy` |
|---|---|---|
| Số cấp dưới tỉnh | 1 (`subdivisionLevel2Name` phải null) | 2 (bắt buộc cả hai) |
| Nhãn cấp | "Xã / Phường / Đặc khu" | "Amphoe / Khet", "Tambon / Khwaeng" |
| Mã bưu chính | `^\d{5}$` | `^\d{5}$` |
| Thứ tự hiển thị | Số nhà, đường, xã/phường, tỉnh/thành | Số nhà, soi/thanon, tambon, amphoe, changwat, mã bưu chính |

Frontend dùng cùng policy (bản TypeScript) để đổi số ô nhập theo quốc gia; backend kiểm tra lại (validate ở cả FE và BE). Thêm Campuchia sau này = thêm `CambodiaAddressPolicy` + dòng `Country`, `City`, `country_shard_map`, và thêm trường `subdivisionLevel3Name` (KH có 3 cấp dưới tỉnh, xem [[design-rationales/geography-design-rationales/02-southeast-asia-administrative-division-research#6. Nước thứ ba (đã cân nhắc, không chọn)|Research §6]]); không sửa service khác.

## 5. Quy tắc chọn shard

| Dữ liệu | Khóa shard | Quy tắc | Requirement |
|---|---|---|---|
| Branch, listing (Catalogue), search document (Search), booking (Booking) | `countryCode` của branch | `VN` → `vn`, `TH` → `th`; với request chỉ có `cityCode` thì lấy 2 ký tự đầu | PP-SEARCH-U01, BE-M07, contract D2 |
| Tài khoản provider (Account) | `countryOfResidence` | Tra `country_shard_map`: `VN` → `vn`, `TH` → `th`, nước khác → shard cố định ghi trong bảng | PP-REG-U03, PP-LOGIN-U03, PP-PROFILE-U02 |

Với nước ngoài sub-region, đề xuất ánh xạ cố định theo bảng (ví dụ Lào, Campuchia, Myanmar → `th`; Malaysia, Singapore, Indonesia, Philippines, Brunei, Timor-Leste và các nước ngoài SEA → `vn`), không dùng hàm băm. Lý do: bảng dễ giải thích khi demo PP-PROFILE-U02 (đổi cư trú từ VN sang TH thì chuyển shard; đổi từ VN sang Singapore thì không chuyển vì cùng shard `vn`), và CP cũng dùng bảng gom nước vào số shard cố định (CP decision B8). Cách chia cụ thể chốt cùng CP ở D05.

```mermaid
flowchart LR
    R["countryOfResidence"] --> M{"country_shard_map"}
    M -- "VN, nhóm A" --> V["shard vn"]
    M -- "TH, nhóm B" --> T["shard th"]
    B["cityCode của branch"] --> P["2 ký tự đầu"]
    P -- "VN" --> V
    P -- "TH" --> T
    style V fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style T fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
```

## 6. Đầu vào cho PLAN-M1-02

| Design | Đầu vào từ note này |
|---|---|
| D04 Data model | `Country`, `City`, `BranchAddress`, `country_shard_map` (§2) |
| D05 Storage | 2 shard `vn`, `th` cho Catalogue, Search, Booking; Account theo bảng ánh xạ (§5) |
| D11 / D12 | `CountryAddressPolicy` ở Catalogue (BE) và form branch (FE) (§4) |
| D14 | Luồng tạo branch kiểm tra policy, luồng đổi cư trú chuyển shard (§5) |

## 🔗 Liên kết kiến thức
- [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]]
- [[design-rationales/geography-design-rationales/02-southeast-asia-administrative-division-research|SEA Administrative Division Research]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Service Decomposition]]
- [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side Rationale]]
