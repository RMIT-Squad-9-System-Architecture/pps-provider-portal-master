---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 📍 PLAN-M2-13 - I03 Status Tracking

> [!abstract] TL;DR
> Cập nhật 2026-12-27. Backend xong 11/11 task, đã gộp I01, đã sửa theo review ngày 2026-12-26, đã merge và deploy 27/12. Test trên web thật là T03.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/00-index|PLAN-M2-13]]

## Trạng thái task

| Task | Issue | Trạng thái | PR, bằng chứng |
|---|---|---|---|
| S5-28 | [#273](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/273) | ✅ Done, merge và deploy 27/12 | [PR #4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4), CI xanh |
| S5-29 | [#274](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/274) | ✅ Done, merge và deploy 27/12 | PR #4 |
| S5-30 | [#275](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/275) | ✅ Done, merge và deploy 27/12 | PR #4 |
| S5-31 | [#276](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/276) | ✅ Done, merge và deploy 27/12 | PR #4 |
| S5-32 | [#277](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/277) | ✅ Done, merge và deploy 27/12 | PR #4, test ảnh 8/8, đã thử R2 dev thật |
| S5-33 | [#278](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/278) | ✅ Done, merge và deploy 27/12 | PR #4 |
| S5-34 → S5-37 | [#279](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/279) → [#282](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/282) | ✅ Done, merge và deploy 27/12 | [PR #5](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5), 27/27 test |
| S5-38 | [#283](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/283) | ✅ Done, merge và deploy 27/12 | [PR #26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26), PR #4 |

## Chi tiết từng task

### S5-28 Chi nhánh, thành phố

| | |
|---|---|
| **Làm được** | Xem, tạo, sửa chi nhánh ở 12 thành phố VN, TH. CP lấy được danh sách thành phố |
| **Cách chạy** | Hai ký tự đầu của mã thành phố quyết định database: `VN-HAN` vào `catalogue_vn`, `TH-BKK` vào `catalogue_th`. Ghi `branch_directory` trước, rồi ghi chi nhánh và event trong một transaction. Danh sách đọc cả hai database vì một provider có thể có chi nhánh ở cả hai nước |
| **Luật** | Tên chỉ dùng chữ Latin hoặc Thái, tối đa 150 ký tự; địa chỉ gồm số nhà, phường (VN) hoặc phường và quận (TH), tổng tối đa 255 (PQ-1304); không đổi được sang nước khác vì phải chuyển database |
| **Code** | `BranchController`, `LocationController` → `BranchService`, `LocationService` → `BranchRepository`, `CityRepository` |
| **Test** | `branchesInHanoiAndBangkokAreStoredInTheirShardAndPublished`, `editingABranchPublishesTheNextVersion`, `branchRulesAreChecked`, `citiesForTheWebAppAndForCp` |
| **Còn lại** | Kiểm trên `main`; Gateway chuyển partner key (S5-11) |

### S5-29 Tạo phòng

| | |
|---|---|
| **Làm được** | Tạo một loại phòng kèm loại giường, số lượng, giá USD; mở được trang chi tiết |
| **Cách chạy** | Kiểm chi nhánh thuộc provider trong token, ghi `room_directory`, rồi ghi phòng và event trong một transaction |
| **Luật** | Số khách, số phòng từ 1; bắt buộc có loại giường (PQ-1301); giá từ 0.01, làm tròn 2 số lẻ |
| **Code** | `RoomController` → `RoomListingService` → `RoomRepository`; luật ở `RoomListing.Details` |
| **Test** | `aRoomWithQuantityFiveIsPublishedWithEveryCatalogField` so cả event với catalog; `roomRulesAreChecked`; `anotherProviderCannotTouchTheBranchOrTheRoom` |
| **Còn lại** | Kiểm trên `main` |

### S5-30 Danh sách, sửa phòng

| | |
|---|---|
| **Làm được** | Lọc theo chi nhánh, trạng thái; tìm theo tên; sắp xếp 4 cột; 10 dòng mỗi trang; sửa thông tin, giá, số lượng phòng |
| **Cách chạy** | Mỗi database trả các dòng kế tiếp theo đúng thứ tự, service trộn lại rồi cắt trang. Cursor chứa cách sắp xếp, giá trị và ID của dòng cuối, nên thêm phòng mới không làm lệch trang. Cột sắp xếp chọn từ danh sách cố định, không ghép chuỗi từ request vào SQL |
| **Số trống** | Là `quantity` trừ số phòng bị đặt ở đêm đông nhất. Muốn khóa phòng thì giảm `quantity`; thấp hơn số đã đặt thì `409 QUANTITY_BELOW_BOOKED` (PQ-1303) |
| **Code** | `RoomListingService.list`, `update`; `RoomSort`, `RoomCursor`; `RoomRepository.list` |
| **Test** | `roomsAreFilteredSortedAndPagedAcrossBothCountries`, `editingARoomPublishesItsNewState`, `bookedRoomsLowerTheAvailabilityAndCancelledOnesGiveItBack` |
| **Còn lại** | Kiểm trên `main` |

### S5-31 Tiện nghi

| | |
|---|---|
| **Làm được** | Bật, tắt tiện nghi; tải lại vẫn giữ; có trong event |
| **Cách chạy** | Gửi cả danh sách, thay toàn bộ. Giá trị lạ bị `400`. API nhận đủ 7 giá trị của contract, UI chỉ hiện 4 |
| **Code** | `RoomListingService.setAmenities`, bảng `room_amenity` |
| **Test** | Chung với `editingARoomPublishesItsNewState` |
| **Còn lại** | Kiểm trên `main` |

### S5-32 Ảnh phòng

| | |
|---|---|
| **Làm được** | Tải lên 1 đến 10 ảnh JPEG, PNG, WebP, mỗi ảnh tối đa 5 MB (PQ-1307); xóa ảnh; phòng luôn còn ít nhất một ảnh |
| **Cách chạy** | Đọc ảnh, xoay đúng chiều, nén WebP 1600 px và 400 px, đưa lên R2 trước, rồi ghi database và event trong một transaction. Ghi lỗi thì xóa lại file trên R2 |
| **Code** | `RoomImageService`, `ImageProcessor`, `WebpEncoder`, `R2ObjectStorageClient`; ảnh mẫu ở `SamplePhotos` |
| **Test** | `RoomImageTests` 8/8 với S3 giả lập; image Docker tự tải đủ ảnh mẫu; Search nhận được link ảnh |
| **Còn lại** | Review; kiểm với bucket R2 của server (đã đạt với bucket R2 dev, 2026-12-23) |

### S5-33 Lưu trữ phòng

| | |
|---|---|
| **Làm được** | Lưu trữ phòng không còn booking; phòng đã lưu trữ vẫn mở xem được, không sửa được |
| **Cách chạy** | Một transaction: khóa phòng, kiểm số booking đang hoạt động, chép sang `archived_room_listing` (giữ ID, tiện nghi, ảnh), xóa khỏi bảng chính, ghi event `ARCHIVED` |
| **Chặn** | Số booking lấy từ `pp.booking.inventory-changed`. Bản cũ hoặc gửi trùng bị bỏ qua. Số này trễ vài giây (TD-I03-03) |
| **Code** | `RoomListingService.archive`, `InventoryListener`, `RoomRepository.archive` |
| **Test** | `aRoomIsArchivedOnlyWithoutActiveBookings`, gồm cả tin sai và tin cũ |
| **Còn lại** | Kiểm trên `main` |

### S5-34 → S5-37 Search

| | |
|---|---|
| **Làm được** | CP tìm provider theo tên, thành phố, loại phòng, tiện nghi, ngày; xem chi tiết provider, phòng còn trống, một phòng |
| **Cách chạy** | Bản sao dựng từ 5 topic, trả lời từ PostgreSQL. Xem [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/01-flows\|Luồng Search]] |
| **Test** | `SearchFlowTests`: tin trùng, tin cũ, đến sai thứ tự; phòng ẩn; phân trang; provider ở hai nước; xóa rồi dựng lại index; mã lỗi; tin sai của CP vào `message_quarantine`, của PP vào `.dlt` |
| **Còn lại** | Review; chạy script `pg_trgm` trên Máy 6; `ProviderChanged` (S5-22) để có dữ liệu hiện ra; kiểm với CP trên `main` |

### S5-38 Hạ tầng, dữ liệu mẫu

| | |
|---|---|
| **Làm được** | Service nối 3 database; Topic khai báo trong `topics.txt`; 4 chi nhánh, 14 phòng mẫu, có ảnh |
| **Cách chạy** | `create-topics.sh` tạo topic còn thiếu, chỉnh cấu hình cho đúng, rồi in số topic đúng, hiện là `OK 24/24`. Không xóa topic, không đổi số partition |
| **Code** | `pps-deploy`: `machines/m1/compose.yaml`, `machines/m4-shared/kafka/`; `CatalogueSeeder`, `seed/catalogue.json` |
| **Test** | `theSeedCanRunAgainWithoutDuplicates`; script chạy 2 lần trên broker tạm đều `OK` đủ số topic |
| **Còn lại** | Thêm biến, chạy script trên Máy 4 |

## 🔗 Liên kết kiến thức
- [[sandbox/status-tracking|Status Tracking chung]]
