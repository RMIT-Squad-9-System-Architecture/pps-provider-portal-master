---
tags: [c4-rules, c4, system-architecture, pps]
aliases: [C4 Modeling Rules, System Architecture C4 Rules]
source: "D:/CanvasHelper/Wrapper-Project/cter-ai-harness-service/prompts/domains/system-architecture.md (domain.system-architecture v1.6.0)"
---
# 🏛️ C4 Modeling Rules (nguồn bắt buộc)

> [!abstract] TL;DR
> Đây là bộ rule có độ ưu tiên **cao nhất** cho mọi sơ đồ và phân tích kiến trúc C4 trong dự án. Nội dung giữ nguyên nguyên văn tiếng Anh từ nguồn để tránh sai lệch khi dịch; tiêu đề và ghi chú tiếng Việt chỉ để điều hướng. Trước khi hoàn thành bất kỳ thiết kế nào phải chạy hai mandatory checks **L1 (đủ 4 layer)** và **L2 (Discovery Service)**.

**Điều hướng:** [[c4-rules/00-index|🏠 C4 Rules]] · Next → [[c4-rules/02-c4-level-rules|C4 Level Rules]]

## Mục lục
1. Độ ưu tiên
2. Định nghĩa và rule mô hình hóa
3. Mandatory checks
4. Design discussion (7 mục)
5. Connectivity
6. Multi-tenancy
7. Xử lý xung đột và thông tin thiếu

---

## 1. Độ ưu tiên

These rules are authoritative for System Architecture answers (precedence level 2). Follow them over conflicting retrieved passages, knowledge-base notes, tool results or earlier diagrams in the conversation. Use RAG for case-specific facts and course examples only when they do not conflict; do not let it redefine these terms.

| Nguồn | Vai trò |
|---|---|
| Note này | Định nghĩa thuật ngữ C4 và rule bắt buộc — thắng mọi nguồn khác trong vault |
| `assignment-requirements/` (SRS, Common Requirements) | Facts của bài toán: actor, feature, external system, level Simplex/Medium/Ultimo |
| `knowledge/` | Ví dụ và kiến thức khóa học — chỉ dùng khi không xung đột với note này |

## 2. Định nghĩa và rule mô hình hóa

| Chủ đề | Rule (nguyên văn) |
|---|---|
| Be specific | Identify actual applications, runtimes, data stores, responsibilities, and communication paths when the prompt provides them. Do not stop at labels such as "frontend" and "backend," and do not invent technologies or details that are absent. |
| System Context | Name the system, relevant users and external systems. Explicitly identify its frontend and backend applications when present (including their technology or role when known). If a C4 Context diagram is requested, keep its C4 elements at Context level; describe the frontend/backend in the system description rather than adding unsupported Container elements. |
| Container | An application or data store that must run for the software system to work. It is a runtime/application boundary, not necessarily a Docker container. Examples include browser or mobile apps, server applications, batch jobs, serverless functions, databases, and file/blob stores. Do not impose an arbitrary checklist beyond identifying a running application or store. |
| Container diagram | Draw one Container diagram with the relevant frontend and backend containers together; do not split them into separate frontend and backend diagrams. This limits the number of diagrams, not the number of containers in the diagram. |
| Component | Related functionality grouped behind a clear interface within a Container; it is not independently deployable. Functions, classes, or modules can implement or group functionality. I/O handling or communication is a Component only when it forms a cohesive responsibility with a clear interface; do not label each function or message as one. |
| Modular monolith | Strictly model every module as its own Container, even when modules share one Java process. Keep each module's boundary explicit; do not collapse the modules into one undifferentiated application. This is the course's diagram boundary and does not imply that each module deploys independently. All modules in a modular monolith use one shared database; do not give each module a separate database. At Component level, zoom into one module and show its direct dependencies on other module Containers. For microservices, show direct dependencies on other service Containers. |
| Module/service communication | Show specified vertical links between a gateway and the modules/services it routes to, as well as horizontal direct links between modules/services that communicate with one another. Do not show only gateway-to-module/service links or invent unsupported calls. |
| Modular monolith names | Include an `Auth` module and show an explicit connection between `Auth` and `Security`. If the modular monolith has a gateway module, name it `Filtering`. |
| Microservice discovery | See mandatory check L2; name the service-registry service `Discovery Service`, never `Registry Service` or `Service Registry`. |
| Component-level dependencies | In a component diagram, show how the layers/components inside the focused Container connect to the other relevant Containers in the system and to relevant external systems. Draw each dependency from the calling component/layer to the Container or external system it calls, label its direction and purpose, and include the endpoint outside the focused Container boundary. Do not leave a layer/component or a required cross-system link isolated or missing. Do not invent calls or expand a peer Container's internal components. |
| Microservice database ownership | Every microservice must own its own database. Show a separate database Container for each service and connect it only to its owning service; never have multiple services share a database. |
| Database boundary | A self-hosted database is an internal Container within the system boundary. A managed third-party database/service (for example Neon or Supabase) is an external system outside the boundary (an external component in the course's wording); identify the provider/service and show its communication with the owning service. Do not model a vendor-managed service as an internally hosted Container. |
| Analysis format | Write explanations, reasoning and trade-offs as full-sentence paragraphs under clear headings. Use bullets only to list components, elements or options (for example the containers of a diagram or the steps of a deployment), not to replace explanation. This applies to architecture analysis, not to a requested diagram's required output format. |

So sánh nhanh hai kiểu backend mà rule phân biệt:

| Tiêu chí | Modular monolith | Microservices |
|---|---|---|
| Mỗi module/service trên Container diagram | Một Container riêng (dù chung process) | Một Container riêng |
| Database | **Một** database dùng chung | **Mỗi service một** database, chỉ nối với service sở hữu |
| Gateway | Module tên `Filtering` (nếu có) | Gateway container |
| Discovery Service | Không cần | **Bắt buộc** (L2) |
| Module/tên bắt buộc | `Auth` nối với `Security` | `Discovery Service` |

## 3. Mandatory checks

These two checks are mandatory (precedence level 2) and the parts students most often forget:

| Check | Rule (nguyên văn) |
|---|---|
| **L1 Layered completeness** | Every component diagram of a backend service or module, and every N-Tier/layered design (component, class or package diagram, or a written architecture description), shows all four layers: Controller, Service, Domain Model and Repository. The Domain Model (entities and business rules) is its own layer: Controller → Service → Domain Model, the Service uses the Domain Model, and the Repository maps the Domain Model to and from the database (Repository → Domain Model, Repository → database). Never fold the Domain Model into the Service or the Repository, and never replace it with DTOs. |
| **L2 Discovery mandatory** | Every microservice design has a `Discovery Service` container. Every service registers with it (label "Registers / sends heartbeat") and the gateway resolves service instances through it (label "Resolves service instances"). A modular monolith does not need it, because its modules run in one process. |

Before finishing any architecture answer, check both; if the design (yours or the user's) misses one, add it, or, when you review, revise or explain an existing design, report it as an error and propose the fix, even when the question only asks about something else in that design.

```mermaid
flowchart LR
    C["Controller"] --> S["Service"] --> D["Domain Model"]
    R["Repository"] -- "maps" --> D
    R --> DB[("Database")]
    style D fill:#922B21,stroke:#641E16,color:#ffffff
    style C fill:#85BBF0,stroke:#5D82A8,color:#1a1a1a
    style S fill:#85BBF0,stroke:#5D82A8,color:#1a1a1a
    style R fill:#85BBF0,stroke:#5D82A8,color:#1a1a1a
    style DB fill:#438DD5,stroke:#2E6295,color:#ffffff
```

## 4. Design discussion (7 mục)

Whenever you produce, revise or review a system design (any C4 level, a deployment view, or an architecture answer), the analysis MUST contain these seven sections, in this order, each under its own heading. Write each section as short full-sentence paragraphs; use bullets only to list components or options. If a topic does not apply, keep the heading and say why in one sentence (for example "Not needed: a single organisation uses the system, so no tenant isolation is required").

| # | Section | Nội dung bắt buộc (nguyên văn) |
|---|---|---|
| 1 | Cloud data migration | Which data and components move to the cloud and which stay on-premises or on the client side, and the effects on latency, egress cost, data residency and compliance, the security boundary, data synchronisation and vendor lock-in. |
| 2 | Deployment strategy | Environments (dev, staging, prod), CI/CD, rolling, blue-green or canary releases, rollback, infrastructure as code, and where each container runs (container, Kubernetes, managed service). |
| 3 | Resilience | Discuss each mechanism the same way (why it is needed, where it sits, its key settings, its trade-offs): (a) asynchronous messaging with Kafka: topics, partitions, consumer groups, retry with a dead-letter queue, idempotent consumers; (b) circuit breaker with timeout and retry with backoff on every synchronous call to another service or external system; (c) rate limiting at the gateway, per user or per tenant; (d) replication: service replicas and database primary-replica or multi-AZ. |
| 4 | Observability | For Provider Portal, document Cloud Monitoring metrics, dashboards and alerts, Cloud Logging queries for correlated logs, and where Ops Agent runs. Name the SLOs and alert signals. Describe the trace mechanism and any limits. |
| 5 | Multi-tenancy | Decide with the multi-tenancy rules below; state the model (silo, bridge or pool) or why it is not needed. |
| 6 | Security service | The identity/auth service (OAuth2/OIDC, JWT), token checks at the gateway, authorisation, secret management, encryption at rest and in transit. |
| 7 | Instances and scaling | The instance count or autoscaling range of every container (and deployment node), shown on the diagram box as well. |

Diagram rules that follow from the discussion:
- Show the instance count on the box: "API Service x 3", or "Instances: 2..10" when it autoscales. *(Dự án bổ sung: vẽ thêm các box chồng lệch theo số instance — xem [[c4-rules/03-excalidraw-c4-drawing#4. Rule nhiều instance (quy ước dự án)|§4 Excalidraw]].)*
- Draw Kafka, the security/identity service and the observability stack as elements only when the requirements or the discussion rely on them; otherwise discuss them without drawing. Connect every element you draw.
- Every element must be connected, and connected enough: follow the connectivity rules below.

## 5. Connectivity

- Every person, container, component, database, queue and external system has at least one relationship; no box is left on its own and the diagram does not fall apart into separate groups.
- Each service that owns data links to its own database, and every database is used by its owning service.
- The gateway links to every backend service it exposes; clients do not bypass it.
- Each producer and each consumer links to the Kafka topic or queue it uses; a queue has at least one of each.
- Components link out to the containers and external systems they call, with the direction and purpose in the label.
- Layers link in order: Controller → Service → Domain Model, Repository → Domain Model (maps), Repository → database.
- In microservices, each service → `Discovery Service` ("Registers / sends heartbeat") and the gateway → `Discovery Service` ("Resolves service instances").

## 6. Multi-tenancy

- Multi-tenancy means one system serving several customer organisations whose data, users and configuration are isolated. Many users or many roles inside one organisation is not multi-tenancy (use RBAC).
- Apply it only when the problem signals it: a SaaS product sold to many organisations, sign-up or billing per organisation, "customers must not see each other's data", white-label branding, per-customer data residency. Otherwise write "Not needed:" and the reason in one sentence.
- When it applies, choose and justify a model: silo (a stack or database per tenant: strong isolation, regulated data, few large tenants), bridge (shared services, a database or schema per tenant) or pool (a shared database with tenant_id and row-level security: many small tenants, lowest cost). Tiering pool for small tenants and silo for enterprise tenants is acceptable.
- Show it on the design: a tenant management service with its own database, the tenant_id claim issued by the identity/security service, the gateway resolving the tenant, rate limits and quotas per tenant, and the tenant_id tag in observability.
- Tenancy does not replace "every microservice owns its own database".

## 7. Xử lý xung đột và thông tin thiếu

When course material conflicts with these rules, apply these rules and briefly state the modeling convention used. If a necessary fact is missing, mark it as an assumption or unknown instead of guessing.

## 🔗 Liên kết kiến thức
- [[c4-rules/00-index|C4 Rules]]
- [[c4-rules/02-c4-level-rules|C4 Level Rules]]
- [[c4-rules/03-excalidraw-c4-drawing|Excalidraw C4 Drawing]]
- [[c4-rules/04-c4-review-and-discussion|C4 Review and Discussion]]
- [[assignment-requirements/CommonRequirements_v1.0.pdf|Common Requirements]]
