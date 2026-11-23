---
tags: [design-rationale, geography, research, southeast-asia, administrative-division, milestone-1, pps]
aliases: [SEA Administrative Division Research, Nghiên cứu phân cấp hành chính Đông Nam Á]
status: proposed
created: 2026-11-24
---
# 🔎 Phân cấp hành chính Đông Nam Á - Nghiên cứu cho S1-02

> [!abstract] Tóm tắt
> So sánh phân cấp hành chính của 11 nước thuộc sub-region **South-eastern Asia** (UN M49, mã 035) để tìm cặp nước có cấu trúc giống nhau nhất. Nhóm **Việt Nam, Thái Lan, Campuchia, Lào** giống nhau nhất: nhà nước đơn nhất, cấp 1 là tỉnh với thủ đô ngang cấp tỉnh, cùng múi giờ UTC+7. Trong nhóm này, **Thái Lan** cho điểm cao nhất khi ghép với Việt Nam. Phương án thêm nước thứ ba (Campuchia) đã được phân tích ở §6 nhưng người dùng chốt giữ **2 nước** (2026-11-24).

**Điều hướng:** [[design-rationales/geography-design-rationales/00-index|🏠 Geography Rationales]] · Next → [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Ràng buộc từ requirement]] |
| 2 | [[#2. Vì sao chọn sub-region Đông Nam Á]] |
| 3 | [[#3. Phân cấp hành chính 11 nước]] |
| 4 | [[#4. Tiêu chí "tương đồng" cho thiết kế]] |
| 5 | [[#5. Chấm điểm các cặp ứng viên]] |
| 6 | [[#6. Nước thứ ba (đã cân nhắc, không chọn)]] |
| 7 | [[#7. Kết luận nghiên cứu]] |
| 8 | [[#8. Nguồn trích dẫn]] |

## 1. Ràng buộc từ requirement

| # | Ràng buộc | Nguồn |
|---|---|---|
| R1 | Squad chọn **ít nhất hai quốc gia** để cung cấp dịch vụ đặt phòng, trong **một sub-region** | Common Req. §1; PP SRS §1 |
| R2 | "Quốc gia" là **nơi chỗ ở tọa lạc**, không phải quốc gia cư trú hay mã số điện thoại | Forum D02 §1a |
| R3 | Sub-region chỉ để **giới hạn phạm vi** (hệ thống khu vực, không liên lục địa), giúp đơn giản hosting, UI và kiến trúc | Forum D02 §1a |
| R4 | Giảng viên **không giao** quốc gia; squad tự chọn hai nước (Canvas 19/11/2026) | [Group Formation Published](https://rmit.instructure.com/courses/181252/discussion_topics/3295762) [S10] |
| R5 | City và country của branch phải thuộc sub-region của squad | PP-ROOM-S01 |
| R6 | Squad đối tác PMS phục vụ **sub-region khác** | PP SRS §1; CP decision K27 |
| R7 | `cityCode` theo regex `^[A-Z]{2}-[A-Z]{3}$`, tiền tố là ISO 3166-1 alpha-2, dùng để định tuyến shard; mỗi city có `timeZone` IANA; mọi giá bằng `USD` | API contract `01-shared-types.md`, review R-04; [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale\|Rationale D2]] |

Hệ quả: tiền tệ không phải tiêu chí phân biệt (mọi giá là USD theo R7). Các tiêu chí còn lại tập trung vào **cấu trúc hành chính**, **múi giờ** và **dữ liệu**.

## 2. Vì sao chọn sub-region Đông Nam Á

| Lý do | Giải thích |
|---|---|
| Định nghĩa chuẩn | UN M49 định nghĩa rõ "South-eastern Asia" (mã 035) gồm 11 nước: Brunei, Campuchia, Indonesia, Lào, Malaysia, Myanmar, Philippines, Singapore, Thái Lan, Timor-Leste, Việt Nam [S1] → khi trình bày, phạm vi "sub-region" có căn cứ chính thức, không tự đặt |
| Bối cảnh team | Team học ở RMIT Hà Nội; dữ liệu tiếng Việt quen thuộc, dễ kiểm thử bằng địa chỉ thật |
| Khớp requirement | Ví dụ trong SRS dùng Việt Nam (tìm phòng ở Sài Gòn, CP-SEARCH-S01; Lễ hội Đền Hùng ở Phú Thọ, CP 2.7); giảng viên lấy ví dụ "Vietnam and Malaysia" (Forum D02 §1a); contract đã có ví dụ `VN-SGN` |
| Ít múi giờ | 4 nước lục địa (VN, TH, KH, LA) cùng UTC+7, không dùng giờ mùa hè → đúng tinh thần R3 |

> Lưu ý: UN ghi rõ nhóm vùng M49 chỉ phục vụ thống kê, không hàm ý quan hệ chính trị [S1]. Nhóm dùng nó chỉ làm định nghĩa phạm vi.

## 3. Phân cấp hành chính 11 nước

| Nước | ISO | Kiểu nhà nước | Cấp 1 | Cấp 2 | Cấp 3 | Múi giờ | Nguồn |
|---|---|---|---|---|---|---|---|
| **Việt Nam** | VN | Đơn nhất | **34**: 28 tỉnh + 6 thành phố trực thuộc TW | **3.321** xã / phường / đặc khu | Không (bỏ cấp huyện từ 01/07/2025) | UTC+7 | [S2] [S3] [S4] |
| **Thái Lan** | TH | Đơn nhất | **77**: 76 changwat + Bangkok (khu hành chính đặc biệt) | **928** amphoe / khet (gồm 50 khet của Bangkok) | **7.436** tambon / khwaeng | UTC+7 | [S5] [S6] |
| **Campuchia** | KH | Đơn nhất | **25**: 24 khaet + thủ đô Phnom Penh | srok / krong / khan | khum / sangkat, rồi phum (làng) | UTC+7 | [S7] [S8] |
| Lào | LA | Đơn nhất | 18: 17 khoueng + Thủ đô Viêng Chăn | muang (huyện) | ban (làng) | UTC+7 | [S7] [S8] |
| Malaysia | MY | **Liên bang** | 13 bang + 3 lãnh thổ liên bang | daerah (Sabah, Sarawak có thêm cấp division) | mukim | UTC+8 | [S7] |
| Indonesia | ID | Đơn nhất, phân quyền mạnh | 38 provinsi | kabupaten / kota | kecamatan, rồi desa / kelurahan | **3 múi** UTC+7/+8/+9 | [S7] |
| Philippines | PH | Đơn nhất | 17 vùng (chủ yếu để quản lý) + 82 tỉnh | thành phố / đô thị | barangay | UTC+8 | [S7] |
| Singapore | SG | Thành phố - quốc gia | Không có tỉnh (5 khu CDC) | - | - | UTC+8 | [S7] |
| Myanmar | MM | Liên bang (danh nghĩa) | 7 vùng + 7 bang + lãnh thổ liên bang Naypyidaw | district | township, rồi ward / village tract | UTC+6:30 | [S7] |
| Brunei | BN | Quân chủ | 4 daerah | mukim | kampung | UTC+8 | [S7] |
| Timor-Leste | TL | Đơn nhất | município + vùng đặc biệt Oecusse (số lượng vừa thay đổi) | posto administrativo | suco | UTC+9 | [S7] |

> [!warning] Số liệu cần ghi đúng thời điểm
> - **Việt Nam** vừa sắp xếp lại theo Nghị quyết 202/2025/QH15 (Quốc hội thông qua 12/06/2025, hiệu lực 01/07/2025): từ 63 xuống 34 đơn vị cấp tỉnh, bỏ toàn bộ 696 đơn vị cấp huyện [S2] [S3] [S4]. Tài liệu cũ hoặc thư viện dữ liệu cũ (63 tỉnh, 3 cấp) là **sai**.
> - **Thái Lan**: nhiều nguồn ghi "77 tỉnh" vì tính cả Bangkok; về pháp lý là 76 tỉnh + Bangkok [S6]. Số amphoe và tambon khác nhau theo nguồn; bảng dùng số của Esri 2024 lấy từ Department of Provincial Administration (DOPA) [S5]. Trang thống kê chính thức của DOPA [S6b] chưa truy cập được từ máy nhóm.
> - Số liệu Campuchia và Lào khác nhau theo năm điều tra; chỉ dùng cấu trúc, không dùng con số trong report.

## 4. Tiêu chí "tương đồng" cho thiết kế

"Tương đồng" ở đây nghĩa là **cùng một mô hình dữ liệu và cùng một luồng code** dùng được cho cả hai nước, chỉ khác ở vài điểm đóng gói được trong một Strategy (xem [[design-rationales/geography-design-rationales/03-administrative-division-model|note 03]]).

| # | Tiêu chí | Vì sao quan trọng với PP | Thang 5 điểm |
|---|---|---|---|
| T1 | Cùng kiểu nhà nước đơn nhất, cấp 1 là "tỉnh" và thủ đô ngang cấp tỉnh | Một bảng `City` cấp 1 dùng chung; không phải xử lý bang có hiến pháp riêng hay vùng tự trị | 5 = giống hệt, 1 = khác hẳn |
| T2 | Điểm du lịch khớp đơn vị cấp 1 | `cityCode` (khóa search, khóa sự kiện, tiền tố shard) map 1-1 với một đơn vị hành chính có thật | 5 = hầu hết điểm đến là đơn vị cấp 1 |
| T3 | Cùng múi giờ, không giờ mùa hè | Ngày nhận/trả phòng, mốc 60 ngày của Event Scheduler, cutoff hủy phòng dùng một quy tắc | 5 = cùng UTC+7 |
| T4 | Nguồn dữ liệu hành chính chính thức, ổn định | Seed danh sách city và kiểm thử địa chỉ có căn cứ | 5 = có văn bản/thống kê chính thức dễ lấy |
| T5 | Nguồn cung lưu trú và độ nhận biết | Demo search, top 2 provider theo city, sự kiện khu vực trông thật | 5 = thị trường du lịch lớn |
| T6 | Rủi ro bất ổn hoặc thay đổi lớn | Dữ liệu không đổi giữa M1 và M2; không chọn nơi có xung đột | 5 = ổn định |

## 5. Chấm điểm các cặp ứng viên

Việt Nam được giữ cố định (lý do ở §2). Bảng chấm **nước thứ hai** khi ghép với Việt Nam. Điểm là đánh giá định tính của nhóm dựa trên §3, không phải số đo.

| Nước ghép với VN | T1 | T2 | T3 | T4 | T5 | T6 | Tổng /30 | Nhận xét |
|---|---|---|---|---|---|---|---|---|
| **Thái Lan** | 5 | 5 | 5 | 4 | 5 | 4 | **28** | Cấp 1 = changwat, thủ đô ngang tỉnh; Phuket, Krabi, Chiang Mai, Bangkok đều là đơn vị cấp 1. Khác VN ở chỗ có 3 cấp (VN còn 2) |
| Campuchia | 5 | 4 | 5 | 3 | 3 | 4 | 24 | Cấu trúc rất giống; điểm đến tập trung ở vài tỉnh (Siem Reap, Phnom Penh) nên demo kém phong phú |
| Lào | 5 | 4 | 5 | 3 | 2 | 4 | 23 | Giống cấu trúc; thị trường lưu trú nhỏ |
| Malaysia | 2 | 4 | 3 | 4 | 4 | 5 | 22 | Ví dụ của giảng viên nhưng là liên bang, Sabah/Sarawak có cấp division riêng; UTC+8 |
| Indonesia | 3 | 3 | 2 | 3 | 5 | 4 | 20 | 4 cấp, 3 múi giờ; Bali là tỉnh nhưng nhiều điểm đến là kabupaten |
| Philippines | 2 | 3 | 3 | 3 | 4 | 4 | 19 | Vùng + tỉnh + thành phố độc lập (highly urbanized city) không thuộc tỉnh |
| Singapore | 1 | 2 | 3 | 5 | 4 | 5 | 20 | Không có cấp tỉnh; chỉ có một "city" → không thể hiện được search theo city |

```chart
type: radar
labels: [T1 Cấu trúc, T2 City cấp 1, T3 Múi giờ, T4 Dữ liệu, T5 Lưu trú, T6 Ổn định]
series:
  - title: VN + Thái Lan
    data: [5, 5, 5, 4, 5, 4]
  - title: VN + Campuchia
    data: [5, 4, 5, 3, 3, 4]
  - title: VN + Malaysia
    data: [2, 4, 3, 4, 4, 5]
width: 60%
beginAtZero: true
```

Myanmar, Brunei, Timor-Leste bị loại trước khi chấm: Myanmar có xung đột vũ trang từ 2021 và múi giờ UTC+6:30 lệch nửa giờ; Brunei và Timor-Leste quá nhỏ để có nhiều city.

## 6. Nước thứ ba (đã cân nhắc, không chọn)

Người dùng từng yêu cầu thử phương án **3 nước**, sau đó chốt giữ 2 nước (cùng ngày 2026-11-24). Phân tích dưới đây giữ lại làm căn cứ nếu sau này thêm nước thứ ba (xem [[design-rationales/geography-design-rationales/01-country-selection-rationale#3. Lựa chọn thay thế đã cân nhắc|Rationale §3]]). Ứng viên là hai nước còn lại của nhóm đơn nhất, cấp 1 là tỉnh, UTC+7.

| Tiêu chí | Campuchia (KH) | Lào (LA) |
|---|---|---|
| Cấp 1 | 24 khaet + thủ đô Phnom Penh | 17 khoueng + Thủ đô Viêng Chăn |
| Số cấp dưới tỉnh | 3: srok / krong / khan → khum / sangkat → phum | 2: muang → ban (giống TH) |
| Giáp | VN và TH | VN và TH |
| Khách quốc tế 2024 | **6.700.125** [S13] | **4,12 triệu** [S14] |
| Điểm đến là đơn vị cấp 1 | Phnom Penh, Siem Reap (Angkor), Preah Sihanouk, Kampot, Battambang | Viêng Chăn, Luang Prabang, Champasak (Pakse); Vang Vieng nằm trong tỉnh Viêng Chăn |
| Dữ liệu | Mã bưu chính mới ban hành 30/12/2025 [S15], định dạng chưa xác minh | Ít nguồn chính thức bằng tiếng Anh |
| Điểm (bảng §5) | **24/30** | 23/30 |

So sánh quy mô (lượt khách quốc tế 2024, triệu) để thấy vai trò của từng nước trong demo:

```chart
type: bar
labels: [Thái Lan, Việt Nam, Campuchia, Lào]
series:
  - title: "Khách quốc tế 2024 (triệu lượt)"
    data: [35.5, 17.6, 6.7, 4.12]
width: 70%
beginAtZero: true
```

Nguồn: [S11] [S12] [S13] [S14]. Số liệu chỉ dùng để so sánh tương đối; Campuchia đổi cách thu thập số liệu khách từ TH và VN trong 2024 nên con số có thể cao hơn thực tế.

**Kết luận (nếu thêm nước thứ ba):** ưu tiên **Campuchia**. Lý do chính: nguồn cung lưu trú lớn hơn, Siem Reap là một điểm đến "ngôi sao" để demo sự kiện khu vực, và việc KH có 3 cấp dưới tỉnh (VN 1, TH 2) cho Strategy theo quốc gia một ví dụ đủ đa dạng mà vẫn chung cấp 1. Lào là phương án dự phòng. **Hiện không áp dụng** vì đã chốt 2 nước.

## 7. Kết luận nghiên cứu

```mermaid
flowchart TB
    A["11 nước SEA<br/>(UN M49 - 035)"] --> B{"Đơn nhất + cấp 1 là tỉnh<br/>+ UTC+7?"}
    B -- "Có" --> C["VN, TH, KH, LA"]
    B -- "Không" --> X["MY, ID, PH, SG, MM, BN, TL"]
    C --> D{"Nguồn cung lưu trú<br/>+ dữ liệu ổn định"}
    D --> E["Việt Nam + Thái Lan"]
    style E fill:#1F618D,stroke:#154360,color:#ffffff
    style X fill:#fadbd8,stroke:#c0392b,color:#1a1a1a
    style C fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
```

| Kết luận | Chi tiết |
|---|---|
| Bộ đề xuất | **Việt Nam + Thái Lan** (28/30) |
| Phương án dự phòng | VN + Campuchia nếu squad đối tác PMS đã lấy Thái Lan; thêm Campuchia làm nước thứ ba nếu team đổi ý (§6) |
| Khác biệt duy nhất cần xử lý | Số cấp dưới tỉnh: VN 1 (xã/phường), TH 2 (amphoe → tambon). Mô hình ở note 03 giữ cấp 1 chung, cấp dưới là phần địa chỉ do Strategy theo quốc gia kiểm tra |

## 8. Nguồn trích dẫn

| ID | Nguồn | Loại | Dùng cho |
|---|---|---|---|
| S1 | United Nations Statistics Division, [Standard country or area codes for statistical use (M49)](https://unstats.un.org/unsd/methodology/m49/); bản in [ST/ESA/STAT/SER.M/49/Rev.4 (1999)](https://digitallibrary.un.org/record/286187/files/ST_ESA_STAT_SER.M_49_Rev.4-EN.pdf), đã tải: `references/un-m49-rev4-standard-country-codes.pdf` | Tổ chức quốc tế, chính thức | Định nghĩa sub-region South-eastern Asia (035) |
| S2 | Cổng TTĐT Chính phủ, [Two-tier local administrations set to come into operation from July](https://en.baochinhphu.vn/two-tier-local-administrations-set-to-come-into-operation-from-july-111250611201125112.htm) | Chính phủ Việt Nam | Mô hình 2 cấp từ 01/07/2025 |
| S3 | Quốc hội, Nghị quyết 202/2025/QH15 về sắp xếp đơn vị hành chính cấp tỉnh, bản trên [Cơ sở dữ liệu quốc gia về văn bản pháp luật (vbpl.vn)](https://vbpl.vn/TW/Lists/vbpq/Attachments/179501/202_2025_QH15_648951.doc) và [Thư viện Pháp luật](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Nghi-quyet-202-2025-QH15-660927.aspx) | Văn bản pháp luật | 34 đơn vị cấp tỉnh (28 tỉnh, 6 thành phố) |
| S4 | VietNamNet, [Vietnam to consolidate into 34 provinces and 3,321 communes](https://vietnamnet.vn/en/vietnam-to-consolidate-into-34-provinces-and-3-321-communes-by-2025-2399871.html) | Báo chính thống | Số xã/phường/đặc khu 3.321 |
| S5 | Esri Thailand, *Methodology Statement 2024* ([PDF](https://www.esri.com/content/dam/esri_content_doc/dbl/int/asia/2024/tha-esri-thailand-methodology-2024.pdf)), đã tải: `references/esri-thailand-methodology-2024.pdf` | Báo cáo kỹ thuật, dữ liệu từ DOPA | 77 tỉnh, 928 huyện, 7.436 xã |
| S6 | Wikipedia, [Provinces of Thailand](https://en.wikipedia.org/wiki/Provinces_of_Thailand); S6b: DOPA, [stat.bora.dopa.go.th](https://stat.bora.dopa.go.th) (chưa truy cập được) | Thứ cấp; chính thức | 76 tỉnh + Bangkok |
| S7 | CIA, [The World Factbook](https://www.cia.gov/the-world-factbook/), mục *Government - Administrative divisions* của từng nước | Chính phủ Hoa Kỳ, tham khảo quốc tế | Cấu trúc hành chính các nước còn lại |
| S8 | Wikipedia, [Administrative divisions of Cambodia](https://en.wikipedia.org/wiki/Administrative_divisions_of_Cambodia), [Administrative divisions of Laos](https://en.wikipedia.org/wiki/Subdivisions_of_Laos) | Thứ cấp | Tên các cấp của KH, LA |
| S9 | IANA, [Time Zone Database](https://www.iana.org/time-zones) (`Asia/Ho_Chi_Minh`, `Asia/Bangkok`) | Chuẩn kỹ thuật | Múi giờ, `timeZone` trong `CityRef` |
| S11 | Vietnam National Authority of Tourism / GSO qua [VietNamNet](https://vietnamnet.vn/en/nearly-17-6-million-international-visitors-return-to-vietnam-in-2024-2360660.html) | Số liệu chính thức qua báo | VN 17,6 triệu lượt khách quốc tế 2024 |
| S12 | Ministry of Tourism and Sports Thái Lan qua [Bangkok Post](https://www.bangkokpost.com/thailand/general/2931152/kingdom-of-thailand-welcomed-35m-in-2024) | Số liệu chính thức (tạm tính) qua báo | TH 35,5 triệu lượt 2024 |
| S13 | Ministry of Tourism Campuchia, tổng hợp trong [NagaCorp Tourism Statistics 12/2024](https://nagacorp.com/eng/ir/tourism/tourism_statistics_202412.pdf) | Số liệu chính thức, bản tổng hợp | KH 6.700.125 lượt 2024 |
| S14 | Lao Ministry of Information, Culture and Tourism qua [Tourism Laos](https://www.tourismlaos.org/2025/02/07/laos-welcomes-over-4-million-tourists-in-2024/) | Số liệu chính thức qua cổng du lịch | LA 4,12 triệu lượt 2024 |
| S15 | Ministry of Posts and Telecommunications Campuchia, [Prakas on the implementation of the postal code](https://data.opendevelopmentcambodia.net/laws_record/prakas-on-the-implementation-of-the-postal-code) (Prakas số 77, 30/12/2025); bản scan đã tải: `references/kh-prakas-postal-codes-2025.pdf` | Văn bản pháp lý (bản scan tiếng Khmer, chưa đọc được nội dung) | Mã bưu chính KH mới thay đổi, chưa xác minh định dạng |
| S16 | Wikipedia, [Siem Reap-Angkor International Airport](https://en.wikipedia.org/wiki/Siem_Reap%E2%80%93Angkor_International_Airport) | Thứ cấp | Mã IATA `SAI` thay `REP` từ 10/2023 |
| S10 | Canvas, [Group Formation Published](https://rmit.instructure.com/courses/181252/discussion_topics/3295762), Tri Huynh, 19/11/2026 | Thông báo giảng viên | Squad tự chọn hai nước |

- Không tìm được bài báo khoa học (peer-reviewed) nào so sánh trực tiếp phân cấp hành chính các nước SEA theo hướng phục vụ phần mềm; vì vậy note dùng nguồn chính thức (UN, Chính phủ VN, dữ liệu DOPA qua Esri) làm nguồn chính.
- File `.doc` của Nghị quyết 202/2025/QH15 trên vbpl.vn trả về trang HTML khi tải tự động, nên chưa lưu được vào `references/`; cần tải thủ công nếu muốn đính kèm.

## 🔗 Liên kết kiến thức
- [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]]
- [[design-rationales/geography-design-rationales/03-administrative-division-model|Administrative Division Model]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 - Cách hiểu]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
