---
tags: [assignment-requirements, translation, vi, common-requirements, pps]
aliases: [Common Requirements VI, Yêu cầu chung tiếng Việt]
---
# 📘 RoomScanner - Đặc tả Yêu cầu Kỹ thuật Chung (bản tiếng Việt)

> [!abstract] Tóm tắt
> Bản dịch tiếng Việt của `CommonRequirements_v1.0.pdf`: yêu cầu chung cho cả squad về Milestone 1/2, C4, teamwork, kiến trúc backend/frontend, deployment, tích hợp và mức phạt. Bản dịch chỉ để đọc hiểu - **khi chấm điểm/đối chiếu, PDF tiếng Anh là nguồn chính thức**. Mã ID (M1-D01, BE-M07…) giữ nguyên để tra cứu chéo.

**Điều hướng:** [[assignment-requirements/vi/00-index|🏠 Bản dịch tiếng Việt]] · Next → [[assignment-requirements/vi/02-customer-portal-srs-vi|Customer Portal SRS]] · Nguồn: [CommonRequirements_v1.0.pdf](../CommonRequirements_v1.0.pdf)

**Ngày nộp:** Milestone 1 — **18:00 ngày 4/12/2026** · Milestone 2 — **18:00 ngày 13/1/2027**

## 📑 Mục lục

| # | Mục |
|---|---|
| 0 | [[#0. Thuật ngữ giữ nguyên]] |
| 0.1 | [[#0.1. 💡 Giải thích Simplex / Medium / Ultimo *(ghi chú của người dịch)*\|Giải thích Simplex / Medium / Ultimo]] |
| 1 | [[#1. Mục đích và phạm vi]] |
| 2 | [[#2. Milestone 1 — Thiết kế và thuyết trình]] |
| 2.1 | [[#2.1. Sơ đồ C4]] |
| 3 | [[#3. Milestone 2 — Triển khai và thuyết trình]] |
| 4 | [[#4. Teamwork và đóng góp]] |
| 4.1 | [[#4.1. Các cột (stage) trên Project Board]] |
| 4.2 | [[#4.2. Simplex — Quy trình, hồ sơ và đóng góp]] |
| 4.3 | [[#4.3. Medium — Hồ sơ đúng hạn và hợp đồng có kiểu dữ liệu]] |
| 4.4 | [[#4.4. Ultimo — Definition of Done và kỷ luật Board]] |
| 4.5 | [[#4.5. Bằng chứng nộp bài và đóng góp]] |
| 5 | [[#5. Kiến trúc và công nghệ]] |
| 5.1–5.3 | [[#5.1. Backend Simplex — N-Tier]] · [[#5.2. Backend Medium — Modular Monolith]] · [[#5.3. Backend Ultimo — Microservices]] |
| 5.4–5.7 | [[#5.4. Quy tắc tầng Frontend (áp dụng mọi cấp)]] · [[#5.5. Frontend Simplex — N-Tier]] · [[#5.6. Frontend Medium — Component được module hóa]] · [[#5.7. Frontend Ultimo — Headless Component]] |
| 6 | [[#6. Deployment]] |
| 7 | [[#7. Tích hợp hệ thống]] |
| 8 | [[#8. Mức phạt]] |

---

## 0. Thuật ngữ giữ nguyên

Các thuật ngữ sau được giữ tiếng Anh trong bản dịch vì là tên cấp độ/khái niệm kỹ thuật được chấm theo đúng chữ:

| Thuật ngữ                            | Nghĩa trong tài liệu                                                                                                                                                                                                                                                                |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Simplex / Medium / Ultimo**        | Ba cấp độ yêu cầu (cơ bản → trung bình → nâng cao). Cấp cao hơn có thể **thay thế** cách làm của cấp thấp, không nhất thiết cộng dồn.                                                                                                                                               |
| **Squad / Team**                     | Squad = 2 team (4–5 SV/team). Một team làm Customer Portal (CP), team còn lại làm Provider Portal (PP).                                                                                                                                                                             |
| **Provider / Customer** (người dùng) | **Provider** = nhà cung cấp chỗ ở cho thuê phòng (Resort, Hotel, Motel/Hostel, Homestay); 1 tài khoản/provider, do **lễ tân** dùng; có nhiều chi nhánh → phòng. **Customer** = khách du lịch tìm và đặt phòng (Standard hoặc Premium). CP còn có **admin** quản lý sự kiện khu vực. |
| **Host / Partner**                   | Host = subsystem của team đang được chấm; <br>Partner = subsystem của team còn lại trong cùng squad.                                                                                                                                                                                |
| **PMS** (Property Management System) | Hệ thống quản lý chỗ ở dùng chung giữa các squad (tính năng nâng cao, liên hệ sinh thái).                                                                                                                                                                                           |
| **Primary Resource**                 | Tài nguyên chính do subsystem sở hữu (CP: review/rating; PP: reservation/booking).                                                                                                                                                                                                  |
| **API contract**                     | Hợp đồng API giữa 2 team, lưu ở repository riêng trong GitHub Organization của squad.                                                                                                                                                                                               |
| **Definition of Done (DoD)**         | Danh sách checkbox điều kiện hoàn thành của một task.                                                                                                                                                                                                                               |

### 0.1. 💡 Giải thích Simplex / Medium / Ultimo *(ghi chú của người dịch)*

**Một câu:** đây là **3 nấc độ khó**: cơ bản, trung bình, nâng cao. Chúng áp dụng riêng cho **từng tính năng** và **từng mảng kiến trúc**. Nấc đạt được quyết định nhóm rơi vào **dải điểm** nào của rubric.

**Liên hệ với điểm (rubric M1, mục Functional và Architecture):**

| Đạt tới | Dải rubric |
|---|---|
| Đủ Simplex | Sufficient |
| Đủ Simplex + Medium | Good |
| Đủ cả 3 cấp (kể cả edge case) | Excellent |

**Các mảng chọn cấp độc lập với nhau** (ví dụ backend Ultimo có thể đi với frontend Medium, BE theo §5):

| Mảng | Simplex | Medium | Ultimo |
|---|---|---|---|
| Backend (§5.1–5.3) | N-Tier | Modular Monolith + DTO + sharding + Redis cache | Microservices + Kafka + API Gateway + Service Discovery + circuit breaker |
| Frontend (§5.5–5.7) | N-Tier (Page/Component/Hook/Service) | Component module hóa, tái sử dụng | Headless component |
| Deployment (§6) | 1 máy | Nhiều máy, Docker hóa | ≥ 5 máy/team theo phân bổ |
| Tích hợp (§7) | Được dùng mock partner | REST với partner thật, có xác thực | Kafka request/response |
| Teamwork (§4) | API contract trừu tượng, stand-up | Contract có kiểu JSON, reviewer cùng owner | DoD checkbox, < 10% task Done không hợp lệ, ví dụ JSON |

**Hai kiểu "lên cấp" - đây là chỗ dễ hiểu nhầm nhất:**

| Kiểu          | Ý nghĩa                                      | Ví dụ                                                                                                                                                                                      |
| ------------- | -------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Cộng thêm** | Cấp cao giữ những gì cấp thấp có và làm thêm | Đăng ký: Simplex tạo tài khoản → Medium **thêm** validate password/email/phone → Ultimo **thêm** SSO + shard                                                                               |
| **Thay thế**  | Cấp cao bỏ cách làm cũ, chỉ cần demo bản mới | Token: JWS → **JWE thay JWS**. Thanh toán: mô phỏng → sandbox trực tiếp → **escrow thay** trực tiếp. Kênh gợi ý sự kiện: REST → Socket → Kafka. Backend: N-Tier → Monolith → Microservices |

Bản gốc nói rõ: *"Preserve applicable behavior when refining a feature. Where a higher tier replaces an implementation, demonstrate the replacement rather than both versions."*

**Ví dụ trọn một tính năng - Đăng nhập PP (§2.2 PP SRS):**

| Cấp | Phải có |
|---|---|
| Simplex | Đăng nhập email **hoặc** số điện thoại + mật khẩu → trả **JWS** |
| Medium | **JWE thay JWS**; khóa sau 5 lần sai/60 giây; logout/hết hạn thì thu hồi token bằng Redis |
| Ultimo | + SSO; access token/refresh token; định tuyến đúng shard không quét; circuit breaker cho Login |

## 1. Mục đích và phạm vi

Tài liệu này định nghĩa các milestone thiết kế và triển khai, cùng yêu cầu về đóng góp, teamwork, kiến trúc và deployment áp dụng cho một team. Dùng nó để lập kế hoạch dự án và chuẩn bị bằng chứng cho việc chấm điểm.

Trong dự án này, squad của bạn sẽ phát triển một **Nền tảng Customer Portal tên RoomScanner** cho phép đặt chỗ lưu trú khi du lịch tại một quốc gia cụ thể. Mỗi squad được giao một **tiểu vùng** (ví dụ: Đông Nam Á, Tây Âu) và phải chọn **ít nhất hai quốc gia** để cung cấp dịch vụ đặt phòng; các nhà cung cấp chỗ ở (accommodation provider) cung cấp phòng tại các địa điểm trong quốc gia đó.

RoomScanner có hai subsystem: **Customer Portal (CP)** và **Provider Portal (PP)** là hai subsystem riêng biệt tạo thành hệ sinh thái của một squad. Mỗi team chịu trách nhiệm phát triển một subsystem. SRS của mỗi subsystem nằm trong file riêng. Một yêu cầu nâng cao là cung cấp **các thao tác liên hệ sinh thái (cross-ecosystem)** với một **PMS dùng chung** để lưu các chỗ ở có thể đặt bởi tất cả các RoomScanner tham gia từ (các) squad khác. Ví dụ thực tế: một phòng được tạo trên Booking.com thì cũng hiển thị và đặt được trên Agoda.

Các nhóm tính năng bên dưới áp dụng các mẫu độ phức tạp đã được duyệt cho vai trò nghiệp vụ của chúng. **Không có quy tắc chung rằng mọi cấp đều cộng dồn**: định dạng token, mô phỏng thanh toán và kiểu kiến trúc có những thay thế được nêu rõ.

Với các chi tiết triển khai không được quy định, các team **tự ghi lại** các trường dữ liệu, phạm vi truy cập, tiêu chí, giới hạn, quy tắc tổng hợp và hành vi khi lỗi trong thiết kế và API contract đã thống nhất.

Simplex, Medium và Ultimo xác định yêu cầu đạt được riêng cho từng tính năng. Giữ lại các hành vi còn áp dụng khi nâng cấp một tính năng. **Khi cấp cao hơn thay thế một cách triển khai, hãy demo bản thay thế chứ không cần cả hai phiên bản.**

Chọn công nghệ hỗ trợ kiến trúc đã chọn:

| #   | Hạng mục       | Công nghệ được phép                                                                     |
| --- | -------------- | --------------------------------------------------------------------------------------- |
| a   | Frontend       | Framework dựa trên React: React, Vite hoặc Next.js                                      |
| b   | Backend        | Spring Boot, Nest.js, hoặc Node.js với ExpressJS                                        |
| c   | Database       | MySQL, MongoDB hoặc PostgreSQL                                                          |
| d   | Cache / Broker | Redis cho caching; Kafka cho tích hợp message-broker và giao tiếp giữa các microservice |
| e   | Container hóa  | Docker và Docker Compose cho phần container hóa bắt buộc                                |
| f   | Điều phối      | Kubernetes là công cụ điều phối microservice **được cộng điểm thưởng**                  |

> 💡 *Ghi chú của người dịch - mức độ "bắt buộc" của từng dòng* (đọc theo câu chữ bản gốc, không phải quy định thêm):
>
> | Hạng mục | Cách viết trong bản gốc | Cách hiểu |
> |---|---|---|
> | Frontend | "React-based frameworks, **such as** React, Vite, or Next.js" | Bắt buộc **dựa trên React**; ba cái tên chỉ là ví dụ (Remix, CRA… vẫn là React) |
> | Backend | "Spring Boot, Nest.js, or Node.js with ExpressJS" — **không có "such as"** | Danh sách đóng: chọn 1 trong 3 (Django, .NET, Go… nằm ngoài danh sách) |
> | Database | "MySQL, MongoDB, or PostgreSQL" — không có "such as" | Danh sách đóng; không cấm dùng nhiều loại trong số này (vd mỗi microservice một DB) |
> | Redis, Kafka | Được nêu đích danh và còn bị yêu cầu ở BE-M08, CP/PP-LOGIN-M04 (Redis), BE-U02, INT-U01 (Kafka) | Không thay bằng RabbitMQ, Memcached… |
> | Docker / Docker Compose | "for the required containerization" | Bắt buộc khi container hóa (DEP-M02) |
> | Không được nêu | API Gateway, Service Discovery, cổng thanh toán sandbox, SSO, thư viện frontend… | Tự chọn, miễn hỗ trợ đúng yêu cầu (vd Stripe/PayPal là ví dụ có trong SRS) |
>
> Muốn dùng công nghệ ngoài danh sách đóng → hỏi giảng viên và lưu lại xác nhận trước khi chốt.

## 2. Milestone 1 - Thiết kế và thuyết trình

Milestone 1 trình bày thiết kế subsystem được đề xuất và cách nó tích hợp với subsystem đối tác. Ngày nộp do giảng viên cung cấp; các hạn tương đối dưới đây vẫn áp dụng.

Chọn **cấp kiến trúc backend và frontend độc lập** với nhau. Áp dụng quy tắc cấp và thay thế của từng tính năng; đừng giả định rằng mọi tính năng/kiến trúc cấp cao đều đòi hỏi mọi cách triển khai của cấp thấp.

| ID     | Yêu cầu                                                                                                                                                                                                                                                                                                                                                                                            |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| M1-D01 | Nộp báo cáo thiết kế, **data model hoàn chỉnh** và các sơ đồ C4 bắt buộc nêu ở Mục 2.1. Giải thích các entity, quan hệ và mức độ bao phủ tính năng. **Độ hoàn chỉnh của data model được chấm**; giải trình các quyết định về database và kiến trúc trong buổi thuyết trình.                                                                                                                        |
| M1-D02 | Nộp **Project Charter trước Milestone 1**. Chuẩn bị API contract của milestone, task record trên GitHub, biên bản stand-up, bằng chứng Sprint review và bản khai đóng góp chính xác theo yêu cầu Teamwork.                                                                                                                                                                                         |
| M1-P01 | Đảm bảo data model hỗ trợ các tính năng bắt buộc thông qua entity, dữ liệu và quan hệ của nó.                                                                                                                                                                                                                                                                                                      |
| M1-P02 | Container Diagram phải cho phép **lần theo (trace) các luồng tính năng tiêu biểu** qua các tầng, module, service và kho dữ liệu của frontend và backend, cùng với tương tác với partner và hệ thống bên ngoài khi có. <br><br>Tùy chọn: bạn có thể ghi lại giải thích các quyết định thiết kế trong báo cáo để giải trình nhất quán các sơ đồ kiến trúc và data model đã nộp trong buổi phỏng vấn. |
| M1-P03 | Giải trình **hai ưu điểm và hai hạn chế** từ thiết kế kiến trúc và data model cho **mỗi** chất lượng phần mềm sau: **maintainability, extensibility, resilience, scalability, security, performance**. Dùng ví dụ cụ thể từ hệ thống đề xuất để giải thích lợi ích và trade-off của từng khía cạnh.                                                                                                |
| M1-P04 | Chuẩn bị tài liệu thuyết trình chuyên nghiệp, tổ chức rõ ràng, dễ đọc, gồm data model, sơ đồ, báo cáo và slide (nếu có). Dùng thuật ngữ và chi tiết thiết kế nhất quán; **tìm và mở các file liên quan một cách trơn tru** khi thuyết trình.                                                                                                                                                       |

**Bằng chứng bắt buộc:** Báo cáo thiết kế và data model hoàn chỉnh; đúng bộ sơ đồ quy định ở phần Kiến trúc; bài thuyết trình có trace tính năng và 6 giải trình thuộc tính chất lượng; Project Charter; API contract và hồ sơ teamwork/đóng góp. **Stage Deployment không bắt buộc ở Milestone 1.**

### 2.1. Sơ đồ C4

Mỗi team nộp **1 backend container diagram, 1 frontend container diagram, 2 backend component diagram và 2 frontend component diagram**.

Với các sơ đồ này, chọn tầng N-Tier, module hoặc microservice liên quan làm trọng tâm của component diagram. Thể hiện các component bên trong và dùng ranh giới rõ ràng cho các subsystem, container và hệ thống bên ngoài kết nối trực tiếp.

| ID | Yêu cầu |
|---|---|
| ARCH-D01 | Dùng mô hình C4 và nộp **đúng một** backend container diagram và **đúng một** frontend container diagram. Thể hiện kiến trúc tổng thể frontend/backend, hạ tầng hỗ trợ, lưu trữ dữ liệu, kết nối với partner và các hệ thống bên ngoài được dùng trực tiếp, phân biệt rõ ranh giới subsystem. |
| ARCH-D02 | Nộp **đúng hai** backend component diagram. Chọn hai module, microservice hoặc tầng N-Tier mà các component bên trong **vừa giao tiếp với nhau, VỪA tương tác với subsystem partner, VÀ với một hệ thống bên ngoài**. Thể hiện các đường đi liên quan và phần tử nhận. |
| ARCH-D03 | Nộp **đúng hai** frontend component diagram. Với N-Tier: chọn tầng UI và tầng hook; với modularized components: chọn hai component nghiệp vụ liên quan, hoặc một component nghiệp vụ và một component tái sử dụng; với headless components: chọn một component nghiệp vụ và headless component của nó. Thể hiện đường giao tiếp và phần tử nhận. |
| ARCH-D04 | Giữ **mức trừu tượng nhất quán**. Với component diagram, chi tiết cấu trúc bên trong của component được chọn. Thể hiện các container khác, subsystem partner và hệ thống bên ngoài dưới dạng **container trừu tượng, không có kiến trúc bên trong**. |
| ARCH-D05 | Ghi ngắn gọn **trách nhiệm** của component/container, **công nghệ** áp dụng và **kênh giao tiếp** dùng giao thức REST, Socket hoặc Kafka. |
| ARCH-D06 | Sơ đồ rõ ràng, nhất quán với kiến trúc frontend/backend đã chọn và với ranh giới tầng/module/service. |

## 3. Milestone 2 - Triển khai và thuyết trình

Milestone 2 bàn giao subsystem đã triển khai và demo các tính năng bắt buộc, giao diện với partner, kiến trúc đã chọn và deployment. **Ngoài API Contract, không yêu cầu báo cáo ở Milestone này.**

| ID | Yêu cầu |
|---|---|
| M2-D01 | Nộp phần triển khai (code), API contract, bằng chứng deployment và hồ sơ teamwork/đóng góp. Demo các luồng tính năng bắt buộc và giao diện partner đã thống nhất **trong môi trường đã deploy**. <br><br>Đưa bằng chứng đóng góp GitHub vào bản khai đóng góp. **Chỉ public repository trong vòng 24 giờ trước hạn nộp** để trích xuất báo cáo sử dụng GitHub. Ánh xạ họ tên đầy đủ của từng thành viên với GitHub username trong repository. |
| M2-D02 | Nộp sản phẩm cuối của squad với các mục nêu ở M2-D01 dưới dạng **file ZIP trên GitHub**. |
| M2-P01 | Trong buổi phỏng vấn, **mỗi thành viên** phải giải trình ưu điểm và hạn chế của kiến trúc và phần triển khai đã bàn giao. Dùng ví dụ cụ thể để giải thích lợi ích, trade-off và ràng buộc của cách tiếp cận đã chọn. |
| M2-P02 | Giải thích hệ thống hoạt động như thế nào trong khi demo tính năng bắt buộc, gồm luồng end-to-end, xử lý, thuật toán đã chọn, trao đổi dữ liệu, đầu ra và tương tác với subsystem partner hoặc hệ thống bên ngoài khi có. |
| M2-P03 | Giải thích kiến trúc frontend và backend đã triển khai, trách nhiệm chính của các component, cách giao tiếp và lý do đằng sau các quyết định kiến trúc. |
| M2-P04 | Chuẩn bị và kiểm tra môi trường demo và dữ liệu demo trước khi thuyết trình. Buổi demo phải chạy **không có bug bất ngờ** làm gián đoạn tính năng hoặc cho kết quả sai, gồm crash, lỗi không được xử lý, luồng bị hỏng hoặc đầu ra sai. |

**Bằng chứng bắt buộc:** Subsystem đã deploy đang chạy; demo tính năng và tích hợp thành công; source code và tài liệu trên GitHub; tài liệu thiết kế cập nhật; API contract; hồ sơ đóng góp và teamwork; file ZIP sản phẩm cuối của squad nộp lên Canvas.

## 4. Teamwork và đóng góp

Quản lý dự án trên GitHub trong suốt mỗi milestone. Dùng các stage quy trình bên dưới; cột **Documentation** là cột hỗ trợ để lưu hồ sơ, **không thay thế** cho việc review, staging hay hoàn thành task.

Mỗi Squad phải duy trì một **API contract dưới dạng repository riêng** trong Organization của Squad để mô tả các dịch vụ mỗi team cung cấp cho team kia. **Hạn là 18:00 thứ Sáu của tuần thứ hai trước hạn nộp Milestone.** Ví dụ: Milestone 1 nộp ở Tuần 6 → API contract phải được upload trước 18:00 thứ Sáu Tuần 4. Hạn nộp Peer review, bản khai đóng góp và biên bản stand-up tính tương đối theo sự kiện tương ứng.

### 4.1. Các cột (stage) trên Project Board

| Stage | Kỳ vọng |
|---|---|
| Product Backlog | Bao gồm mọi tính năng, cải tiến, sửa bug và task kỹ thuật đã xác định. Liên tục tinh chỉnh và ưu tiên để công việc giá trị nhất được làm trước. |
| Sprint Backlog | Chọn các mục từ Product Backlog cho Sprint và chia thành task dễ quản lý. **Từ stage này trở đi, mọi task phải có assignee, deadline, ước lượng chi phí/công sức và Definition of Done dạng checklist.** |
| In-Progress | Chuyển task sang đây khi bắt đầu phát triển, kiểm thử, viết tài liệu hoặc triển khai. Cập nhật trạng thái thường xuyên và thông báo vấn đề ảnh hưởng tới việc hoàn thành. |
| Review | Chuyển công việc đã xong sang đây để peer review. **Gán một reviewer vào task.** Xử lý feedback của reviewer trước khi chuyển sang stage tiếp. |
| Staging | Sau khi review thành công, tích hợp công việc vào subsystem hoặc hệ sinh thái. Kiểm tra tương tác đúng và không có regression. |
| Deployment | Container hóa ứng dụng, đưa chức năng đã hoàn thành vào bản deploy Docker và kiểm tra chạy thành công ở môi trường đích. **Stage này không bắt buộc ở Milestone 1.** |
| Done | Hoàn tất phát triển, kiểm thử, review, tích hợp và tài liệu bắt buộc. Thỏa acceptance criteria và sẵn sàng demo/phát hành; áp dụng miễn trừ Deployment của Milestone 1. |
| Documentation | Duy trì hồ sơ tài liệu, gồm API contract dưới dạng task riêng và **ít nhất hai biên bản stand-up mỗi tuần** ghi việc đã xong, việc đang làm và vướng mắc của từng thành viên. |

### 4.2. Simplex — Quy trình, hồ sơ và đóng góp

| ID | Yêu cầu |
|---|---|
| TW-S01 | Dùng GitHub **thường xuyên** để quản lý phiên bản của tài liệu, sơ đồ và code; dùng GitHub Project Board để tổ chức task phát triển theo các stage đã định nghĩa. |
| TW-S02 | Duy trì **một GitHub Organization** cho squad. Tổ chức API contract và repository dự án của cả hai team trong Organization chung đó. |
| TW-S03 | Tuân theo kỳ vọng của từng stage. Từ Sprint Backlog trở đi, mọi task phải có assignee, deadline và ước lượng chi phí/công sức. |
| TW-S04 | Ghi biên bản **ít nhất hai cuộc họp stand-up mỗi tuần**. Mỗi biên bản phải nêu với từng thành viên: task đã xong (**did**), việc đang làm (**do**), và task/điều kiện gây cản trở (**blocks**). **Upload biên bản lên GitHub Project Board trong vòng 24 giờ sau mỗi cuộc họp.** <br><br>Nếu squad gặp vấn đề tích hợp hệ thống trong buổi retrospective với giảng viên, các biên bản ghi task gây cản trở sẽ được phân tích. Team nào thiếu khai báo này hoặc chịu trách nhiệm cho sự chậm trễ sẽ **bị trừ điểm teamwork**. |
| TW-S05 | Tổ chức **Retrospective và Review cuối mỗi Sprint** để demo tính năng đã xong và đánh giá kết quả. Xác định thực hành hiệu quả, rào cản, rủi ro và cải tiến. Giảng viên sẽ sắp xếp một buổi với cả Squad vào tuần trước hạn nộp milestone. |
| TW-S06 | Với mỗi milestone, ghi lại **mọi API cung cấp cho partner**: endpoint, giao thức, mô tả ngắn và các đối tượng request/response ở mức trừu tượng. Ghi contract thành repository riêng trong GitHub Organization của Squad **trước thứ Sáu của Tuần N-2** cho lần nộp ở Tuần N; ví dụ nộp Tuần 6 thì phải có API contract trước thứ Sáu Tuần 4. |
| TW-S07 | Mỗi thành viên phải đóng góp đủ vào task thiết kế và phát triển của team theo yêu cầu: tạo sản phẩm nhận diện được hoặc đóng góp feedback đáng kể cho **TẤT CẢ** các việc sau: <br>1. Thiết kế Data Model <br>2. Thiết kế Kiến trúc Hệ thống <br>3. Thiết kế UX/UI <br>4. Báo cáo kỹ thuật <br>5. Chuyên Frontend HOẶC Backend HOẶC Full Stack <br><br>Với task phát triển, mỗi thành viên phải đóng góp bằng lập trình cá nhân hoặc lập trình cặp. Mức đóng góp công bằng được xác định theo độ phức tạp của tính năng và khối lượng trung bình của cả team. Việc đánh giá đóng góp cuối cùng và phân bổ trọng số điểm nhóm do course coordinator quyết định. <br><br>Nếu có thành viên không hoàn thành task được giao, hãy giao một task nhỏ hơn có thể hoàn thành **trong 48 giờ**. Sau thời gian đó, nếu thành viên vẫn không nộp sản phẩm đạt chất lượng, **báo Course Coordinator càng sớm càng tốt** để can thiệp trước khi vấn đề leo thang. |
| TW-S08 | Mỗi thành viên phải nộp **peer-review tối đa một trang A4 trong vòng 48 giờ sau hạn nộp milestone**. Chấm từng thành viên thang **1–5** (5 = "rất hài lòng") và giải thích đánh giá cho từng người. |
| TW-S09 | Với mỗi milestone, nộp **bản khai đóng góp** phản ánh chính xác đóng góp của mọi thành viên, cùng **Project Charter** của team. Báo thông tin sai cho Giảng viên/Instructor **trong vòng 24 giờ** sau khi nộp. |

### 4.3. Medium — Hồ sơ đúng hạn và hợp đồng có kiểu dữ liệu

| ID | Yêu cầu |
|---|---|
| TW-M01 | Với mọi API endpoint, ghi lại cấu trúc **JSON request và response, gồm các trường và kiểu dữ liệu**. Đây là phần bổ sung chi tiết kiểu cho contract request/response trừu tượng của Simplex. |
| TW-M02 | Gán reviewer **cùng với owner** trên mọi task review. Mỗi task đã review phải ghi lại owner xử lý feedback của reviewer như thế nào. |
| TW-M03 | Thỏa **hoàn toàn** TW-S07, TW-S08 và TW-S09: đóng góp đủ, peer-review và bản khai đóng góp chính xác, đúng hạn. |

### 4.4. Ultimo — Definition of Done và kỷ luật Board

| ID | Yêu cầu |
|---|---|
| TW-U01 | Mọi task có **Definition of Done dạng checkbox** bao phủ mọi điều kiện hoàn thành, gồm kiểm thử và hành động review ở cả hai milestone. Ở Milestone 2, mọi task phát triển phải đi qua stage Deployment và có yêu cầu deployment trong DoD. Hoàn thành mọi mục áp dụng trước khi chuyển task sang Done. |
| TW-U02 | Một task Done là **không hợp lệ** nếu bỏ qua bước quy trình bắt buộc hoặc DoD chưa hoàn tất. Task không hợp lệ phải **nhỏ hơn hẳn 10%** tổng số task chuyển sang Done trong milestone. Miễn trừ Deployment ở Milestone 1 không làm task bị coi là không hợp lệ. |
| TW-U03 | Dùng GitHub Project Board **thường xuyên** trong suốt milestone cho task phát triển, giao tiếp và thiết kế. Giữ thông tin và trạng thái chính xác, cập nhật thường xuyên. |
| TW-U04 | Ghi lại cấu trúc JSON request/response, kiểu trường và **ví dụ đối tượng JSON** cho mọi API endpoint. Đây là phần bổ sung ví dụ cho contract có kiểu của Medium. |
| TW-U05 | Thỏa TW-S05, TW-M01 và TW-M03 [nguyên văn gốc]: Sprint Retrospective/Review, upload stand-up đúng hạn, và gán reviewer cùng owner. |
| TW-U06 | Thỏa **hoàn toàn** TW-S07, TW-S08 và TW-S09, gồm nghĩa vụ đóng góp, peer-review, khai báo và báo sửa sai. |

> 💡 *Ghi chú của người dịch:* TW-U05 trong PDF ghi "TW-S05, TW-M01, TW-M03" nhưng chỉ phần "Retrospective/Review" khớp TW-S05; hai phần sau (upload stand-up đúng hạn, gán reviewer cùng owner) khớp nội dung TW-S04 và TW-M02. Để an toàn, làm đủ cả TW-S04, TW-S05, TW-M01, TW-M02, TW-M03. Giữ nguyên ID như bản gốc; nên hỏi giảng viên nếu cần chắc chắn.

### 4.5. Bằng chứng nộp bài và đóng góp

Tỷ lệ task Done không hợp lệ = (số task Done không hợp lệ ÷ tổng số task chuyển sang Done trong milestone) × 100. **Kết quả từ 10% trở lên là không đạt TW-U02.** Tỷ lệ tương tự áp dụng cho mọi task từ In Progress đến Done để tính task có assignee, deadline và ước lượng công sức không hợp lệ. Giữ lại bằng chứng hỗ trợ việc review quy trình và checklist.

| ID | Yêu cầu |
|---|---|
| TW-E01 | Đưa **bằng chứng đóng góp GitHub** vào Contribution Declaration Sheet. Nếu GitHub username không chứa cả tên và họ của thành viên, ghi rõ họ tên đầy đủ. |
| TW-E02 | Đặt repository **public** để thu thập bằng chứng đóng góp GitHub, nhưng **không public sớm hơn 24 giờ trước khi nộp**. |
| TW-E03 | Nộp file ZIP sản phẩm cuối của squad trên GitHub. |
| TW-E04 | Nộp Project Charter trước Milestone 1. |

## 5. Kiến trúc và công nghệ

Chọn cấp backend và frontend **độc lập**; ví dụ backend Ultimo có thể đi với frontend Medium. **Deploy frontend và backend thành hai hệ thống riêng**, không cái nào nhúng trong cái kia.

N-Tier, modular monolith và microservice là các **lựa chọn thay thế** cho backend. Kiểu frontend cấp cao cũng thay thế kiểu cấp thấp; các quy tắc tầng chung và yêu cầu component được tham chiếu rõ vẫn áp dụng.

### 5.1. Backend Simplex - N-Tier

| ID | Yêu cầu |
|---|---|
| BE-S01 | Dùng kiến trúc N-Tier. Mỗi tầng có một mối quan tâm (concern) riêng và gom các class của concern đó xuyên suốt các tính năng nghiệp vụ. |
| BE-S02 | Tách **presentation, business logic và data access**. Triển khai **repository** định nghĩa và thực thi các truy vấn tái sử dụng được, tách việc thực thi truy vấn khỏi Data Access Object (DAO). |
| BE-S03 | Tổ chức riêng các concern nằm ngoài các tầng, gồm cấu hình cookie, phần triển khai bảo mật và request filter. |
| BE-S04 | Endpoint tới Backend Service phải được cung cấp theo kiến trúc **REST API**. |

### 5.2. Backend Medium - Modular Monolith

| ID | Yêu cầu |
|---|---|
| BE-M01 | Dùng modular monolith. Mỗi module có một **bounded context** cho một tính năng nghiệp vụ hoặc nhóm tính năng liên quan, bên trong dùng các tầng N-Tier hoặc pattern phù hợp khác. |
| BE-M02 | Ép quy tắc truy cập tầng trong module: presentation giao tiếp với business logic, business logic dùng chức năng repository/data-access. **Presentation không được gọi trực tiếp hàm repository.** |
| BE-M03 | Cung cấp **external service API** cho tương tác với module khác. Service nào được dùng bởi module khác **VÀ** bởi chính module nội bộ thì cũng đặt trong external service API. <br><br>**Internal service API** chỉ cho presentation layer và internal service của module truy cập; module khác không được truy cập internal API. |
| BE-M04 | Expose cả internal và external service API **qua interface**. Presentation và module khác phải dùng interface tương ứng, không truy cập trực tiếp phần triển khai business logic. |
| BE-M05 | Chỉ trả về dữ liệu cần thiết cho request của frontend bằng **DTO**; không lộ dữ liệu không liên quan hoặc dữ liệu nhạy cảm không cần thiết. |
| BE-M06 | Tách **internal DTO và external DTO**. Module khác có thể dùng external DTO; internal DTO chỉ dùng trong module sở hữu nó. |
| BE-M07 | **Shard dữ liệu Primary Resource** và thực thi truy vấn trên các shard liên quan. |
| BE-M08 | Áp dụng **caching backend bằng Redis** để giảm truy xuất/tính toán lặp lại. Xác định dữ liệu được cache, đường truy cập, và cơ chế hết hạn (expiry) hoặc vô hiệu hóa (invalidation) để kết quả cache vẫn đúng sau khi dữ liệu gốc thay đổi. |
### 5.3. Backend Ultimo - Microservices

| ID     | Yêu cầu                                                                                                                                                                                                                                                     |
| ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| BE-U01 | Dùng microservice với bounded context cho từng năng lực nghiệp vụ hoặc nhóm năng lực liên quan. Bên trong, một service có thể dùng tầng N-Tier, các module năng lực nghiệp vụ thỏa BE-M01 → BE-M06, hoặc pattern phù hợp khác.                              |
| BE-U02 | Các microservice giao tiếp với nhau **qua Kafka message broker**. Định tuyến qua API Gateway **không thay thế** giao tiếp liên service dựa trên broker này.                                                                                                 |
| BE-U03 | Mỗi microservice **sở hữu database riêng** (một hoặc nhiều) và có **connection string riêng** cho microservice đó.                                                                                                                                          |
| BE-U04 | **Rate-limit** các request đi vào hệ thống microservice. Định nghĩa phạm vi request, ngưỡng cấu hình, cửa sổ thời gian và phản hồi khi vượt giới hạn.                                                                                                       |
| BE-U05 | Dùng **API Gateway** làm điểm vào có kiểm soát, định tuyến request tới microservice backend phù hợp.                                                                                                                                                        |
| BE-U06 | Dùng **service discovery** để tìm các instance microservice khả dụng. Chặn service không tin cậy truy cập service discovery bằng cách **bắt buộc credential khi kết nối**. API gateway phải dùng thông tin service đã discover khi định tuyến REST request. |
| BE-U07 | Xử lý có kiểm soát khi đích backend không khả dụng, thông qua thiết kế gateway và service discovery, kể cả khi không còn instance phù hợp nào.                                                                                                              |
| BE-U08 | Áp dụng **circuit breaker** để fail fast khi login service không khả dụng, thăm dò (probe) trạng thái service và tự động tiếp tục định tuyến tới service khỏe/đã phục hồi.                                                                                  |
| BE-U09 | Giao tiếp với các hệ sinh thái khác qua **Property Management System** bằng message broker như Kafka.                                                                                                                                                       |

### 5.4. Quy tắc tầng Frontend (áp dụng mọi cấp)

| ID | Yêu cầu |
|---|---|
| FE-L01 | Tổ chức frontend thành các tầng nhận diện được: **UI, hook và service**, kể cả bên trong các component package khi có. |
| FE-L02 | Tầng UI dùng cho render, trình bày và tương tác người dùng. Lấy hành vi và dữ liệu qua tầng hook; **không gọi backend trực tiếp trong code render UI**. |
| FE-L03 | Tầng hook điều phối hành vi, truy cập state và gọi service. |
| FE-L04 | Đóng gói giao tiếp backend API và xử lý request/response trong **tầng service**. |
| FE-L05 | Nếu dùng quản lý state toàn cục, đặt store, định nghĩa shared-state và logic cập nhật trong **tầng state-management riêng**. Hook điều phối việc UI truy cập tầng đó. |

### 5.5. Frontend Simplex - N-Tier

| ID | Yêu cầu |
|---|---|
| FE-S01 | Dùng kiến trúc frontend N-Tier, gom code theo concern xuyên suốt tính năng nghiệp vụ. Gồm các tầng **Page, Component, Hook, Service**, cộng thêm tầng **Global State Management** riêng khi dùng global state. |
| FE-S02 | Tổ chức riêng utility và configuration nằm ngoài các tầng đó. |
| FE-S03 | Cung cấp một **class REST HTTP helper dùng chung** hỗ trợ GET, POST, PUT, PATCH, DELETE, gồm header và request body. Service của component phải dùng helper này cho các REST request tương ứng. |

### 5.6. Frontend Medium - Component được module hóa

| ID | Yêu cầu |
|---|---|
| FE-M01 | Các phần tử hiển thị chung như button, label nên được định nghĩa thành **component tái sử dụng có cấu hình** trong một thư mục riêng, để các page tái sử dụng style. |
| FE-M02 | Đóng gói mỗi component tái sử dụng gồm phần trình bày HTML/JSX, subcomponent, lời gọi service, event handler và CSS khi có. Đặt các phần này trong **các file riêng trong package**, không gộp vào một file JavaScript. |
| FE-M03 | Giữ tách biệt UI, hook và service trong component package. Lời gọi backend đặt trong file service, điều phối hành vi qua hook, trình bày trong file UI, và global state ở tầng riêng. |

### 5.7. Frontend Ultimo - Headless Component

| ID | Yêu cầu |
|---|---|
| FE-U01 | Áp dụng **headless UI component** cho ít nhất **hai phần tử UI chung** từ FE-M01 và **hai component nghiệp vụ** từ FE-M02 có chung template hoặc hành động. Cho phép tùy biến phần trình bày theo ngữ cảnh page. |
| FE-U02 | Tách hành vi tái sử dụng khỏi phần render riêng của page, đồng thời giữ ranh giới UI, hook, service, và global state ở tầng riêng khi dùng. |

## 6. Deployment

Một **máy (machine)** là một PC vật lý hoặc một instance VM riêng biệt. Kết nối mạng các máy đã deploy để các component thực hiện được các luồng bắt buộc.

Phân bổ máy chi tiết dưới đây là giá trị đã được giảng viên duyệt. Việc tách frontend/backend và mọi yêu cầu container hóa áp dụng rõ ràng vẫn còn hiệu lực.

### 6.1. Simplex - Một máy

| ID | Yêu cầu |
|---|---|
| DEP-S01 | Toàn bộ hệ sinh thái, gồm subsystem của cả hai team và các service hỗ trợ, **có thể deploy trên một máy**. |

### 6.2. Medium - Nhiều máy

| ID | Yêu cầu |
|---|---|
| DEP-M01 | Phân tán hệ thống trên **nhiều PC vật lý hoặc VM được kết nối**. Ví dụ: frontend và backend của RB ở một máy; frontend và backend của RM ở máy khác. Các subsystem giao tiếp qua mạng để cung cấp chức năng bắt buộc. |
| DEP-M02 | **Dockerize** mọi monolith/microservice, database, cache và frontend. |

### 6.3. Ultimo - Năm máy mỗi team

Mỗi team dùng **ít nhất năm máy riêng biệt**. Máy 1–3 dành riêng cho team đó; Máy 4 và 5 có thể dùng chung. Nếu cả hai team dùng cách phân bổ này và dùng chung Máy 4, 5 thì squad dùng ít nhất **tám máy**: 4 backend, 2 frontend, 1 hạ tầng dùng chung và 1 máy PMS dùng chung.

| ID      | Yêu cầu                                                                                                                                          |
| ------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| DEP-U01 | Deploy hệ thống microservice của mỗi team trên ít nhất năm máy riêng biệt theo phân bổ dưới đây.                                                 |
| DEP-U02 | **Máy 1 và 2**: microservice backend của team. Database và/hoặc cache có thể (tùy chọn) đặt trên các máy backend này.                            |
| DEP-U03 | **Máy 3**: frontend của team, tách khỏi các máy backend.                                                                                         |
| DEP-U04 | **Máy 4**: Kafka, API Gateway và Service Discovery cùng nhau. Hai team có thể dùng chung máy này.                                                |
| DEP-U05 | **Máy 5**: Property Management System và (nếu có) database và/hoặc cache hỗ trợ nó. Hai team và (các) squad đối tác **phải** dùng chung máy này. |
| DEP-U06 | **Điểm thưởng:** dùng Kubernetes để điều phối giao tiếp giữa frontend, microservice, hạ tầng và Kafka.                                           |

```mermaid
flowchart LR
    subgraph T["Một team (Ultimo)"]
        M1["Máy 1<br/>Backend microservices"]
        M2["Máy 2<br/>Backend microservices"]
        M3["Máy 3<br/>Frontend"]
    end
    M4["Máy 4 (có thể dùng chung 2 team)<br/>Kafka + API Gateway + Service Discovery"]
    M5["Máy 5 (bắt buộc dùng chung)<br/>PMS + DB/cache"]
    M3 --> M4 --> M1 & M2
    M1 & M2 --> M5
    style M4 fill:#1F618D,stroke:#154360,color:#ffffff
    style M5 fill:#7D3C98,stroke:#4A235A,color:#ffffff
    style M1 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style M2 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style M3 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 7. Tích hợp hệ thống

**Host subsystem** là subsystem của team đang được chấm; **partner** là subsystem của team còn lại trong cùng squad. Tôn trọng quyền sở hữu dữ liệu gốc (authoritative data) và dịch vụ của mỗi subsystem.

Contract giữa hai partner phải thống nhất về dữ liệu cung cấp, thao tác, message, kết quả và ranh giới trách nhiệm. Ghi các chi tiết triển khai chưa được quy định vào API contract. Áp dụng giao thức truyền tải theo cấp tích hợp đã chọn và mọi yêu cầu Kafka riêng của từng tính năng.

Khi chọn tích hợp Medium, REST với **partner thật** thay thế cho việc được phép demo với mock. Tích hợp service Ultimo dùng **Kafka request/response** chứ không cần thêm bản REST trùng lặp cho cùng tương tác.

### 7.1. Simplex — Mock độc lập

| ID | Yêu cầu |
|---|---|
| INT-S01 | Cung cấp backend API cần thiết để subsystem partner hoạt động, theo yêu cầu chức năng. |
| INT-S02 | Host có thể dùng dịch vụ từ backend mock độc lập hoặc ứng dụng hạ tầng mô phỏng backend partner và phản hồi của nó. |

### 7.2. Medium — REST API partner có xác thực

| ID | Yêu cầu |
|---|---|
| INT-M01 | Yêu cầu và sử dụng dữ liệu của subsystem partner **thật** qua REST API. |
| INT-M02 | Cung cấp cho partner thật dữ liệu và dịch vụ theo đặc tả chức năng. |
| INT-M03 | **Xác thực và phân quyền** truy cập vào API tích hợp partner. Chỉ cho phép subsystem partner tin cậy, từ chối request từ hệ thống không tin cậy. |

### 7.3. Ultimo — Kafka Request và Response

| ID | Yêu cầu |
|---|---|
| INT-U01 | Cung cấp và sử dụng dịch vụ với subsystem partner thật **qua Kafka**, theo yêu cầu chức năng. |
| INT-U02 | Mỗi Kafka service request có **một kênh gửi và một kênh nhận**. Gắn mỗi response nhận được với request đã sinh ra nó (correlation). |
| INT-U03 | Nếu một Kafka service request thất bại, host gửi request **phải gửi lại** qua Kafka. |

## 8. Mức phạt

| Mã | Vi phạm | Mức phạt |
|---|---|---|
| P1 | **Không dùng GitHub thường xuyên** trong dự án để quản lý phiên bản sản phẩm và quản lý dự án | Tới **10 điểm** |
| P2 | Thiếu bằng chứng đóng góp GitHub trong Contribution Declaration Sheet. (Phải public repo để lấy dữ liệu; ghi tên mọi thành viên nếu GitHub username không chứa cả tên VÀ họ; chỉ public repo **tối đa 24 giờ** trước khi nộp.) | **3 điểm** |
| P3 | Không nộp file zip sản phẩm cuối của squad trên GitHub | **3 điểm** |
| P4 | Không nộp Project Charter trước Milestone 1 | **2 điểm** |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/vi/00-index|Bản dịch tiếng Việt — Mục lục]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|Provider Portal SRS (VI)]]
- [[assignment-requirements/vi/04-milestone-1-overview-vi|Milestone 1 Overview (VI)]]
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview (bản gốc)]]
- [[c4-rules/00-index|C4 Rules]]
