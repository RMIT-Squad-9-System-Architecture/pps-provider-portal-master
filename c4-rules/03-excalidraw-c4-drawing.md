---
tags: [c4-rules, c4, excalidraw, pps]
aliases: [Excalidraw C4 Drawing, Quy tắc vẽ C4 bằng Excalidraw, Multi-instance Rule]
---
# ✏️ Vẽ C4 bằng Excalidraw

> [!abstract] TL;DR
> Mọi sơ đồ C4 của dự án **bắt buộc vẽ bằng Excalidraw** (plugin Obsidian Excalidraw, hướng dẫn tại [[obsidian-skills/05-excalidraw|Excalidraw Skill]]), không dùng Mermaid/PlantUML cho sơ đồ C4 nộp bài. Mỗi element phải theo ký hiệu C4 chuẩn; container chạy nhiều instance được vẽ thành **N box chồng lên nhau, lệch nhẹ**, đúng bằng số instance, kèm nhãn `x N`.

**Điều hướng:** [[c4-rules/00-index|🏠 C4 Rules]] · ← Prev [[c4-rules/02-c4-level-rules|C4 Level Rules]] · Next → [[c4-rules/04-c4-review-and-discussion|C4 Review and Discussion]]

## 1. Công cụ và vị trí file

| Hạng mục | Quy định |
|---|---|
| Công cụ | Obsidian Excalidraw plugin (file `.excalidraw.md`). Agent có thể dùng Excalidraw CLI của plugin (Obsidian ≥ 1.12.2, xem lệnh `obsidian-excalidraw-plugin:help`) theo [[obsidian-skills/05-excalidraw|Excalidraw Skill]]. |
| Không dùng | Mermaid, PlantUML/C4-PlantUML hoặc ảnh chụp tay cho sơ đồ C4 chính thức. Sơ đồ minh họa trong note cũng vẽ bằng Excalidraw (`AGENTS.md` §3n, chốt 2026-12-31). |
| Vị trí | `technical-documents/c4/` — một file Excalidraw cho mỗi sơ đồ, kèm một note Markdown giải thích (spec, traceability, design discussion). |
| Đặt tên | `NN-<level>-<scope>.excalidraw.md`, ví dụ `01-context-provider-portal.excalidraw.md`, `02-container-provider-portal.excalidraw.md`, `03-component-<module>.excalidraw.md`. |
| Nhúng | Note giải thích nhúng bằng `![[technical-documents/c4/<file>.excalidraw]]`. Bật auto-export SVG/PNG (`excalidraw-autoexport: svg` hoặc `both`) để dùng trong report/slide. |
| Index | Thêm file mới vào `technical-documents/c4/00-index.md` cùng đợt. |

## 2. Ký hiệu element

| Element | Hình dạng Excalidraw | Nền | Viền | Chữ |
|---|---|---|---|---|
| Person | Ellipse (đầu) + rectangle bo góc (thân), group lại | `#08427B` | `#052E56` | `#ffffff` |
| Software System (in-scope) | Rectangle bo góc | `#1168BD` | `#0B4884` | `#ffffff` |
| External System / managed DB bên thứ ba | Rectangle bo góc | `#999999` | `#6B6B6B` | `#ffffff` |
| Container | Rectangle bo góc | `#438DD5` | `#2E6295` | `#ffffff` |
| Container — database (self-hosted) | Hình trụ (ellipse + rectangle, hoặc shape cylinder trong library) | `#438DD5` | `#2E6295` | `#ffffff` |
| Container — queue/broker | Rectangle bo góc hai đầu (pill) hoặc ống nằm ngang | `#438DD5` | `#2E6295` | `#ffffff` |
| Component | Rectangle bo góc | `#85BBF0` | `#5D82A8` | `#1a1a1a` |
| System / Container boundary | Rectangle **nét đứt**, không nền (transparent) | — | `#444444` | `#1a1a1a` |

Mọi cặp nền/chữ phải đủ tương phản (nền đậm → chữ trắng, nền sáng → chữ `#1a1a1a`), đúng tinh thần [[obsidian-skills/03-mermaid-guidelines|Mermaid Guidelines]].

Nội dung chữ trong mỗi box theo thứ tự 3 dòng:

```text
<Name>[ x N]
[<Kind>: <Technology>]
<Mô tả ngắn, dưới 12 từ>
```

Ví dụ: `Listing Service x 3` / `[Container: Spring Boot]` / `Manages room listings and availability`. Boundary ghi nhãn ở góc dưới trái: `<System name> [Software System]` hoặc `<Container name> [Container]`.

## 3. Quan hệ (arrow)

| Quy định | Chi tiết |
|---|---|
| Hình dạng | Arrow một chiều, đi từ **bên gọi** tới **bên được gọi**; dùng elbow/straight arrow, tránh cắt chéo. |
| Binding | Đầu và cuối arrow phải **bind** vào element (kéo tới khi viền element sáng lên) để không bị rời khi di chuyển box. Với container nhiều instance, bind vào **box trên cùng** của chồng. |
| Nhãn | Động từ ngắn (dưới 6 từ) + công nghệ trong ngoặc vuông ở level Container/Component, ví dụ `Registers / sends heartbeat [HTTP]`, `Publishes BookingCreated [Kafka]`. |
| Bất đồng bộ | Message qua Kafka/queue dùng nét đứt; gọi đồng bộ dùng nét liền. Ghi rõ trong legend. |
| Màu | `#555555` cho arrow, chữ nhãn `#1a1a1a` trên nền canvas sáng. |

Hướng bố cục theo layout hint `dir`: người dùng ở trên nhìn xuống hệ thống ("D"), external system nằm bên phải ("R"), database nằm phía dưới service sở hữu ("D").

## 4. Rule nhiều instance (quy ước dự án)

> Quy ước riêng của dự án, **bổ sung** cho rule "Show the instance count on the box" của [[c4-rules/01-c4-modeling-rules#4. Design discussion (7 mục)|C4 Modeling Rules §4]]; không thay thế yêu cầu ghi số instance bằng chữ.

| # | Rule |
|---|---|
| MI-1 | Container có **N instance cố định (N ≥ 2)** phải vẽ thành **đúng N box giống hệt nhau chồng lên nhau**. |
| MI-2 | Mỗi box phía sau lệch so với box phía trước khoảng **8–12 px sang phải và 8–12 px xuống dưới** (hoặc lên trên — chọn một hướng và dùng thống nhất cho toàn bộ dự án: **phải + xuống**). Các box phía sau phải lộ ra đủ để đếm được số lớp. |
| MI-3 | Chỉ **box trên cùng** chứa chữ; nhãn tên có hậu tố `x N`, ví dụ `Booking Service x 3`. Các box phía sau không có chữ, cùng màu nền và viền. |
| MI-4 | Container **autoscale** (ví dụ `2..10`): vẽ số box bằng **giá trị tối thiểu** của dải, và ghi dòng `Instances: 2..10 (HPA)` trong box trên cùng. Nếu `instances = "auto"`: vẽ 2 box và ghi `Instances: auto (<scaling>)`. |
| MI-5 | Container **1 instance**: vẽ một box, không cần hậu tố; nếu muốn nhấn mạnh có thể ghi `x 1`. |
| MI-6 | Áp dụng cho cả database có replica (primary + replicas): N = tổng số node, nhãn ghi rõ `Primary + 2 replicas`. |
| MI-7 | **Group** toàn bộ N box thành một group Excalidraw (Ctrl+G) để di chuyển cùng nhau; mọi arrow bind vào box trên cùng. |
| MI-8 | Không áp dụng cho Person, External System, Component và boundary — các loại này không có instances (U5). |
| MI-9 | Số box, hậu tố `x N` và mục **7. Instances and scaling** trong design discussion phải **khớp nhau**. |

Minh họa bố cục (box trên cùng ở trước, các box sau lộ viền ở cạnh phải-dưới):

```text
┌──────────────────────────┐
│ Booking Service x 3      │─┐
│ [Container: Spring Boot] │ │─┐
│ Handles booking requests │ │ │
└──────────────────────────┘ │ │
  └──────────────────────────┘ │
    └──────────────────────────┘
```

## 5. Legend và trình bày

| Quy định | Chi tiết |
|---|---|
| Tiêu đề | Góc trên trái: `[<Level> Diagram] <System name>` và ngày cập nhật. |
| Legend | Bắt buộc ở góc dưới phải: các loại element đã dùng, arrow liền/đứt, và ghi chú "Stacked boxes = number of running instances". |
| Font | Dùng một font thống nhất (khuyến nghị Excalifont/Virgil cho tiêu đề, Helvetica/Normal cho nhãn để dễ đọc khi export). |
| Export | Export SVG/PNG nền sáng; kiểm tra chữ đọc được ở 100% khi chèn vào report. |
| Nhất quán | Cùng một thứ dùng cùng tên và cùng id ở mọi level (U1); vị trí tương đối giữa các container nên giữ giống nhau giữa các sơ đồ. |

## 5b. Chia sơ đồ phức tạp thành nhiều view (CL-03)

Giảng viên cho phép chia một sơ đồ phức tạp thành nhiều view nhỏ để nộp ([[assignment-requirements/clarifications/03-2026-11-30-c4-diagram-views|CL-03]]). Chia là tùy chọn. Đã chia thì theo đủ các quy tắc sau.

| Quy định | Chi tiết |
|---|---|
| Cùng level | Mọi view ở cùng level với sơ đồ gốc (ví dụ đều là Component), không xuống mức code. |
| Tổng quan trước | Có sơ đồ tổng quan đặt trước, cho thấy các phần lớn ghép với nhau thế nào. |
| Cách chia | Theo module logic, trách nhiệm hoặc workflow chính; không chia vụn. |
| Nhất quán | Tên component, ranh giới và nhãn quan hệ giống hệt giữa tổng quan và mọi view. |
| Giới hạn | Không dùng để tách Container diagram thành bản frontend và backend ([[c4-rules/01-c4-modeling-rules\|C4 Modeling Rules]]; giả định của nhóm ở CL-03 §5). |

## 6. Checklist trước khi lưu sơ đồ

- [ ] Đã vẽ bằng Excalidraw, file nằm trong `technical-documents/c4/` và đã cập nhật index
- [ ] Đúng level: Context không có container; Container không có component (xem [[c4-rules/02-c4-level-rules|Level Rules]])
- [ ] Mọi container/component có `[Kind: Technology]`; mọi arrow có nhãn động từ và công nghệ
- [ ] Mọi element có ít nhất một quan hệ, sơ đồ là một đồ thị liên thông
- [ ] L1: Component diagram backend có đủ Controller → Service → Domain Model ← Repository → database
- [ ] L2: Microservices có `Discovery Service` với hai loại nhãn bắt buộc
- [ ] Container nhiều instance được vẽ chồng lệch đúng N box và có hậu tố `x N` (MI-1 → MI-9)
- [ ] Có legend, màu đủ tương phản, đã auto-export SVG/PNG

## 🔗 Liên kết kiến thức
- [[obsidian-skills/05-excalidraw|Excalidraw Skill]]
- [[c4-rules/01-c4-modeling-rules|C4 Modeling Rules]]
- [[c4-rules/02-c4-level-rules|C4 Level Rules]]
- [[technical-documents/c4/00-index|C4 Architecture]]
