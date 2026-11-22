---
tags: [assignment-requirements, translation, vi, srs, customer-portal, pps]
aliases: [Customer Portal SRS VI, SRS Customer Portal tiếng Việt]
---
# 🧳 RoomScanner — Customer Portal SRS (bản tiếng Việt)

> [!abstract] Tóm tắt
> Bản dịch tiếng Việt của `CustomerPortalSRS_v1.0.pdf`: yêu cầu chức năng và nghĩa vụ tích hợp của team **Customer Portal (CP)** — team partner của nhóm mình (Provider Portal). Đọc để biết CP sẽ gọi gì sang PP và cần PP trả gì. PDF tiếng Anh vẫn là nguồn chính thức; mã ID giữ nguyên.

**Điều hướng:** [[assignment-requirements/vi/00-index|🏠 Bản dịch tiếng Việt]] · ← Prev [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements]] · Next → [[assignment-requirements/vi/03-provider-portal-srs-vi|Provider Portal SRS]] · Nguồn: [CustomerPortalSRS_v1.0.pdf](../CustomerPortalSRS_v1.0.pdf)

Tài liệu này định nghĩa các yêu cầu chức năng và nghĩa vụ tích hợp của Team phát triển Customer Portal. Dùng nó để lập kế hoạch dự án và chuẩn bị bằng chứng cho việc chấm điểm.

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Mục đích và phạm vi]] |
| 2.1 | [[#2.1. Đăng ký tài khoản khách hàng]] |
| 2.2 | [[#2.2. Đăng nhập và quản lý phiên của khách hàng]] |
| 2.3 | [[#2.3. Quản lý hồ sơ khách hàng]] |
| 2.4 | [[#2.4. Tìm kiếm phòng và chi tiết phòng]] |
| 2.5 | [[#2.5. Gói Premium và quyền lợi sự kiện khu vực]] |
| 2.6 | [[#2.6. Đánh giá của khách hàng và thống kê rating (Primary Resource)]] |
| 2.7 | [[#2.7. Yêu cầu đặt phòng, thanh toán và kết quả cho khách hàng]] |
| 3 | [[#3. Trách nhiệm trao đổi giữa các subsystem]] |
| ⚠ | [[#Các điểm bất thường trong bản gốc]] |

---

## 1. Mục đích và phạm vi

RoomScanner là hệ thống đặt chỗ lưu trú gồm **Customer Portal** và **Provider Portal**. Khách hàng dùng Customer Portal để tìm và đặt phòng do các nhà cung cấp chỗ ở (accommodation provider) cung cấp, và đánh giá trải nghiệm đặt phòng. Hai team làm việc cùng nhau như một squad để bàn giao một hệ thống hoàn chỉnh, từ đăng phòng trống tới xác nhận đặt phòng và hiển thị feedback của khách. Mỗi squad được giao một tiểu vùng (ví dụ Đông Nam Á, Tây Âu) và phải chọn hai quốc gia để cung cấp dịch vụ đặt phòng.

Customer Portal giúp khách hàng tìm nhà cung cấp chỗ ở tại điểm du lịch dự định, duyệt phòng trống, đọc rating và review của nhà cung cấp, và đặt phòng. Một **giao diện admin** hỗ trợ tạo các **sự kiện du lịch khu vực**, mà khách hàng **Premium** có thể khám phá và đánh dấu yêu thích (favorite) cho chuyến đi sau. Thông báo sự kiện dẫn khách tới trang tìm chỗ ở tại địa điểm của sự kiện, giúp họ lên kế hoạch và đặt chỗ.

Là yêu cầu nâng cao, squad RoomScanner hợp tác với một squad khác phục vụ tiểu vùng khác. Thông qua **PMS dùng chung**, mọi phòng được đăng để chia sẻ liên nền tảng sẽ hiển thị và đặt được trên cả hai nền tảng, kèm rating và review của khách có trên các nền tảng đối tác. Nhà cung cấp chỗ ở mở quyền truy cập này qua **gói đăng ký PMS hằng năm**.

## 2. Tính năng chức năng

### 2.1. Đăng ký tài khoản khách hàng

Đăng ký tài khoản khách hàng. Ảnh/media hồ sơ tách khỏi bước đăng ký. Các trường form cục bộ được phép: **email, số điện thoại, quốc gia cư trú, số hộ chiếu (tùy chọn), ngày sinh, mật khẩu và nhập lại mật khẩu**. Cùng bộ trường này áp dụng cho đăng ký tài khoản provider.

**Simplex**

| ID | Yêu cầu |
|---|---|
| CP-REG-S01 | Cho phép khách đăng ký chỉ với email, số điện thoại, quốc gia cư trú, ngày sinh, mật khẩu, nhập lại mật khẩu và số hộ chiếu tùy chọn. Email, số điện thoại, mật khẩu, ngày sinh và quốc gia là bắt buộc. |
| CP-REG-S02 | Từ chối email đã đăng ký (trùng) trong subsystem này. |
| CP-REG-S03 | Gửi **email kích hoạt** kèm hướng dẫn. Chỉ cho đăng nhập bằng mật khẩu **sau khi tài khoản được kích hoạt**. |
| CP-REG-S04 | Quốc gia cư trú là **danh sách chọn**. Không đồng nhất nó với mã quốc gia của số điện thoại hay quốc gia của chỗ ở. |

**Bằng chứng bắt buộc:** Tạo được tài khoản cục bộ hợp lệ; email trùng bị từ chối; quốc gia được chọn; đăng nhập bị từ chối trước khi kích hoạt và được phép sau khi kích hoạt.

**Medium**

| ID | Yêu cầu |
|---|---|
| CP-REG-M01 | Kiểm tra mật khẩu cục bộ: ít nhất **8 ký tự**, gồm **một chữ số, một ký tự đặc biệt và một chữ hoa**. |
| CP-REG-M02 | Kiểm tra email: khớp mẫu `local-part@domain`, **dưới 255 ký tự**, **đúng một `@`**, domain có **ít nhất một dấu chấm**. Cả domain và local-part chỉ cho phép chữ-số, gạch ngang (`-`) và gạch dưới (`_`). Ký tự đặc biệt khác không hợp lệ. |
| CP-REG-M03 | Kiểm tra số điện thoại: **mã quay số quốc tế hợp lệ** theo sau là các chữ số, **ít hơn 13 chữ số** sau mã đó; dùng cùng định dạng cho đăng nhập bằng số điện thoại. |
| CP-REG-M04 | Áp dụng các kiểm tra này **ở cả frontend và backend**, hiển thị lỗi rõ ràng. Không yêu cầu kiểm tra ngày sinh hay ràng buộc tuổi. |

**Bằng chứng bắt buộc:** Giá trị không hợp lệ bị từ chối với thông báo rõ ràng trên UI **và** khi gửi request trực tiếp tới backend bỏ qua kiểm tra của frontend.

**Ultimo**

| ID | Yêu cầu |
|---|---|
| CP-REG-U01 | Hỗ trợ đăng ký bằng **một nhà cung cấp SSO** được chọn: Google, Microsoft hoặc Facebook. Dùng chính nhà cung cấp đó cho đăng nhập SSO. |
| CP-REG-U02 | Lưu hồ sơ tài khoản SSO bằng cách **hỏi bổ sung các trường đăng ký còn thiếu**. Tài khoản SSO **không được có quyền đăng nhập bằng mật khẩu cục bộ**. Không cần kiểm tra email khi đăng ký SSO. |
| CP-REG-U03 | Chọn và giải trình **shard key** cho tài khoản, lưu tài khoản mới vào đúng shard. Thiết kế việc đặt và định tuyến tài khoản nhất quán với Login để xác thực được khách đã đăng ký. |

**Bằng chứng bắt buộc:** SSO hỏi thông tin đăng ký còn thiếu và tạo tài khoản lưu bền, không có quyền mật khẩu cục bộ hay kiểm tra email cục bộ. Tài khoản được lưu ở đúng shard dự định, và key đã chọn hỗ trợ đăng nhập về sau.

### 2.2. Đăng nhập và quản lý phiên của khách hàng

Tài khoản cục bộ có thể đăng nhập bằng email hoặc số điện thoại cộng mật khẩu. **JWE thay thế JWS ở Medium.** Xác thực SSO thành công ở Ultimo cũng phải trả cho frontend một **JWE do ứng dụng phát hành** chứa danh tính lấy từ nhà cung cấp SSO cùng user ID và role của ứng dụng. Cơ chế thu hồi (revocation) bằng Redis và access/refresh áp dụng cho mọi tài khoản.

**Simplex**

| ID | Yêu cầu |
|---|---|
| CP-LOGIN-S01 | Xác thực tài khoản cục bộ đã kích hoạt bằng email đã đăng ký **hoặc** số điện thoại đã đăng ký và mật khẩu, gồm thông tin mã quốc gia cho đăng nhập bằng số điện thoại. |
| CP-LOGIN-S02 | Phát hành **JWS** chứa thông tin danh tính đã ký, như user ID và role, sau khi xác thực cục bộ thành công. |

**Bằng chứng bắt buộc:** Cùng một tài khoản xác thực được bằng cả hai định danh, và JWS phát hành chứa danh tính đã ký như dự định.

**Medium** — Với xác thực cục bộ, JWE thay thế token JWS của Simplex.

| ID | Yêu cầu |
|---|---|
| CP-LOGIN-M01 | Phát hành **JWE** chứa thông tin danh tính đã **mã hóa** thay vì JWS sau khi đăng nhập cục bộ thành công. |
| CP-LOGIN-M02 | **Khóa tài khoản sau 5 lần đăng nhập sai trong 60 giây.** Gộp các lần thử qua email và số điện thoại vào **cùng một bộ đếm cấp tài khoản**; ghi lại thời gian khóa và chính sách khôi phục. |
| CP-LOGIN-M03 | Thu hồi/vô hiệu hóa JWE khi **logout hoặc hết hạn**. Từ chối truy cập bằng token đã thu hồi hoặc hết hạn. |
| CP-LOGIN-M04 | Dùng **một instance Redis riêng** để lưu và kiểm tra trạng thái thu hồi của JWE (không phải SSO) khi validate token. |

**Bằng chứng bắt buộc:** Đăng nhập cục bộ trả JWE; các lần sai trộn email/số điện thoại cùng chạm giới hạn; logout và hết hạn ngăn dùng lại token nhờ kiểm tra dựa trên Redis.

**Ultimo**

| ID | Yêu cầu |
|---|---|
| CP-LOGIN-U01 | Xác thực qua nhà cung cấp SSO đã chọn cho Đăng ký. Sau khi SSO thành công, backend phải phát hành **JWE của ứng dụng** chứa thông tin danh tính lấy từ nhà cung cấp, cùng user ID và role của ứng dụng, và trả JWE cho frontend. |
| CP-LOGIN-U02 | Với cả phiên cục bộ và SSO, dùng **Access Token ngắn hạn** và **Refresh Token dài hạn** để làm mới xác thực mà không phải nhập lại thông tin đăng nhập. Access Token mang danh tính người dùng phải dùng JWE. |
| CP-LOGIN-U03 | Định tuyến cả đăng nhập email và số điện thoại tới **đúng shard** của tài khoản trước khi truy vấn. **Không broadcast** hay dò tuần tự các shard không liên quan để tìm user. |
| CP-LOGIN-U04 | Với đăng nhập email, dùng **Redis ánh xạ email → shard ID** (tùy chọn kèm user ID); truy vấn shard đã chọn rồi mới kiểm tra thông tin đăng nhập. Ánh xạ định tuyến **không phải** là xác thực. |
| CP-LOGIN-U06 | Áp dụng **circuit breaker**: fail-fast các lời gọi tới đích Login không khả dụng khi mạch đang mở, thăm dò phục hồi và tiếp tục gửi request tới đích khỏe/đã phục hồi. Nếu không còn đích nào khỏe, trả về trạng thái **tạm thời không khả dụng có kiểm soát**. Phải phân biệt "sai thông tin đăng nhập" với "service không khả dụng"; **không bao giờ cấp quyền khi chưa xác thực**. |

**Bằng chứng bắt buộc:** SSO trả JWE của ứng dụng cho frontend; demo payload sau giải mã chứa danh tính từ nhà cung cấp cùng user ID và role. Làm mới phiên hoạt động cho tài khoản cục bộ và SSO; cả hai định danh đăng nhập cục bộ đến đúng shard không cần quét, kể cả khi cache định tuyến bị miss. Đích không khả dụng fail-fast với trạng thái không khả dụng có kiểm soát; khi phục hồi thì lời gọi hoạt động lại.

### 2.3. Quản lý hồ sơ khách hàng

Cho phép khách quản lý thông tin tài khoản/liên hệ được phép của mình. **Không** yêu cầu trang hồ sơ công khai, gallery hay video cho tài khoản khách.

| Cấp | ID | Yêu cầu |
|---|---|---|
| Simplex | CP-PROFILE-S01 | Cho khách đã xác thực xem và sửa thông tin tài khoản/liên hệ được phép, gồm quốc gia cư trú; lưu thay đổi và hiển thị giá trị đã lưu. Tôn trọng các quy tắc kiểm tra, quy tắc danh tính hiện có và giới hạn không cho tài khoản SSO dùng mật khẩu cục bộ. |
| Medium | CP-PROFILE-M01 | Cho phép upload/hiển thị **avatar** và **tự động resize + nén** ảnh về kích thước hiển thị chuẩn do team định nghĩa. |
| Ultimo | CP-PROFILE-U01 | Lưu ngay thay đổi hồ sơ đã chấp nhận vào **shard phù hợp** và trả về tài khoản đã lưu ở lần truy xuất sau. |
| Ultimo | CP-PROFILE-U02 | Nếu một chỉnh sửa hợp lệ làm **thay đổi shard key thực tế và shard đích**, phải **di chuyển toàn bộ bản ghi tài khoản**. Truy xuất hồ sơ và đăng nhập email/số điện thoại vẫn phải tìm đúng nó; nếu không đổi shard thì cập nhật tại shard hiện tại. |

**Bằng chứng bắt buộc:** *Simplex* — chỉnh sửa được phép cập nhật đúng và vẫn tuân quy tắc danh tính cục bộ/SSO. *Medium* — avatar upload được tự resize, nén và hiển thị. *Ultimo* — chỉnh sửa lưu ở đúng shard; chỉnh sửa làm đổi vị trí sẽ di chuyển tài khoản mà hồ sơ và đăng nhập vẫn hoạt động.

### 2.4. Tìm kiếm phòng và chi tiết phòng

**Danh mục phòng và tình trạng phòng trống (bản gốc, authoritative) thuộc về Provider Portal.** Customer Portal cung cấp UI tìm kiếm cho khách và yêu cầu các phòng phù hợp hoặc các phòng của một provider được chọn. Các team thống nhất trường tìm kiếm được, ngữ nghĩa ngày/tình trạng trống, bộ lọc và nội dung kết quả; dữ liệu riêng tư của khách/provider không được là dữ liệu tìm kiếm công khai.

**Simplex**

| ID | Yêu cầu |
|---|---|
| CP-SEARCH-S01 | Cho khách tìm kiếm **chuỗi con không phân biệt hoa thường** trên các provider có phòng trống tại một thành phố được chọn, theo **loại phòng** hoặc **nhà cung cấp chỗ ở**. Loại phòng gồm: **Bunk Bed, Single/Twin Bed, Double Bed**. Ví dụ: tìm Single/Twin Bed ở Sài Gòn với từ khóa "he" có thể trả về "Sheraton Hotel", "Henry Suites". Gửi từ khóa của khách sang Provider Portal và hiển thị các provider phù hợp được trả về. |
| CP-SEARCH-S02 | Cung cấp tìm kiếm theo từ khóa như CP-SEARCH-01 và **bộ lọc dịch vụ chọn một/nhiều**. Có ít nhất **4 dịch vụ**, ví dụ Free WiFi, Private Bathroom, Air-conditioning, Facilities for Disabled Guests. |
| CP-SEARCH-S03 | Bấm vào một provider sẽ hiện danh sách phòng trống. Hiển thị tóm tắt từng phòng phù hợp và cho khách mở chi tiết, dùng thông tin provider/phòng do Provider Portal trả về. |

**Bằng chứng bắt buộc:** Tiêu chí đã chọn tới được service của partner; tóm tắt phù hợp mở ra chi tiết phòng tương ứng. Ở tích hợp Simplex được phép dùng **mock partner độc lập**.

**Medium**

| ID | Yêu cầu |
|---|---|
| CP-SEARCH-M01 | Dùng khả năng **Full-Text Search đa trường** của partner qua API đã thống nhất, kết hợp với bộ lọc phòng và dịch vụ theo **ngữ nghĩa OR**. Ví dụ tìm "Single Bed Free WiFi Homestay" trả về mọi provider Homestay có Single Bed và Free WiFi. |
| CP-SEARCH-M02 | **Lazy load** các provider phù hợp; cách tương tác và kỹ thuật truy xuất do team chọn. |
| CP-SEARCH-M03 | Cung cấp giao diện tìm kiếm **responsive desktop/mobile** và hiển thị phân loại phòng/provider liên quan cùng kết quả. |

**Bằng chứng bắt buộc:** Request FTS/bộ lọc trả kết quả phù hợp; kết quả lazy load và hiển thị đúng trên desktop và mobile. **Provider Portal thực hiện truy xuất authoritative.**

### 2.5. Gói Premium và quyền lợi sự kiện khu vực

Thành viên khách hàng có hai loại: **Standard** hoặc **Premium**. Premium giá **100 USD/năm**, cho quyền truy cập các sự kiện du lịch khu vực (ví dụ: Lễ hội Đền Hùng ở TP Việt Trì, Phú Thọ, Việt Nam; Lễ hội Đèn lồng ở Tân Bắc, Đài Loan). **Quản trị sự kiện thuộc về Customer Portal.** Sau khi favorite một sự kiện khu vực, khách Premium nhận được **gợi ý phòng trống tại Thành phố của sự kiện**.

**Simplex**

| ID | Yêu cầu |
|---|---|
| CP-SUB-S01 | Tích hợp **sandbox thanh toán bên thứ ba** để mua gói Premium 100 USD/năm. Chỉ kích hoạt Premium **sau khi thanh toán thành công** và hiển thị trạng thái kết quả của khách. |
| CP-SUB-S02 | Lưu thời hạn đăng ký đang hiệu lực và **kết thúc quyền Premium khi hết hạn năm** trừ khi mua gói mới. Hiển thị trạng thái kết quả. Không yêu cầu tính năng gia hạn hay tự động gia hạn. |
| CP-EVENT-S01 | Cho **nhân viên admin** tạo và quản lý sự kiện khu vực đặc biệt, gồm thông tin và địa điểm sự kiện. **Chỉ hiển thị nội dung sự kiện cho khách Premium.** |

**Bằng chứng bắt buộc:** Giao dịch sandbox cập nhật trạng thái thành viên hiển thị; thanh toán thất bại không cấp quyền lợi gì. Hết hạn cập nhật trạng thái/quyền truy cập và gửi email đã cấu hình. Admin quản lý được sự kiện khu vực.

**Medium**

| ID | Yêu cầu |
|---|---|
| CP-EVENT-M01 | Chỉ cho **khách Premium đang hiệu lực** favorite **từng sự kiện** khu vực và lưu các mục đã chọn. Favorite là **sự kiện**, không phải thành phố hay địa điểm. |
| CP-EVENT-M02 | Cung cấp thông tin sự kiện được favorite và thành phố cho Provider Portal; PP công bố phản hồi gồm gợi ý **hai provider có rating cao nhất** tại Thành phố đó. Với mỗi provider, hiển thị **giá mỗi đêm, URL logo, loại, tên, rating tổng (overall) và tên nhà cung cấp chỗ ở**. |
| CP-EVENT-M03 | Hiển thị **thông báo in-app thời gian thực** trên frontend Customer Portal gồm thông tin ngắn về sự kiện, địa điểm, dữ liệu của top 2 provider, và **link mở UI tìm kiếm** của Customer Portal cho tất cả provider có phòng tại thành phố của sự kiện. |

**Bằng chứng bắt buộc:** Khách Premium đủ điều kiện lưu và nhận favorite từng sự kiện dưới dạng thông báo thời gian thực ở frontend. Thành viên Standard/hết hạn không nhận quyền lợi chỉ dành cho Premium.

**Ultimo**

| ID | Yêu cầu |
|---|---|
| CP-EVENT-U01 | Khi favorite một sự kiện, gửi một **Kafka topic message** cung cấp thông tin sự kiện và thành phố đã thống nhất cho Provider Portal; PP trả về **Kafka notification message** gồm gợi ý phòng trống tại địa điểm sự kiện với dữ liệu nêu ở CP-EVENT-M02. |
| CP-EVENT-U02 | Dùng **Kafka consumer riêng** để nhận message sự kiện từ Provider Portal và hiển thị thông báo trên frontend CP **chỉ cho khách Premium đang hiệu lực đã favorite sự kiện đó**. |
| CP-EVENT-U03 | Phối hợp với Provider Portal để favorite được thông báo thời gian thực khi sự kiện **đang diễn ra hoặc bắt đầu trong vòng hai tháng**. Ví dụ: Lễ hội Đền Hùng bắt đầu 12/4/2027 (mùng 6/3 âm lịch). Tim favorite ngày 15/2/2027; Andy favorite ngày 12/12/2026. **Tim được thông báo ngay** vì favorite sau 11/2/2027 (mốc hai tháng trước sự kiện), còn **Andy nhận thông báo vào ngày 11/2/2027** vì đã favorite trước mốc hai tháng. |

**Bằng chứng bắt buộc:** **Customer Portal tạo topic, Provider Portal publish, Customer Portal consume/hiển thị.** Demo đúng người nhận, cả hai trường hợp thông báo ngay, trigger hai tháng và link tìm kiếm theo thành phố đúng; sửa sự kiện tùy ý không làm thay đổi thời điểm.

```mermaid
sequenceDiagram
    participant C as Khách Premium
    participant CP as Customer Portal
    participant K as Kafka (topic do CP tạo)
    participant PP as Provider Portal
    C->>CP: Favorite sự kiện
    CP->>K: Gửi thông tin sự kiện + thành phố
    K->>PP: PP nhận yêu cầu
    PP->>K: Publish thông báo (top 2 provider)
    K->>CP: Consumer riêng của CP nhận
    CP->>C: Hiển thị nếu đang diễn ra / còn ≤ 2 tháng
```

### 2.6. Đánh giá của khách hàng và thống kê rating (Primary Resource)

Review và thống kê rating của khách là **tài nguyên do Customer Portal sở hữu**. Do thời gian dự án ngắn, review áp dụng cho **nhà cung cấp chỗ ở thay vì từng phòng**, và khách đủ điều kiện có thể bắt đầu review **từ ngày đầu tiên của kỳ lưu trú đã đặt**. Review vẫn sửa được. **Provider Portal sở hữu bằng chứng đủ điều kiện (booking eligibility).** Không yêu cầu cập nhật rating thời gian thực khi khách tạo/sửa rating.

**Simplex**

| ID | Yêu cầu |
|---|---|
| CP-RATING-S01 | Cho khách tạo review cho phòng [nguyên văn gốc: "for a room"] từ ngày đầu tiên của kỳ lưu trú đã đặt, dùng thông tin booking từ Provider Portal để xác định điều kiện. |
| CP-RATING-S02 | Cho khách liệt kê/xem review của mình và sửa review của mình. Ghi nhận điểm **Overall 1–5 nhập độc lập**; không tính từ điểm các hạng mục con và **không có lựa chọn feedback soạn sẵn**. |
| CP-RATING-S03 | Cho phép feedback dạng văn bản tùy chọn, **tối đa 1.000 từ**. |
| CP-RATING-S04 | Cho khách xóa review của mình bằng cách **giữ lại và chuyển nó sang bảng hoặc shard archive riêng**. Loại review đã xóa khỏi dữ liệu active và các danh sách/truy vấn active thông thường, nhưng giữ định danh và các tham chiếu cần thiết. |

**Bằng chứng bắt buộc:** Review đủ điều kiện tạo, đọc, sửa được; tạo trước kỳ lưu trú bị từ chối; Overall độc lập; giới hạn văn bản được áp dụng. Xóa giữ bản ghi archive và loại khỏi truy vấn active.

**Medium**

| ID | Yêu cầu |
|---|---|
| CP-RATING-M01 | Ghi nhận điểm **1–5 sao** cho **Service, Friendliness và Room**, cho từng hạng mục con. |
| CP-RATING-M02 | Cung cấp **hai lựa chọn feedback soạn sẵn cho mỗi nhóm sao: 1–2, 3 và 4–5 sao**. Feedback soạn sẵn không áp dụng cho Overall. Với mỗi nhóm sao đã chọn, khách chọn **từ 0 đến 2** lựa chọn phù hợp. Ví dụ khách chấm Service 4 sao → hiện hai lựa chọn: "The food is delicious", "The services are highly convenient and efficient". Mục tiêu là giúp khách bày tỏ ý kiến mà không cần gõ; ô văn bản tự do dành cho mối quan tâm khác hoặc cảm nhận cá nhân. |
| CP-RATING-M03 | Cung cấp dữ liệu review và **tính các thống kê** Overall và hạng mục con được yêu cầu, gồm số lượng tất cả rating và **phần trăm cho từng lựa chọn feedback soạn sẵn**, ví dụ 60% khách chọn "The food is delicious". |

**Bằng chứng bắt buộc:** Cả ba hạng mục con có đúng lựa chọn feedback theo nhóm sao; khách gửi được rating với 0 tới tất cả lựa chọn feedback kèm số sao và bình luận 1.000 từ.

**Ultimo**

| ID | Yêu cầu |
|---|---|
| CP-RATING-U01 | Khi Provider Portal gửi **Kafka request**, trả thống kê được yêu cầu trên **kênh response gắn (correlated) với request đó**. Hỗ trợ tích hợp này dù CP là modular monolith hay microservices; không cần push thay đổi rating thời gian thực hay làm mới hiển thị. |
| CP-RATING-U02 | Dùng thông tin **shard key** để chỉ truy xuất từ shard hoặc tập shard liên quan tới thông tin rating mà PP yêu cầu. Tránh truy vấn shard không liên quan. |

**Bằng chứng bắt buộc:** Provider Portal gửi Kafka request theo yêu cầu (on-demand) và nhận thống kê đã tính tương ứng. Chỉnh sửa ảnh hưởng tới kết quả các lần yêu cầu sau theo quy tắc tổng hợp đã ghi; không bắt buộc tự động công bố rating.

### 2.7. Yêu cầu đặt phòng, thanh toán và kết quả cho khách hàng

Customer Portal là **team bên trả tiền/khách hàng (payer)**; Provider Portal là **team bên thụ hưởng/tài nguyên (beneficiary)** và **sở hữu reservation/booking**. CP cung cấp khách hàng, thông tin thành viên liên quan, phòng đã chọn, ngày và số lượng yêu cầu theo contract. Một listing là một phòng kèm số lượng. **Chỉ lễ tân (receptionist), dùng tài khoản duy nhất của provider, mới duyệt booking**; khách hoặc lễ tân đều có thể hủy.

**Simplex**

| ID | Yêu cầu |
|---|---|
| CP-BOOK-S01 | Gửi dữ liệu tạo booking qua service do Provider Portal cung cấp. Đính kèm thông tin khách và thành viên liên quan trong request. |
| CP-BOOK-S02 | Thu thập số phòng yêu cầu và số khách người lớn/trẻ em, ép **số phòng ≤ người lớn + trẻ em**. Phòng yêu cầu được đánh dấu **reserved** trong Provider Portal trong khi chờ lễ tân duyệt, **không tự hết hạn** khi pending. |
| CP-BOOK-S02 *(trùng ID trong bản gốc)* | Hiển thị Booking thành **ba nhóm riêng** trên UI: <br>1/ **Pending và Active** — booking đã thanh toán đủ và trước ngày kết thúc booking. <br>2/ **Not Reviewed** (chưa review) <br>3/ **Past** — đã review và ngày hiện tại sau ngày kết thúc booking. |
| CP-MONEY-S01 | Phát hành transaction order và **mô phỏng thanh toán không qua bên thứ ba**. Provider Portal phát hành hoàn tất hoặc hủy; phản ánh kết quả booking cho khách. **Gửi email cho khách** khi booking được xác nhận thành công. |
| CP-MONEY-M02 *(ID gốc, nằm trong bảng Simplex)* | Để việc duyệt/hoàn tất hoặc hủy/hoàn tiền nghiệp vụ cho Provider Portal. **Không capture lại** khi lễ tân duyệt, và không để Customer Portal tự hoàn tất toàn bộ vòng đời. |

**Bằng chứng bắt buộc:** Partner lưu request, giữ đúng số lượng và chỉ cho lễ tân duyệt. Bên trả tiền phát hành giao dịch mô phỏng và nhận kết quả hoàn tất/hủy từ bên thụ hưởng. Khách thấy xác nhận.

**Medium**

| ID | Yêu cầu |
|---|---|
| CP-MONEY-M01 | Khởi tạo thanh toán đặt chỗ qua **sandbox của cổng thanh toán bên thứ ba** (vd Stripe, PayPal). Giao dịch thất bại phải báo cho người dùng **kèm nguyên nhân lỗi chính xác**. **Chỉ gửi booking order sau khi thanh toán thành công.** Không yêu cầu theo dõi số dư của khách hay provider. |
| CP-MONEY-M02 | Khi hệ thống PP hủy booking, CP được thông báo khi hủy thành công và **hiển thị thông báo thời gian thực** cho khách. |
| CP-MONEY-M03 | Cho khách gửi yêu cầu hủy và phối hợp với Provider Portal; phía thụ hưởng phải thực hiện hủy reservation và kích hoạt hoàn tiền như CP-MONEY-M02. Không cần theo dõi số dư nội bộ khi thanh toán qua cổng bên thứ ba. |

**Bằng chứng bắt buộc:** Capture sandbox diễn ra trước khi bên thụ hưởng review. Duyệt không gây capture lần hai; hủy trả về kết quả hoàn tiền thực. Khách thấy đúng trạng thái, giảm giá đã chọn được áp dụng, và không team nào một mình kiểm soát toàn bộ quy trình.

**Ultimo**

| ID | Yêu cầu |
|---|---|
| CP-MONEY-U01 | Gửi dữ liệu tạo booking và nhận phản hồi qua service của Provider Portal **qua Kafka**. |
| CP-MONEY-U02 | Nhận kết quả hoàn tất thực, hoặc hủy kèm hoàn tiền, từ hệ thống PP và hiển thị cho khách theo order. Phân biệt rõ order **pending hoặc đã hủy** với **hoàn tất cuối cùng**. |
| CP-MONEY-U03 | Cho khách gửi yêu cầu hủy và phối hợp với Provider Portal; PP thực hiện quyết định hủy/hoàn tiền phía thụ hưởng. Không cần theo dõi số dư nội bộ khi thanh toán qua cổng bên thứ ba. |
| CP-MONEY-U04 | Triển khai **thanh toán ký quỹ (escrow)** để giữ phòng. Escrow nghĩa là bên thứ ba giữ tiền của khách cho đến khi các điều kiện giải ngân đã thống nhất được thỏa. Có **5 thao tác**: <br>1/ **Authorize** — giữ một khoản trên phương thức thanh toán của khách; chưa capture. <br>2/ **Capture** — thu khoản đã authorize từ khách. <br>3/ **Release/Transfer** — chuyển tiền đã capture cho provider (nếu tích hợp thanh toán hỗ trợ). <br>4/ **Payout** — chuyển tiền từ tài khoản nhà cung cấp thanh toán sang tài khoản ngân hàng. <br>5/ **Refund** — trả lại khoản đã capture cho khách. <br><br>Khởi tạo đặt chỗ qua sandbox bên thứ ba, lấy authorization của khách và **capture thành công trước khi giao dịch đến tay bên thụ hưởng review**. Capture thất bại/chưa xong không được hiển thị là "đã thanh toán, sẵn sàng review". |

## 3. Trách nhiệm trao đổi giữa các subsystem

Dùng bảng trách nhiệm sau để thống nhất API contract với partner. Quy tắc riêng của từng tính năng và giao thức tích hợp đã chọn áp dụng cho từng trao đổi.

| Trao đổi | CP cung cấp (Provides) | CP sử dụng (Consumes) | Partner |
|---|---|---|---|
| Tìm kiếm phòng, danh mục và tình trạng trống | Tiêu chí tìm kiếm, ID provider/phòng đã chọn và ngữ cảnh truy vấn liên quan | Listing trống phù hợp, số lượng, ảnh phòng, tiện nghi, chi tiết provider và tình trạng trống; **PP thực hiện FTS/truy xuất theo shard** | Provider Portal |
| Tạo booking, điều kiện và kết quả | Thông tin khách/thành viên và yêu cầu đặt phòng đã chọn, gồm số lượng và số khách | Tham chiếu reservation/booking do PP sở hữu, thông tin điều kiện, xác nhận/hủy và kết quả tồn kho | Provider Portal |
| Đơn tiền và trạng thái | Order/khởi tạo của bên trả tiền; ở Medium là capture sandbox thành công trước khi bên thụ hưởng review, và yêu cầu hủy của khách | Kết quả duyệt/hoàn tất hoặc hủy/hoàn tiền của bên thụ hưởng; hiển thị kết quả thực cho khách | Provider Portal |
| Review và thống kê rating | Dữ liệu review/rating và thống kê do CP tính, qua **Kafka response on-demand** gắn với request của PP; không push khi rating đổi. Ở Ultimo, request rating tiếp tục qua service dự phòng khi service chính lỗi | Phạm vi/request thống kê đã được phân quyền và thông tin booking eligibility | Provider Portal |
| Thông báo sự kiện khu vực | Sự kiện do admin quản lý, topic sự kiện, thông tin sự kiện/thành phố/đối tượng đã thống nhất và route tìm phòng ở frontend | Kafka event message do PP publish; chỉ gửi/hiển thị cho khách Premium đã favorite sự kiện, đúng thời điểm đã xác nhận | Provider Portal |
| Giảm giá phòng cho Premium | Thông tin thành viên và order liên quan trong phạm vi truy cập đã thống nhất | Gói giảm giá gán cho phòng đã chọn và quy tắc áp dụng đã thống nhất | Provider Portal |
| PMS liên hệ sinh thái | Chỉ các trường khách/order mà squad đã thống nhất, cần cho thao tác PMS được phân quyền | Chỉ các thao tác/dữ liệu liên nền tảng mà squad đã thống nhất | Provider Portal, (các) Squad đối tác và PMS dùng chung |

## Các điểm bất thường trong bản gốc

Ghi lại để nhóm hỏi lại giảng viên hoặc chốt trong API contract — **không phải lỗi dịch**:

| Vị trí | Bất thường | Gợi ý xử lý |
|---|---|---|
| CP-LOGIN | Không có CP-LOGIN-U05 (nhảy từ U04 sang U06) | Giữ nguyên ID khi trích dẫn |
| CP-BOOK-S02 | ID dùng **hai lần** (đặt phòng + hiển thị 3 nhóm booking) | Khi trích dẫn, ghi rõ "CP-BOOK-S02 (hiển thị nhóm)" |
| CP-MONEY-M02 | Xuất hiện trong bảng Simplex **và** bảng Medium với nội dung khác nhau | Trích kèm cấp (Simplex/Medium) |
| CP-RATING-S01 | Nói "review cho phòng" trong khi phần mô tả 2.6 nói review áp dụng cho **provider** | Theo phần mô tả: review cấp provider (khớp PP SRS 2.7) |
| CP-SEARCH-S02 | Tham chiếu "CP-SEARCH-01" (không tồn tại) | Hiểu là CP-SEARCH-S01 |
| 2.7.2 Bằng chứng | Nhắc "giảm giá đã chọn" dù CP SRS không có mục giảm giá riêng | Liên quan PP-DISCOUNT (PP SRS 2.8) |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/vi/00-index|Bản dịch tiếng Việt — Mục lục]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|Provider Portal SRS (VI)]] — phía đối ứng của mọi trao đổi ở Mục 3
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
