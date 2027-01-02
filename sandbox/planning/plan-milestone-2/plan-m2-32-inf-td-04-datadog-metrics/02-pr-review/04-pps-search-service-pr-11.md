---
id: PLAN-M2-32
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: Done
created: 2027-01-02
updated: 2027-01-02
---
# 📝 INF-TD-04 - Comment pps-search-service#11

> [!abstract] TL;DR
> Cả 2 comment đã sửa, CI xanh 79/79 test. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/02-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/02-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/02-pr-review/03-pps-deploy-pr-38|pps-deploy-pr-38]]

| Mục | Nội dung |
|---|---|
| PR | [pps-search-service#11](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/11), commit `a02c1bb` |
| Trọng tâm | Đúng kiến trúc module, câu trả lời cho CP không đổi, test |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| TD04-RC-01 | `MetricsConfigTests.java:48` | K8 | 🔴 | CI đỏ ngày 02/01: 78/79 test đạt, test này không nhận được số đo nào. Nguyên nhân nhiều khả năng: test chỉ ghi số đo một lần, ngay khi kết nối gửi đi chưa mở xong, nên số đó bị bỏ. Máy CI chậm hơn laptop nên lỗi lộ ra ở đó | Ghi lại số đo nhiều lần cho tới khi nhận được, có giới hạn thời gian; không bỏ hay nới các điều kiện đang kiểm | Chưa đăng | Đã sửa ở `a02c1bb` |
| TD04-RC-07 | `README.md:95` | K6 | ⚪ | README chưa nói folder `config/` có phần số đo | Thêm vào dòng mô tả `config/` | Chưa đăng | Đã sửa ở `a02c1bb` |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/01-design|Design của PLAN-M2-32]]
