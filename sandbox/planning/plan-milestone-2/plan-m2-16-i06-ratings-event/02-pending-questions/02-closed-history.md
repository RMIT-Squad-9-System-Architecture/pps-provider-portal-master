---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# ✅ PLAN-M2-16 - I06 Lịch sử đã chốt

> [!abstract] TL;DR
> 7 câu đã chốt theo spec M1 và contract.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/02-pending-questions/00-index|02-pending-questions]]

## Đã chốt

Luong Chi Bach giao Tran Dinh Hai tự chốt ngày 2026-12-22 (chat), với điều kiện theo contract và **không đổi spec đã chốt ở Milestone 1**.

| Mã | Câu hỏi | Chốt | Ngày | Người chốt | Code |
|---|---|---|---|---|---|
| PQ-1601 | PP tự tính điểm, hay hiện đúng số CP gửi? | Hiện đúng số CP gửi | 2026-12-22 | Tran Dinh Hai | Đã đúng |
| PQ-1602 | % của 3 hạng mục có phải cộng lại bằng 100 không? | Không bắt cộng đủ 100 | 2026-12-22 | Tran Dinh Hai | Đã đúng |
| PQ-1603 | Mở màn Ratings có phải chờ CP trả lời không? | Mở màn là hỏi CP, chờ tối đa 10 giây; quá thì `202`, màn hỏi lại | 2026-12-22 | Tran Dinh Hai | Đã sửa |
| PQ-1604 | Lấy bao nhiêu bình luận từ CP? | 200 bình luận mới nhất | 2026-12-22 | Tran Dinh Hai | Đã đúng |
| PQ-1605 | Search lấy điểm của provider chưa từng mở màn Ratings từ đâu? | Rating hỏi CP mỗi 10 phút | 2026-12-22 | Tran Dinh Hai | Đã đúng |
| PQ-1606 | Gợi ý sự kiện cần tên chi nhánh, message nội bộ chưa có | Thêm `branchName` vào `TopProvidersResponse` | 2026-12-22 | Tran Dinh Hai | Đã làm cùng S5-52; catalog sửa ở [Master #304](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304) |
| PQ-1607 | S5-49 (hỏi CP) có được trễ sang Sprint 6 không? | Làm trong Sprint 5 | 2026-12-22 | Tran Dinh Hai | Đã làm |

## Chi tiết từng câu

### PQ-1601 Ai tính điểm

Task S5-47 ghi "computed by providerId", S5-50 ghi "recompute the provider summary on a new rating". Nhưng SRS (PP-RATING-S01) và contract nói rõ: CP tính, PP **không được** tự tính lại. PP cũng không có dữ liệu đánh giá gốc.

| Cách | Được | Mất |
|---|---|---|
| A. Hiện đúng số CP gửi | Đúng yêu cầu đề bài; hai bên luôn ra cùng một con số | Phải hiểu lại câu chữ của 2 task: "có rating mới" nghĩa là CP gửi số mới |
| B. PP tự tính từ bình luận | Đúng chữ của task | Vi phạm SRS; PP chỉ lấy một phần bình luận nên số sẽ sai |

**Chốt: A.** PP-RATING-S01 cấm PP tự tính lại; contract CP-API-01 cũng vậy.

### PQ-1602 Phần trăm của hạng mục

DoD của S5-48: "Percentages of each category add up to 100". Contract: mỗi % tính trên số khách **cùng nhóm sao**, và một khách được chọn 0, 1 hoặc 2 câu. Ví dụ nhóm 4 đến 5 sao: "The food is delicious" 60%, "The services are highly convenient" 45%, cộng lại 105%.

| Cách | Được | Mất |
|---|---|---|
| A. Hiện đúng % của CP | Đúng contract | Sửa một dòng DoD của S5-48 |
| B. PP tính lại cho đủ 100 | Đúng DoD | Khác số CP hiện cho khách; vi phạm PQ-1601 |

**Chốt: A.** PP-RATING-M01: khách chọn 0, 1 hoặc cả hai câu. Contract tính % trên số khách cùng nhóm sao.

### PQ-1603 Lúc nào hỏi CP

Hỏi qua Kafka mất từ dưới 1 giây tới 10 giây, và CP có thể đang tắt. Trang Tổng quan và chuông thông báo cũng gọi cùng API này. UI hiện gọi cùng một đường dẫn cho cả lúc mở màn và lúc bấm reload.

| Cách | Được | Mất |
|---|---|---|
| A. Mọi lần gọi đều chờ CP | Không sửa UI | CP tắt thì trang Tổng quan chờ 10 giây mỗi lần mở |
| B. Hiện ngay bản đã lưu; bấm reload mới hỏi CP và chờ tối đa 10 giây | Màn mở nhanh, CP tắt vẫn xem được số cũ kèm giờ lấy | Sửa UI một chỗ nhỏ: nút reload gửi thêm `refresh=true` |
| C. Hiện bản đã lưu, hỏi CP ngầm | Không sửa UI, luôn nhanh | Lễ tân phải bấm reload lần hai mới thấy số mới |

**Chốt: A, theo đúng spec.** D14 WT-05: mở màn Rating là gửi request. SDD 01 §2: chờ 10 giây, quá thì trả `202` và FE hỏi lại. D03 cho phép cache, nên màn hiện bản đã lưu trong lúc chờ. Trang Tổng quan và chuông không phải màn Rating nên chỉ đọc bản đã lưu (`GET /ratings/me/saved`).

### PQ-1604 Số bình luận

Màn cho lọc theo sao, sắp xếp theo điểm, tên, ngày, và hiện tổng số. API của CP chỉ trả mới nhất trước, tối đa 50 mỗi lần, không lọc, không sắp xếp. Vì vậy PP phải chép về rồi tự lọc.

| Cách | Được | Mất |
|---|---|---|
| A. 200 bình luận mới nhất | Đủ dùng; tối đa 4 lần hỏi CP mỗi lần reload | Provider có 500 bình luận thì chỉ lọc được trong 200 |
| B. Lấy hết | Đủ tuyệt đối | Provider lớn thì reload lâu, tốn lượt gọi CP |

**Chốt: A.** Contract CP-API-03 chỉ quy định tối đa 50 mỗi trang; spec không quy định tổng số.

### PQ-1605 Điểm cho Search

Search cần điểm của **mọi** provider để hiện và xếp hạng. Nếu chỉ lấy khi lễ tân mở màn Ratings thì provider nào chưa mở sẽ không có điểm. Design D03 đã quy định Rating hỏi CP mỗi 10 phút (`rs.rating.summaries`), nhưng không task Sprint 5 nào ghi việc này.

| Cách | Được | Mất |
|---|---|---|
| A. Làm cùng S5-50 | Search có điểm của mọi provider; đúng D03, D06 | Thêm việc; cần danh sách provider từ `ProviderChanged` (S5-22 của I01) |
| B. Để Sprint 6 | Kịp hạn 23/12 | Demo Search chỉ có điểm của provider mẫu |

**Chốt: A.** Đúng D03 R6.

### PQ-1606 Tên chi nhánh trong gợi ý sự kiện

Contract với CP (`SuggestedProvider`) bắt buộc có `branchName`. Message nội bộ `TopProvidersResponse` trong Kafka catalog lại không có, nên Event không có gì để điền.

| Cách | Được | Mất |
|---|---|---|
| A. Thêm `branchName` vào `TopProvidersResponse` | Search biết sẵn chi nhánh nào rẻ nhất | Sửa một dòng trong Kafka catalog |
| B. Event tự giữ bản sao chi nhánh | Không sửa catalog | Thêm bảng, thêm consumer |

**Chốt: A.** Contract bắt buộc có `branchName`, D04 của Event cũng đã có cột `branch_name`. Kafka catalog thiếu trường nên bổ sung cho khớp, không đổi thiết kế.

### PQ-1607 S5-49 có được trễ không

S5-49 xếp mức 🟡, nhưng nó là đường **duy nhất** lấy số thật từ CP. Thiếu nó thì màn Ratings chỉ có dữ liệu mẫu, và S5-50 không bao giờ có "rating mới" để gửi.

| Cách | Được | Mất |
|---|---|---|
| A. Làm trong Sprint 5 | Màn chạy đúng nghĩa; kiểm được bằng tin mẫu thay CP | Thêm 3 giờ theo ước lượng của breakdown |
| B. Để Sprint 6 | Nhẹ việc hơn | Màn Ratings và S5-50 chỉ là dữ liệu mẫu |

**Chốt: A.** PP-RATING-U01 yêu cầu gửi request theo nhu cầu.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/02-pending-questions/01-open-questions|Câu hỏi mở]]
