---
tags: [assignment-requirements, translation, vi, srs, provider-portal, pps]
aliases: [Provider Portal SRS VI, SRS Provider Portal tiếng Việt]
---
# 🏨 RoomScanner — Provider Portal SRS (bản tiếng Việt)

> [!abstract] Tóm tắt
> Bản dịch tiếng Việt của `ProviderPortalSRS_v1.0.pdf`: yêu cầu chức năng và nghĩa vụ tích hợp của team **Provider Portal (PP)** — subsystem của nhóm mình. Gồm 10 nhóm tính năng (đăng ký, đăng nhập, hồ sơ, phòng, tìm kiếm, booking/thanh toán, rating, giảm giá, PMS, sự kiện) theo 3 cấp Simplex/Medium/Ultimo. PDF tiếng Anh là nguồn chính thức; mã ID giữ nguyên.

**Điều hướng:** [[assignment-requirements/vi/00-index|🏠 Bản dịch tiếng Việt]] · ← Prev [[assignment-requirements/vi/02-customer-portal-srs-vi|Customer Portal SRS]] · Next → [[assignment-requirements/vi/04-milestone-1-overview-vi|Milestone 1 Overview]] · Nguồn: [ProviderPortalSRS_v1.0.pdf](../ProviderPortalSRS_v1.0.pdf)

Tài liệu này định nghĩa các yêu cầu chức năng và nghĩa vụ tích hợp của Team phát triển Provider Portal. Dùng nó để lập kế hoạch dự án và chuẩn bị bằng chứng cho việc chấm điểm.

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Mục đích và phạm vi]] |
| 2.1 | [[#2.1. Đăng ký tài khoản provider]] |
| 2.2 | [[#2.2. Đăng nhập và quản lý phiên của provider]] |
| 2.3 | [[#2.3. Quản lý hồ sơ provider]] |
| 2.4 | [[#2.4. Tài nguyên phòng, hình ảnh và phân loại]] |
| 2.5 | [[#2.5. Dịch vụ tìm kiếm phòng cho Provider và Customer Portal]] |
| 2.6 | [[#2.6. Reservation (Primary Resource), duyệt booking và kết quả tiền]] |
| 2.7 | [[#2.7. Review của nhà cung cấp chỗ ở và thống kê rating theo yêu cầu]] |
| 2.8 | [[#2.8. Gói giảm giá Premium và chọn chính sách cho phòng]] |
| 2.9 | [[#2.9. Gói PMS trả phí của provider và truy cập liên nền tảng]] |
| 2.10 | [[#2.10. Công bố thông báo sự kiện khu vực]] |
| 3 | [[#3. Trách nhiệm trao đổi giữa các subsystem]] |
| 📊 | [[#Tổng hợp nhanh theo cấp]] |
| ⚠ | [[#Các điểm bất thường trong bản gốc]] |

---

## 1. Mục đích và phạm vi

RoomScanner là hệ thống đặt chỗ lưu trú gồm **Customer Portal** và **Provider Portal**. Khách hàng dùng Customer Portal để tìm và đặt phòng do các nhà cung cấp chỗ ở cung cấp, và đánh giá trải nghiệm đặt phòng. Hai team làm việc cùng nhau như một squad để bàn giao một hệ thống hoàn chỉnh, từ đăng phòng trống tới xác nhận đặt phòng và hiển thị feedback của khách. Mỗi squad được giao một tiểu vùng (ví dụ Đông Nam Á, Tây Âu) và phải chọn hai quốc gia để cung cấp dịch vụ đặt phòng.

**Provider Portal** cho phép nhà cung cấp chỗ ở quản lý **tài khoản, chi nhánh (branch), phòng và dịch vụ**; **xác nhận hoặc hủy booking**; theo dõi đặt chỗ của từng chi nhánh; xem feedback của khách; và quản lý **giảm giá** cùng **gói đăng ký Property Management System (PMS) hằng năm**.

Là yêu cầu nâng cao, squad RoomScanner hợp tác với một squad khác phục vụ tiểu vùng khác. Thông qua **PMS dùng chung**, mọi phòng được đăng để chia sẻ liên nền tảng sẽ hiển thị và đặt được trên cả hai nền tảng, kèm rating và review của khách có trên các nền tảng đối tác. Nhà cung cấp chỗ ở mở quyền truy cập này qua gói đăng ký PMS hằng năm.

## 2. Tính năng chức năng

### 2.1. Đăng ký tài khoản provider

Đăng ký **một tài khoản cho mỗi nhà cung cấp chỗ ở**. **Lễ tân (receptionist) dùng chính tài khoản đó**; không cần tài khoản nhân viên riêng. Chi tiết provider/cơ sở lưu trú thuộc về hồ sơ provider, **nằm ngoài form đăng ký**.

**Simplex**

| ID | Yêu cầu |
|---|---|
| PP-REG-S01 | Cho provider đăng ký chỉ với **email, số điện thoại, quốc gia, tên công ty, địa chỉ, mật khẩu và nhập lại mật khẩu**. **Tất cả các trường đều bắt buộc.** |
| PP-REG-S02 | Từ chối email đã đăng ký (trùng) trong subsystem này. |
| PP-REG-S03 | Gửi **email kích hoạt** kèm hướng dẫn. Chỉ cho đăng nhập bằng mật khẩu **sau khi tài khoản được kích hoạt**. |
| PP-REG-S04 | Quốc gia cư trú là **danh sách chọn**. Không đồng nhất nó với mã quốc gia của số điện thoại hay quốc gia của chỗ ở. |

**Bằng chứng bắt buộc:** Tạo được tài khoản hợp lệ với đủ trường bắt buộc; email trùng bị từ chối; quốc gia được chọn; đăng nhập mật khẩu bị từ chối trước khi kích hoạt và được phép sau khi kích hoạt.

**Medium**

| ID | Yêu cầu |
|---|---|
| PP-REG-M01 | Kiểm tra mật khẩu cục bộ: ít nhất **8 ký tự**, gồm **một chữ số, một ký tự đặc biệt và một chữ hoa**. |
| PP-REG-M02 | Kiểm tra email theo mẫu `local-part@domain`: **dưới 255 ký tự** và **đúng một `@`**. Local part chỉ cho phép chữ-số, gạch ngang và gạch dưới. Các nhãn (label) của domain cho phép cùng bộ ký tự đó và **ngăn cách bởi dấu chấm**; domain phải có **ít nhất một dấu chấm**. Từ chối các ký tự đặc biệt khác. |
| PP-REG-M03 | Kiểm tra số điện thoại: **mã quay số quốc tế hợp lệ** theo sau là các chữ số, **ít hơn 13 chữ số** sau mã đó; dùng cùng định dạng cho đăng nhập bằng số điện thoại. |

**Bằng chứng bắt buộc:** Giá trị không hợp lệ bị từ chối với thông báo rõ ràng trên UI **và** khi gửi request trực tiếp tới backend bỏ qua kiểm tra của frontend.

> 💡 *Ghi chú của người dịch:* PP không có ID riêng "kiểm tra ở cả frontend và backend" như CP-REG-M04, nhưng **bằng chứng bắt buộc** vẫn đòi backend từ chối request bỏ qua frontend → phải validate ở cả hai phía.

**Ultimo**

| ID | Yêu cầu |
|---|---|
| PP-REG-U01 | Hỗ trợ đăng ký bằng **một nhà cung cấp SSO** được chọn: Google, Microsoft hoặc Facebook. Dùng chính nhà cung cấp đó cho đăng nhập SSO. |
| PP-REG-U02 | Lưu hồ sơ tài khoản SSO bằng cách **hỏi bổ sung các trường bắt buộc không phải mật khẩu** còn thiếu trong bộ trường đăng ký được phép. Tài khoản SSO **không được có quyền mật khẩu cục bộ**. Không cần kiểm tra email khi đăng ký SSO. |
| PP-REG-U03 | Chọn và giải trình **shard key** cho tài khoản, lưu tài khoản mới vào đúng shard. Thiết kế việc đặt và định tuyến tài khoản nhất quán với Login để xác thực được provider đã đăng ký. |

**Bằng chứng bắt buộc:** SSO hỏi thông tin đăng ký còn thiếu và tạo tài khoản lưu bền, không có quyền mật khẩu cục bộ hay kiểm tra email cục bộ. Tài khoản được lưu ở đúng shard dự định, và key đã chọn hỗ trợ đăng nhập về sau.

### 2.2. Đăng nhập và quản lý phiên của provider

Tài khoản cục bộ có thể đăng nhập bằng email hoặc số điện thoại cộng mật khẩu. **JWE thay thế JWS ở Medium.** Xác thực SSO thành công ở Ultimo cũng phải trả cho frontend một **JWE do ứng dụng phát hành** chứa danh tính lấy từ nhà cung cấp SSO cùng user ID và role của ứng dụng. Cơ chế thu hồi bằng Redis và access/refresh của ứng dụng áp dụng cho cả tài khoản cục bộ và SSO ở cấp tương ứng.

**Simplex**

| ID | Yêu cầu |
|---|---|
| PP-LOGIN-S01 | Xác thực tài khoản cục bộ đã kích hoạt bằng email đã đăng ký **hoặc** số điện thoại đã đăng ký và mật khẩu, gồm thông tin mã quốc gia cho đăng nhập bằng số điện thoại. |
| PP-LOGIN-S02 | Trả cho frontend một **JWS đã ký** chứa thông tin danh tính, gồm user ID và role, sau khi xác thực cục bộ thành công. |

**Bằng chứng bắt buộc:** Cùng một tài khoản xác thực được bằng cả hai định danh, và JWS phát hành chứa danh tính đã ký như dự định.

**Medium** — Với xác thực cục bộ, JWE thay thế token JWS của Simplex.

| ID | Yêu cầu |
|---|---|
| PP-LOGIN-M01 | Phát hành **JWE** chứa thông tin danh tính đã **mã hóa** thay vì JWS sau khi đăng nhập cục bộ thành công. |
| PP-LOGIN-M02 | **Khóa tài khoản sau 5 lần đăng nhập sai trong 60 giây.** Gộp các lần thử qua email và số điện thoại vào **cùng một bộ đếm cấp tài khoản**; ghi lại thời gian khóa và chính sách khôi phục. |
| PP-LOGIN-M03 | Thu hồi/vô hiệu hóa JWE khi **logout hoặc hết hạn**. Từ chối truy cập bằng token đã thu hồi hoặc hết hạn. |
| PP-LOGIN-M04 | Dùng **một instance Redis riêng** để lưu và kiểm tra trạng thái thu hồi của JWE (không phải SSO) khi validate token. |

**Bằng chứng bắt buộc:** Đăng nhập cục bộ trả JWE; các lần sai trộn email/số điện thoại cùng chạm giới hạn; logout và hết hạn ngăn dùng lại token nhờ kiểm tra dựa trên Redis.

**Ultimo**

| ID | Yêu cầu |
|---|---|
| PP-LOGIN-U01 | Xác thực qua nhà cung cấp SSO đã chọn cho Đăng ký. Sau khi SSO thành công, backend phải phát hành **JWE của ứng dụng** chứa thông tin danh tính lấy từ nhà cung cấp, cùng user ID và role của ứng dụng, và trả JWE cho frontend. |
| PP-LOGIN-U02 | Với cả phiên cục bộ và SSO, dùng **Access Token ngắn hạn** và **Refresh Token dài hạn** để làm mới xác thực mà không phải nhập lại thông tin đăng nhập. Access Token mang danh tính người dùng phải dùng JWE. |
| PP-LOGIN-U03 | Định tuyến cả đăng nhập email và số điện thoại tới **đúng shard** của tài khoản trước khi truy vấn. **Không broadcast** hay dò tuần tự các shard không liên quan để tìm user. |
| PP-LOGIN-U04 | Với đăng nhập email, dùng **Redis ánh xạ email → shard ID** (tùy chọn kèm user ID); truy vấn shard đã chọn rồi mới kiểm tra thông tin đăng nhập. Ánh xạ định tuyến **không phải** là xác thực. |
| PP-LOGIN-U06 | Áp dụng **circuit breaker**: fail-fast các lời gọi tới đích Login không khả dụng khi mạch đang mở, thăm dò phục hồi và tiếp tục gửi request tới đích khỏe/đã phục hồi. Nếu không còn đích nào khỏe, trả về trạng thái **tạm thời không khả dụng có kiểm soát**. Phải phân biệt "sai thông tin đăng nhập" với "service không khả dụng"; **không bao giờ cấp quyền khi chưa xác thực**. |

**Bằng chứng bắt buộc:** SSO trả JWE của ứng dụng cho frontend; demo payload sau giải mã chứa danh tính từ nhà cung cấp cùng user ID và role. Làm mới phiên hoạt động cho tài khoản cục bộ và SSO; cả hai định danh đăng nhập cục bộ đến đúng shard không cần quét, kể cả khi cache định tuyến bị miss. Đích không khả dụng fail-fast với trạng thái không khả dụng có kiểm soát; khi phục hồi thì lời gọi hoạt động lại.

### 2.3. Quản lý hồ sơ provider

Quản lý **hồ sơ công khai** của nhà cung cấp chỗ ở. Hỗ trợ **4 loại provider: Resort, Hotel, Motel/Hostel và Homestay**.

| Cấp | ID | Yêu cầu |
|---|---|---|
| Simplex | PP-PROFILE-S01 | Cho provider đã xác thực xem và sửa thông tin tài khoản/liên hệ được phép, gồm quốc gia cư trú; lưu thay đổi và hiển thị giá trị đã lưu. Tôn trọng quy tắc kiểm tra, quy tắc danh tính hiện có và giới hạn không cho tài khoản SSO dùng mật khẩu cục bộ khi áp dụng. |
| Medium | PP-PROFILE-M01 | Cho upload và hiển thị **ảnh hồ sơ/logo của provider**, **tự động resize + nén** về kích thước hiển thị chuẩn do team định nghĩa. |
| Ultimo | PP-PROFILE-U01 | Lưu ngay thay đổi hồ sơ đã chấp nhận vào **shard phù hợp** và trả về tài khoản đã lưu ở lần truy xuất sau. |
| Ultimo | PP-PROFILE-U02 | Nếu một chỉnh sửa hợp lệ làm **thay đổi shard key thực tế và shard đích**, phải **di chuyển toàn bộ bản ghi tài khoản**. Truy xuất hồ sơ và đăng nhập email/số điện thoại vẫn phải tìm đúng nó; nếu không đổi shard thì cập nhật tại shard hiện tại. |

**Bằng chứng bắt buộc:** *Simplex* — chỉnh sửa được phép, gồm **quốc gia hoạt động**, được cập nhật đúng và vẫn tuân quy tắc danh tính cục bộ/SSO. *Medium* — ảnh upload được tự resize, nén và hiển thị. *Ultimo* — chỉnh sửa lưu ở đúng shard; chỉnh sửa làm đổi vị trí sẽ di chuyển tài khoản mà hồ sơ và đăng nhập vẫn hoạt động.

### 2.4. Tài nguyên phòng, hình ảnh và phân loại

Provider quản lý các **listing phòng của mình** và số lượng còn trống. **Provider Portal là chủ sở hữu authoritative của dữ liệu phòng.** Các team tự định nghĩa trường phòng/hồ sơ, quy tắc ngày/sức chứa, giới hạn ảnh, và hạn chế sửa/xóa liên quan tới booking. Giữ nguyên các reservation/booking đang active và các tham chiếu cần thiết.

**Simplex**

| ID | Yêu cầu |
|---|---|
| PP-ROOM-S01 | Cho provider đã xác thực tạo **nhiều chi nhánh (branch)**, mỗi chi nhánh là một cơ sở tại một địa chỉ cụ thể. **Thành phố và quốc gia của chi nhánh phải thuộc tiểu vùng được giao cho squad.** |
| PP-ROOM-S02 | Cho provider đã xác thực tạo **listing phòng cho một chi nhánh**. Mỗi listing là **một phòng kèm số lượng**. |
| PP-ROOM-S03 | Cho provider liệt kê/xem chi tiết phòng và cập nhật thông tin phòng và tình trạng trống được phép. |
| PP-ROOM-S04 | Cho phép xóa có phân quyền, tuân theo hạn chế liên quan tới booking, bằng cách **chuyển bản ghi phòng (được giữ lại) sang bảng archive riêng**. Giữ định danh và tham chiếu; xóa khỏi kho active và **loại kho archive khỏi các danh sách/tìm kiếm/truy vấn phòng active thông thường**. |
| PP-ROOM-S05 | Cho phép **nhiều ảnh cho mỗi phòng** và trả chúng kèm chi tiết phòng khi phù hợp. |
| PP-ROOM-S06 | Biểu diễn **4 tiện nghi phòng: Free Wifi, Kitchen, Washing Machine và Pets Allowed**. Giữ loại provider: Resort, Hotel, Motel/Hostel hoặc Home Stay. |

**Bằng chứng bắt buộc:** Provider tạo, đọc, sửa listing, ảnh và tiện nghi của mình. Bản ghi bị xóa chuyển sang kho archive, rời khỏi truy vấn active và giữ tham chiếu; thay đổi không được phân quyền bị từ chối.

**Medium**

| ID | Yêu cầu |
|---|---|
| PP-ROOM-M01 | Cho provider **thêm/bỏ gán tiện nghi/phân loại** cho phòng của mình, dùng **phân loại cố định của domain** thay vì tự tạo hệ thống tag tự do. |
| PP-ROOM-M02 | Truy xuất/hiển thị các bản ghi booking liên quan trong các danh sách quy trình đã định nghĩa, **hiển thị bản ghi pending mới nhận lên đầu**, và cho phép **archive** bản ghi đã chọn khỏi quy trình active trong khi vẫn giữ dữ liệu authoritative và tham chiếu. **Archive khác với hủy booking hay xóa phòng.** |

**Bằng chứng bắt buộc:** Sửa được phân loại phòng. Booking liên quan hiện đúng nhóm với pending mới nhất lên đầu, và archive quy trình vẫn giữ bản ghi.

**Ultimo** — Không có yêu cầu Ultimo cho tính năng này.

### 2.5. Dịch vụ tìm kiếm phòng cho Provider và Customer Portal

**Provider Portal triển khai tìm kiếm authoritative** trên các phòng mình sở hữu. Customer Portal cung cấp UI cho khách và sử dụng kết quả.

**Simplex**

| ID | Yêu cầu |
|---|---|
| PP-SEARCH-S01 | Cung cấp cho CP danh sách nhà cung cấp chỗ ở **có tên chứa từ khóa tìm kiếm**, và các phòng khớp **thành phố** và **loại provider** được chọn (Resort, Hotel, Hostel/Motel, Homestay). Hỗ trợ **từ khóa không phân biệt hoa thường** và **bộ lọc dịch vụ** với ít nhất 4 giá trị, ví dụ Free WiFi, Private Bathroom, Air-conditioning, Facilities for Disabled Guests. |
| PP-SEARCH-S02 | Trả về tóm tắt provider được phép và dữ liệu chi tiết partner cần, gồm số lượng áp dụng, icon provider, dịch vụ, rating, bình luận và các loại phòng cung cấp. **Không tiết lộ dữ liệu tài khoản riêng tư không liên quan.** |
| PP-SEARCH-S03 | Trả về listing phòng trống của một provider được chọn. Hiển thị **tên phòng, số lượng trống, giá mỗi đêm và ảnh**. |

**Bằng chứng bắt buộc:** Trả về đúng provider hoặc listing phòng phù hợp. Hành vi từ khóa/bộ lọc theo contract và loại bỏ dữ liệu riêng tư.

**Medium**

| ID | Yêu cầu |
|---|---|
| PP-SEARCH-M01 | Triển khai **Full-Text Search đa trường** qua API đã thống nhất và kết hợp với bộ lọc phòng và dịch vụ theo **ngữ nghĩa OR**. Ví dụ CP tìm "Single Bed Free WiFi Homestay" trả về mọi provider Homestay có Single Bed và Free WiFi. |
| PP-SEARCH-M02 | **Lazy load** các provider phù hợp; cách tương tác và kỹ thuật truy xuất do team chọn. |

**Bằng chứng bắt buộc:** FTS và bộ lọc kết hợp trả kết quả mong đợi; partner lazy load được kết quả và hiển thị phân loại.

**Ultimo**

| ID | Yêu cầu |
|---|---|
| PP-SEARCH-U01 | Dùng thông tin **shard key** để chỉ truy xuất từ shard hoặc tập shard **liên quan tới tiêu chí tìm kiếm**. Tránh truy vấn shard không liên quan để thu thập thông tin rating [nguyên văn gốc] cần thiết. |
| PP-SEARCH-U02 | Khi CP gửi **Kafka request**, trả về provider/listing được yêu cầu trên **một kênh Kafka response khác**, gắn với request đó. Hỗ trợ tích hợp này dù backend CP là modular monolith hay microservices. |

**Bằng chứng bắt buộc:** Tìm phòng end-to-end cho kết quả đúng từ các shard liên quan. **Không** thêm yêu cầu benchmark hay trình bày khả năng mở rộng riêng cho Search.

### 2.6. Reservation (Primary Resource), duyệt booking và kết quả tiền

**Provider Portal sở hữu việc lưu trữ reservation/booking và là team bên thụ hưởng (beneficiary).** Customer Portal là team bên trả tiền/khách hàng (payer), cung cấp thông tin khách, thành viên và phòng đã chọn. Khách hoặc lễ tân đều có thể hủy; **chỉ lễ tân, dùng tài khoản của provider, mới được duyệt**. Medium dùng **thanh toán trực tiếp** và **payout hoàn trả riêng từ provider sang khách**. **Escrow** ở Ultimo là phương án **thay thế** cho thanh toán trực tiếp của Medium.

**Simplex**

| ID | Yêu cầu |
|---|---|
| PP-BOOK-S01 | Cung cấp **service/API tạo booking** cho Customer Portal dùng và **lưu reservation authoritative**. Nhận thông tin khách và thành viên đi kèm request đặt phòng và lấy thông tin order cần thiết từ Customer Portal. Cung cấp thông tin provider và **thời gian booking** cần để xác định điều kiện review nhà cung cấp chỗ ở. |
| PP-BOOK-S02 | **Giữ (reserve) các phòng được yêu cầu** trong khi chờ lễ tân duyệt, **không tự hết hạn**. Ép **số phòng yêu cầu ≤ người lớn + trẻ em**; phối hợp việc provider hủy booking với CP. |
| PP-MONEY-S01 | Hoàn tất hoặc hủy **transaction order mô phỏng** do CP phát hành, **không qua bên thanh toán thứ ba**. Cung cấp chức năng **duyệt booking chỉ cho lễ tân** và cho phép khách/lễ tân hủy. **Thông báo cho CP** khi phòng được đặt hoặc bị hủy, và trả về kết quả cần cho email xác nhận gửi khách của CP. |

**Bằng chứng bắt buộc:** PP lưu và giữ phòng theo request; chỉ lễ tân duyệt được; hủy được hỗ trợ ở cả phía khách và lễ tân. Bên thụ hưởng hoàn tất/hủy order mô phỏng của bên trả tiền và demo được cả hai trách nhiệm thông báo.

**Medium**

| ID | Yêu cầu |
|---|---|
| PP-MONEY-M01 | Hỗ trợ **thanh toán trực tiếp khách → provider** qua **sandbox thanh toán bên thứ ba**. CP **chỉ gửi booking order sau khi thanh toán thành công**. Nhận tham chiếu thanh toán thành công, rồi giữ booking chờ lễ tân review. **Duyệt sẽ xác nhận booking mà không thu tiền khách lần nữa.** |
| PP-MONEY-M02 | Khi lễ tân hoặc khách có quyền hủy một booking đã thanh toán, hủy reservation và cho provider phát hành **một payout/transfer sandbox riêng** từ tài khoản thanh toán của provider sang khách. Khoản chi này trả lại tiền cho khách; nó **tách biệt với khoản thanh toán gốc** và **không phải** thao tác refund-API của khoản thanh toán gốc. Không yêu cầu số dư khách/provider hay tích hợp ngân hàng thật. |
| PP-MONEY-M03 | Báo kết quả xác nhận/hủy booking thực và **trạng thái payout hoàn trả** cho Customer Portal để hiển thị cho khách và thông báo hủy thời gian thực. Phân biệt **booking đã hủy** với payout hoàn trả **pending, thất bại hoặc thành công**. Báo nguyên nhân lỗi của nhà cung cấp thanh toán khi có, và giữ tham chiếu của khoản thanh toán gốc và payout hoàn trả sau khi hủy. |

**Bằng chứng bắt buộc:** Thanh toán sandbox trực tiếp khách → provider thành công diễn ra trước booking order. Lễ tân duyệt không thu tiền lần hai. Hủy booking đã thanh toán sẽ giải phóng reservation và tạo một payout provider → khách riêng với tham chiếu riêng. Customer Portal nhận kết quả hủy và payout thực, kể cả payout pending hoặc thất bại.

**Ultimo** — Ultimo yêu cầu **dự phòng (redundancy) cho booking service** và **thanh toán Escrow**. Khi được chọn, escrow thay thế quy trình thanh toán trực tiếp + payout hoàn trả riêng của Medium cho các booking liên quan.

| ID | Yêu cầu |
|---|---|
| PP-BOOK-U01 | Cung cấp **ít nhất một instance dự phòng** của booking service PP. Nếu booking service chính lỗi, **tự động chuyển** booking request từ **cả frontend Provider Portal và subsystem Customer Portal** sang instance dự phòng khả dụng **qua các điểm vào bình thường của chúng**. Instance dự phòng phải tiếp tục phục vụ thao tác booking với dữ liệu booking cần thiết và request/response tương thích. |
| PP-ROOM-U02 *(ID gốc, nằm trong bảng booking)* | Khi CP gửi **Kafka request**, trả về provider/listing được yêu cầu trên kênh response gắn với request đó. Hỗ trợ tích hợp này dù backend CP là modular monolith hay microservices. |
| PP-MONEY-U01 | Triển khai luồng thanh toán sandbox kiểu **escrow** với CP. Escrow nghĩa là bên thứ ba giữ tiền của khách cho đến khi các điều kiện giải ngân đã thống nhất được thỏa. Có **5 thao tác**: <br>1/ **Authorize** — giữ một khoản trên phương thức thanh toán của khách; chưa capture. <br>2/ **Capture** — thu khoản đã authorize từ khách. <br>3/ **Release/Transfer** — chuyển tiền đã capture cho provider (nếu tích hợp thanh toán hỗ trợ). <br>4/ **Payout** — chuyển tiền từ tài khoản nhà cung cấp thanh toán sang tài khoản ngân hàng. <br>5/ **Refund** — trả lại khoản đã capture cho khách. <br><br>CP authorize và capture trước khi bên thụ hưởng review. **Giữ tiền đã capture đến khi lễ tân duyệt**, rồi release/transfer cho provider mà **không thu tiền khách lần nữa**. Khi hủy, **PP khởi tạo việc trả lại khoản đang giữ** cho khách và báo kết quả thực. Luồng tùy chọn này thay thế thanh toán trực tiếp và payout hoàn trả riêng của Medium cho các booking dùng escrow. |

**Bằng chứng bắt buộc:** Làm booking service chính không khả dụng và demo request thành công từ **cả frontend Provider Portal và Customer Portal** qua instance dự phòng. Nếu triển khai escrow, demo tiền được giữ, duyệt/release và kết quả hủy/trả lại. **Dự phòng booking service là bắt buộc ở Ultimo.**

```mermaid
flowchart LR
    subgraph S["Simplex"]
        S1["CP phát order mô phỏng"] --> S2["PP giữ phòng<br/>chờ lễ tân duyệt"] --> S3["PP hoàn tất / hủy<br/>+ báo CP"]
    end
    subgraph M["Medium"]
        M1["Khách trả trực tiếp<br/>qua sandbox"] --> M2["CP gửi order<br/>kèm payment ref"] --> M3["Lễ tân duyệt<br/>(không thu lần 2)"]
        M3 -. "Hủy" .-> M4["Provider payout<br/>riêng cho khách"]
    end
    subgraph U["Ultimo (escrow)"]
        U1["Authorize + Capture<br/>(CP)"] --> U2["Giữ tiền<br/>(held)"] --> U3["Duyệt → Release<br/>cho provider"]
        U2 -. "Hủy" .-> U4["PP trả lại<br/>khoản đang giữ"]
    end
    style S fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style M fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style U fill:#ebdef0,stroke:#7D3C98,color:#1a1a1a
```

### 2.7. Review của nhà cung cấp chỗ ở và thống kê rating theo yêu cầu

**CP sở hữu review** về nhà cung cấp chỗ ở **nói chung** và **tính thống kê cấp provider**. Review không nhắm tới từng phòng; "Room" chỉ là một hạng mục con của rating khi được triển khai. Khách có thể review **từ ngày đầu tiên của kỳ lưu trú đã đặt**, dùng thông tin booking eligibility của PP. Hiển thị rating **không cần cập nhật thời gian thực**. Các team tự định nghĩa thước đo thống kê và mẫu số phần trăm, cho phép chọn 0, 1 hoặc cả 2 lựa chọn soạn sẵn.

**Simplex**

| ID | Yêu cầu |
|---|---|
| PP-RATING-S01 | Truy xuất và hiển thị **thống kê rating Overall và bình luận** do CP cung cấp cho provider được chọn. Overall nhập độc lập theo thang 1–5 và không có lựa chọn feedback soạn sẵn. **Dùng thống kê do partner tính**, không tự tính lại kết quả authoritative trong PP. |

**Bằng chứng bắt buộc:** Provider thấy thống kê Overall của đúng tài khoản nhà cung cấp chỗ ở. Thông tin booking xác định provider và hỗ trợ điều kiện review từ ngày đầu của khách; không cần review theo từng phòng.

**Medium** — Mở rộng thống kê cấp provider sang các rating hạng mục con và lựa chọn feedback soạn sẵn của chúng.

| ID | Yêu cầu |
|---|---|
| PP-RATING-M01 | Truy xuất và hiển thị thống kê rating cấp provider cho **Service, Friendliness và Room**, cùng **số lượng/phần trăm cho từng lựa chọn feedback soạn sẵn**. Mỗi hạng mục con thang 1–5 với hai lựa chọn cho mỗi nhóm sao: 1–2, 3 và 4–5 sao. Khách có thể chọn 0, 1 hoặc cả hai lựa chọn phù hợp. Overall không có lựa chọn soạn sẵn. Dùng kết quả CP đã tính cho số lượng rating overall và phần trăm từng feedback soạn sẵn. **PP không được tự tính các thống kê này.** |

**Bằng chứng bắt buộc:** Thống kê hạng mục con và số lượng/phần trăm lựa chọn soạn sẵn của provider được chọn khớp với dữ liệu Customer Portal trả về, kể cả review không chọn lựa chọn soạn sẵn nào. Không cần tổng hợp theo phòng hay cập nhật thời gian thực.

**Ultimo**

| ID | Yêu cầu |
|---|---|
| PP-RATING-U01 | Gửi **Kafka request on-demand** tới Customer Portal, xác định nhà cung cấp chỗ ở và các thống kê rating Overall/hạng mục con và số lượng rating cần, gồm số lượng và phần trăm lựa chọn soạn sẵn khi áp dụng. **Nhận response tương ứng trên một kênh Kafka nhận khác.** Contract này hỗ trợ partner triển khai modular monolith hoặc microservice. |
| PP-RATING-U02 | Hiển thị thống kê trả về và **gửi lại Kafka request thất bại** theo chính sách tích hợp. Không yêu cầu event tự động khi rating thay đổi, đồng bộ review thời gian thực hay push thống kê liên tục. |

**Bằng chứng bắt buộc:** Lễ tân yêu cầu thống kê cấp provider, nhận Kafka response tương ứng và hiển thị; request thất bại được gửi lại. Chỉnh sửa review ảnh hưởng tới kết quả các lần yêu cầu sau theo quy tắc thống kê đã thống nhất. Không có push rating thời gian thực tự phát.

### 2.8. Gói giảm giá Premium và chọn chính sách cho phòng

Lễ tân quản lý giảm giá qua **tài khoản duy nhất của provider**. Thuật ngữ **Premium** được dùng nhất quán; không có hạng Platinum hay hạng thành viên không chuẩn nào khác.

**Simplex**

| ID | Yêu cầu |
|---|---|
| PP-DISCOUNT-S01 | Cho lễ tân định nghĩa **nhiều gói giảm giá** và **chọn chính sách áp dụng cho từng listing phòng**. Chính sách đã chọn có lợi cho **khách Premium** và có hiệu lực **cho đến khi chương trình giảm giá đó bị hủy**. |
| PP-DISCOUNT-S02 | Lấy thông tin thành viên/order liên quan của khách từ Customer Portal và cung cấp thông tin chính sách phòng đã chọn cần cho booking/thanh toán. Các team ghi lại **cách tính, thời điểm xét điều kiện và ảnh hưởng của việc đổi/hủy chính sách lên booking hiện có**. |

**Bằng chứng bắt buộc:** Provider định nghĩa gói, gán chính sách cho phòng và hủy chương trình; booking đủ điều kiện dùng chính sách đã thống nhất, **không tự tạo chương trình giảm giá theo từng booking**.

**Medium / Ultimo** — Không có tính năng bổ sung cho nhóm này.

### 2.9. Gói PMS trả phí của provider và truy cập liên nền tảng

Mỗi nhà cung cấp chỗ ở đăng ký trả **200 USD/năm** để truy cập dữ liệu khách và phòng từ bất kỳ nền tảng đối tác nào. Gói này **khác với gói Premium của khách**. Hai squad tích hợp thống nhất trường PMS, định danh, thao tác được phân quyền và trách nhiệm triển khai trong contract; các yêu cầu tích hợp kỹ thuật chung vẫn áp dụng.

**Simplex**

| ID | Yêu cầu |
|---|---|
| PP-PMS-S01 | Hỗ trợ **gói đăng ký PMS 200 USD/năm** của provider qua tích hợp thanh toán bên thứ ba đã chọn. Các squad tích hợp ghi lại quyền sở hữu thanh toán/dịch vụ và cách triển khai quyền truy cập của provider. **Lưu và hiển thị trạng thái đăng ký và thời hạn hiệu lực** trên trang hồ sơ. |

**Bằng chứng bắt buộc:** Thanh toán thành công kích hoạt quyền lợi năm và trạng thái hiển thị của provider; truy cập dữ liệu không được phân quyền/không có quyền lợi bị từ chối; các trường và thao tác dùng chung khớp với contract giữa hai squad.

**Medium** — Không có tính năng bổ sung cho nhóm này.

**Ultimo**

| ID | Yêu cầu |
|---|---|
| PP-PMS-S02 *(ID gốc, nằm ở mục Ultimo)* | Chỉ cho phép các thao tác khách/phòng liên nền tảng đã thống nhất **khi gói membership premium [nguyên văn] còn hiệu lực**. Quyền truy cập bao gồm mọi nền tảng đối tác trong phạm vi phân quyền và dữ liệu mà các squad đã thống nhất. |

#### 💡 Giải thích: "PMS dùng chung" là gì? *(ghi chú của người dịch, không có trong bản gốc)*

**Một câu:** PMS là một **kho dữ liệu phòng/khách dùng chung giữa nhiều squad**. Nhờ nó, phòng do squad này đăng có thể được khách của squad khác tìm thấy và đặt, giống như phòng tạo trên Booking.com cũng hiện trên Agoda.

| Câu hỏi | Trả lời (theo tài liệu) | Nguồn |
|---|---|---|
| Vì sao cần? | Mỗi squad là một "RoomScanner" riêng (CP + PP) và chỉ phục vụ **một tiểu vùng**. Không có PMS thì các RoomScanner bị cô lập; PMS nối chúng lại | Common §1, PP §1 |
| Ai dùng chung? | Cả hai team trong squad **và** (các) squad đối tác | DEP-U05 |
| Chia sẻ gì? | Các phòng được đăng để chia sẻ liên nền tảng, kèm rating/review; chỉ những trường và thao tác mà **các squad đã thống nhất** | PP §1, §3 |
| Provider được gì? | Trả **200 USD/năm** để truy cập dữ liệu khách và phòng từ nền tảng đối tác. Gói này khác với gói Premium 100 USD của khách | 2.9, PP-PMS-S01 |
| Giao tiếp bằng gì? | Ở Ultimo, giao tiếp với hệ sinh thái khác qua PMS bằng message broker (Kafka) | BE-U09 |
| Chạy ở đâu? | Ở Ultimo là **Máy 5** riêng (PMS + DB/cache), bắt buộc dùng chung | DEP-U05 |
| Ai xây PMS, schema ra sao? | **Không giao cho team/squad cụ thể nào.** Chỉ nói: các squad **cùng phát triển** PMS (M2 overview: *"Collaboration between Squads are required to develop a Property Management System"*); hai squad tích hợp tự thống nhất trường, định danh, thao tác được phép và **trách nhiệm triển khai** (*"implementation responsibility"*, *"implementation ownership agreed by the two integrating squads"*). Trong squad, phía nối với PMS chủ yếu là PP (PP-PMS-S01/S02, BE-U09); CP chỉ cung cấp các trường khách/order đã thống nhất | 2.9, PP-PMS-S01, PP §3, CP §3, M2 overview |

```mermaid
flowchart LR
    subgraph A["Squad A · Đông Nam Á (RoomScanner A)"]
        CPA["Customer Portal A"]
        PPA["Provider Portal A"]
    end
    subgraph B["Squad B · Tây Âu (RoomScanner B)"]
        CPB["Customer Portal B"]
        PPB["Provider Portal B"]
    end
    PMS[("PMS dùng chung<br/>phòng + review được chia sẻ")]
    PPA -- "đăng phòng chia sẻ<br/>(provider có gói 200 USD)" --> PMS
    PPB -- "đăng phòng chia sẻ" --> PMS
    PMS -- "phòng của Squad A" --> CPB
    PMS -- "phòng của Squad B" --> CPA
    style PMS fill:#7D3C98,stroke:#4A235A,color:#ffffff
    style A fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style B fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

**Ví dụ:** Khách sạn ở Đà Nẵng đăng ký trên Provider Portal của Squad A, trả 200 USD/năm và đánh dấu một phòng là "chia sẻ". Một khách ở Pháp dùng Customer Portal của Squad B vẫn tìm thấy phòng đó, kèm rating, và đặt được. Khi gói PMS hết hạn, các thao tác liên nền tảng bị chặn (PP-PMS-S02).

**Phần nhóm phải tự chốt với squad đối tác:** ai xây và vận hành PMS; PMS lưu **bản sao** dữ liệu hay chỉ **chuyển tiếp** request về PP gốc; booking phòng chia sẻ thì PP nào giữ reservation; định danh chung cho phòng/khách giữa hai squad.

### 2.10. Công bố thông báo sự kiện khu vực

**Customer Portal sở hữu quản trị sự kiện và favorite từng sự kiện. CP tạo topic; Provider Portal publish; Customer Portal consume và hiển thị.** Quyền lợi chỉ dành cho **Premium đang hiệu lực**. Việc này khác với request thống kê rating.

**Simplex**

| ID | Yêu cầu |
|---|---|
| PP-EVENT-S01 | Dùng thông tin sự kiện và thành phố đã thống nhất với partner cho việc phối hợp thông báo sự kiện. **Provider Portal không đảm nhận quản trị sự kiện hay favorite của khách.** |
| PP-EVENT-S02 | Phản hồi CP **qua REST API** với **hai provider có rating cao nhất** tại Thành phố của sự kiện được favorite. Với mỗi provider, cung cấp **giá mỗi đêm, URL logo, loại, tên, rating overall và tên nhà cung cấp chỗ ở**. |

**Bằng chứng bắt buộc:** Contract với partner phân biệt quyền sở hữu sự kiện/topic của CP với trách nhiệm publish của PP.

**Medium**

| ID | Yêu cầu |
|---|---|
| PP-EVENT-M01 | Phản hồi CP **qua socket message thời gian thực** với hai provider có rating cao nhất tại Thành phố của sự kiện được favorite. |

**Ultimo**

| ID | Yêu cầu |
|---|---|
| PP-EVENT-U01 | **Publish** message thông báo sự kiện khu vực lên **Kafka topic do CP tạo**, gồm thông tin sự kiện, địa điểm và hai provider có rating cao nhất. |
| PP-EVENT-U02 | Phối hợp publish và giao nhận với Customer Portal để **thông báo ngay** khi sự kiện đang diễn ra hoặc được favorite trong vòng hai tháng trước khi bắt đầu; **thông báo các favorite sớm hơn vào mốc hai tháng trước sự kiện**. Customer Portal chỉ consume/hiển thị cho khách Premium đang hiệu lực đã favorite sự kiện. |

**Bằng chứng bắt buộc:** PP publish lên topic do CP tạo; partner nhận thông tin/link tìm kiếm cần thiết và hiển thị cho đúng người nhận Premium vào đúng thời điểm (ngay lập tức / mốc hai tháng) đã xác nhận.

| Cấp | Kênh PP trả gợi ý top 2 provider |
|---|---|
| Simplex | REST API |
| Medium | Socket message thời gian thực |
| Ultimo | Publish lên Kafka topic do CP tạo |

## 3. Trách nhiệm trao đổi giữa các subsystem

Dùng bảng trách nhiệm sau để thống nhất API contract với partner. Quy tắc riêng của từng tính năng và giao thức tích hợp đã chọn áp dụng cho từng trao đổi.

| Trao đổi | PP cung cấp (Provides) | PP sử dụng (Consumes) | Partner |
|---|---|---|---|
| Tìm kiếm phòng, danh mục và tình trạng trống | Tóm tắt/chi tiết phòng và provider phù hợp (authoritative), số lượng, ảnh, tiện nghi và truy xuất FTS trên shard liên quan | Tiêu chí tìm kiếm của khách từ CP và ngữ cảnh provider/phòng/truy vấn liên quan | Customer Portal |
| Reservation, điều kiện của khách và kết quả booking | Dịch vụ và tham chiếu booking/reservation authoritative, điều kiện review nhà cung cấp chỗ ở, quyết định của lễ tân, kết quả hủy và tồn kho; ở Ultimo, booking request tiếp tục qua service dự phòng khi service chính lỗi | Thông tin khách, thành viên liên quan, phòng đã chọn, số lượng, số khách và chi tiết booking đã thống nhất từ CP | Customer Portal |
| Đơn tiền và trạng thái | Duyệt/hủy booking của lễ tân và trạng thái thực của payout hoàn trả riêng của provider ở Medium; Escrow được triển khai ở Ultimo | Xác nhận và tham chiếu thanh toán sandbox khách → provider **trước** booking order ở Medium, cộng yêu cầu hủy có quyền của khách. Với escrow Ultimo, nhận tham chiếu khoản đã capture-đang giữ trước khi bên thụ hưởng review | Customer Portal |
| Review và thống kê rating | Kafka request thống kê on-demand xác định provider và phạm vi đã thống nhất, có correlation request/response; không cần push rating thời gian thực | Review nhà cung cấp chỗ ở do CP sở hữu và thống kê cấp provider do partner tính, với điểm Overall/hạng mục con, số lượng rating và số lượng/phần trăm lựa chọn soạn sẵn | Customer Portal |
| Giảm giá Premium | Gói đã định nghĩa, dữ liệu chính sách phòng đã chọn và cách tính/điều kiện đã thống nhất | Thông tin thành viên và order liên quan của khách từ CP | Customer Portal |
| Thông báo sự kiện khu vực | Publish thông báo qua Kafka với thông tin/địa điểm sự kiện và link tìm phòng theo thành phố sự kiện của CP vào thời điểm đã thống nhất | Chi tiết sự kiện do CP quản trị, định danh topic và thông tin phối hợp; CP sở hữu favorite và hiển thị | Customer Portal |
| PMS liên hệ sinh thái | Quyền lợi provider đã phân quyền và chỉ các thao tác/dữ liệu phòng/khách mà squad đã thống nhất; quyền sở hữu triển khai do hai squad tích hợp thống nhất | Dữ liệu được phân quyền từ bất kỳ nền tảng đối tác nào qua PMS dùng chung theo contract giữa hai squad | Customer Portal, (các) Squad đối tác và PMS dùng chung |

## Tổng hợp nhanh theo cấp

Bảng tra nhanh (do người dịch tổng hợp, không có trong bản gốc) — số ID mỗi nhóm tính năng theo cấp:

| Nhóm tính năng | Simplex | Medium | Ultimo |
|---|---|---|---|
| 2.1 Đăng ký | 4 | 3 | 3 |
| 2.2 Đăng nhập | 2 | 4 | 5 |
| 2.3 Hồ sơ | 1 | 1 | 2 |
| 2.4 Phòng | 6 | 2 | — |
| 2.5 Tìm kiếm | 3 | 2 | 2 |
| 2.6 Booking / tiền | 3 | 3 | 3 |
| 2.7 Rating | 1 | 1 | 2 |
| 2.8 Giảm giá | 2 | — | — |
| 2.9 PMS | 1 | — | 1 |
| 2.10 Sự kiện | 2 | 1 | 2 |

## Các điểm bất thường trong bản gốc

Ghi lại để nhóm hỏi lại giảng viên hoặc chốt trong API contract — **không phải lỗi dịch**:

| Vị trí | Bất thường | Gợi ý xử lý |
|---|---|---|
| PP-LOGIN | Không có PP-LOGIN-U05 (nhảy từ U04 sang U06) | Giữ nguyên ID khi trích dẫn |
| PP-ROOM-U02 | Nằm trong bảng Ultimo của **booking (2.6.3)**, nội dung gần trùng PP-SEARCH-U02; trong khi 2.4.3 ghi "không có Ultimo" | Xử lý cùng PP-SEARCH-U02 (Kafka request/response cho search) |
| PP-SEARCH-U01 | Nói "thu thập thông tin rating" trong mục Search | Hiểu là thông tin tìm kiếm |
| PP-PMS-S02 | Mang hậu tố **S** nhưng nằm ở mục **Ultimo**; nói "premium membership" thay vì gói PMS | Coi là yêu cầu Ultimo, điều kiện là gói **PMS** còn hiệu lực |
| PP-SEARCH-S01 | Liệt kê "room category (Resort, Hotel…)" — đây là loại provider, còn CP SRS nói loại phòng là Bunk/Single-Twin/Double | Chốt trong API contract cả hai loại phân loại |
| Bộ lọc dịch vụ | Search dùng Free WiFi, Private Bathroom, Air-conditioning, Disabled Facilities; còn PP-ROOM-S06 dùng Free Wifi, Kitchen, Washing Machine, Pets Allowed | Thống nhất một danh mục tiện nghi chung trong data model |
| 2.1 vs PP-REG-S04 | Form provider có "country"; S04 lại nói "country of residence" | Giữ là danh sách chọn, tách khỏi quốc gia của chi nhánh |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/vi/00-index|Bản dịch tiếng Việt — Mục lục]]
- [[assignment-requirements/vi/02-customer-portal-srs-vi|Customer Portal SRS (VI)]] — phía đối ứng của mọi trao đổi ở Mục 3
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[technical-documents/00-index|Technical Documents]]
