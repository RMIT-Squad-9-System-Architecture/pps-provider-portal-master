---
id: PLAN-M2-34
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-27
updated: 2026-12-31
---

# 🧩 PLAN-M2-34 - INF-TD-11 - Design

> [!abstract] TL;DR
> Từ trình duyệt tới Gateway đã dùng HTTPS. Từ Gateway tới các service vẫn là HTTP, chỉ được Tailscale mã hóa giữa các máy. Task này chuyển nốt chặng đó sang HTTPS, từng service một, và làm sau cùng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-34-inf-td-11-internal-https/00-index|PLAN-M2-34]]

## 1. Hiện trạng và đích

```mermaid
flowchart TB
    subgraph NOW["Hiện nay"]
        B1["Trình duyệt"] -- "HTTPS" --> G1["Gateway, Máy 4"] -- "HTTP trong Tailscale" --> S1["Service, Máy 1 và 2"]
    end
    subgraph NEXT["Sau INF-TD-11"]
        B2["Trình duyệt"] -- "HTTPS" --> G2["Gateway, Máy 4"] -- "HTTPS trong Tailscale" --> S2["Service, Máy 1 và 2"]
    end
    NOW ~~~ NEXT
    style NOW fill:#fdedec,stroke:#c0392b,color:#1a1a1a
    style NEXT fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

| Câu hỏi | Trả lời |
|---|---|
| Đang nguy hiểm không? | Thấp. Người ngoài không đọc được đường Tailscale. Chỉ ai vào được bên trong máy mới thấy request và token |
| Đề bài có đòi không? | Không. Đây là lệch so với thiết kế của PP, quyết định V5 ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough\|D15]] |
| Vì sao làm cuối? | Đổi cách Gateway gọi **mọi** service. Sai cấu hình thì màn của service đó ngừng chạy |

## 2. Gateway tin service bằng cách nào

CA nội bộ của PP giống nơi cấp căn cước. Mỗi máy có một chứng chỉ do CA ký, ghi đúng địa chỉ của máy đó.

```mermaid
sequenceDiagram
    autonumber
    participant CA as CA nội bộ của PP
    participant S as Service
    participant E as Eureka
    participant G as Gateway
    CA->>S: Cấp chứng chỉ cho máy
    CA->>G: Đưa chứng chỉ gốc để đối chiếu
    S->>E: Đăng ký địa chỉ HTTPS
    G->>E: Service này ở đâu?
    E-->>G: Địa chỉ HTTPS
    G->>S: Bắt đầu kết nối
    S-->>G: Đưa chứng chỉ
    G->>G: Đúng CA và đúng địa chỉ thì mới gửi request
```

## 3. Chuyển từng service

```mermaid
stateDiagram-v2
    state "HTTP" as H
    state "Bật HTTPS cho một service ở Máy 2" as T
    state "Mở màn của service đó trên web" as V
    state "HTTPS" as D
    [*] --> H
    H --> T
    T --> V
    V --> D: Chạy ổn
    V --> H: Có lỗi, trả về HTTP
    D --> [*]: Sang service kế tiếp
```

Thứ tự: Máy 2 trước, Máy 1 sau. Các bước cụ thể ở [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]] §3.

## 4. Liên quan tới nợ Eureka TD-M2-I1-09

Chi tiết của nợ Eureka: [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/00-index|PLAN-M2-49]].

| | INF-TD-11 (task này) | TD-M2-I1-09 (trong [#311](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/311)) |
|---|---|---|
| Chặng | Gateway tới service | Service và Gateway tới Eureka |
| Người làm | Luong Chi Bach | Luong Chi Bach, nhận từ Tran Nhat Minh 31/12; dùng tiếp code của Tran Nhat Minh |
| Hiện trạng | Chưa có code | `pps-deploy#29` đang xung đột với `main`, `pps-discovery-service#6` ghép được |

Hai việc dùng chung CA nên cấp chứng chỉ một lượt. **Làm Eureka trước**, vì Gateway tìm service qua Eureka; đổi cả hai cùng lúc thì khó biết lỗi nằm ở đâu.

## 5. Rủi ro và cách quay lại

| Rủi ro | Dấu hiệu | Quay lại |
|---|---|---|
| Chứng chỉ ghi sai địa chỉ | Gateway trả `503` ở đúng một màn | Trả service đó về HTTP |
| Kiểm sức khỏe container còn gọi HTTP | Container bị báo hỏng dù đang chạy | Sửa phần kiểm sức khỏe cùng PR |
| Hai bản của một service khác kiểu | Lúc được lúc không | Chuyển đủ cả hai bản trước khi sang service khác |
| Hết giờ | Còn service chưa chuyển vào 05/01 | Dừng ở phần đã ổn, ghi phần còn lại vào report |

Khóa riêng của CA và của chứng chỉ không commit lên GitHub, không ghi vào note.

## 6. Xong khi

- [ ] Gateway gọi mọi service bằng HTTPS; gọi HTTP vào service thì bị từ chối
- [ ] Mở lại đủ các màn trên web, không có lỗi mới
- [ ] TD-M2-I1-08 đóng trong sổ nợ I01

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/04-internal-ca|Runbook CA nội bộ]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough|D15 Deployment View]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/08-technical-debt|Sổ nợ I01]]: TD-M2-I1-08, TD-M2-I1-09
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/05-spec-check|Đối chiếu spec]] §5
