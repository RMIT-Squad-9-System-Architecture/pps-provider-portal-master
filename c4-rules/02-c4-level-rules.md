---
tags: [c4-rules, c4, pps]
aliases: [C4 Level Rules, Universal C4 Rules]
source: "D:/CanvasHelper/Wrapper-Project/cter-ai-harness-service/prompts/skills/c4/ (level-*.md, universal-rules.md, critic-design.md, spec-shape.md, system.md)"
---
# 🧱 C4 Level Rules

> [!abstract] TL;DR
> Rule chi tiết cho từng level C4 (Context, Container, Component, Sequence), rule chung cho mọi sơ đồ và checklist critic. Nguồn là `prompts/skills/c4/`; nội dung rule giữ nguyên văn tiếng Anh. Nếu có xung đột, [[c4-rules/01-c4-modeling-rules|C4 Modeling Rules]] thắng.

**Điều hướng:** [[c4-rules/00-index|🏠 C4 Rules]] · ← Prev [[c4-rules/01-c4-modeling-rules|C4 Modeling Rules]] · Next → [[c4-rules/03-excalidraw-c4-drawing|Excalidraw C4 Drawing]]

## 1. Mục tiêu thiết kế

The goal is the smallest set of elements and relationships that covers every functional requirement of the problem statement, plus the infrastructure the design discussion relies on (message broker, identity/security service, gateway, observability) when a requirement or a non-functional requirement needs it. Never invent business scope; no duplicate elements that mean the same thing. Write names, descriptions and labels in the same language as the problem statement; descriptions under 12 words, labels under 6 words.

> Áp dụng cho dự án: SRS và Common Requirements viết bằng tiếng Anh nên tên element, mô tả và nhãn trên sơ đồ viết **tiếng Anh**.

## 2. Rule theo level

| Level | Rule (nguyên văn) |
|---|---|
| **Context** | Exactly one in-scope "system" (external=false) for the system being designed; "person" per actor role; "system" with external=true per external system. Include the frontend and backend in the in-scope system's description when present. No containers, components or boundaries. |
| **Container** | Produce one Container diagram with the relevant frontend and backend containers together; do not split them into separate frontend and backend diagrams. This limits the number of diagrams, not the number of containers in the diagram. Show specified vertical links between a gateway and the modules/services it routes to, as well as horizontal direct links between modules/services that communicate with one another. Do not show only gateway-to-module/service links or invent unsupported calls. One "system_boundary" for the system; its containers have "parent" = that boundary id. People and external systems stay outside (no parent). Self-hosted databases are kind "container" + variant "db"; managed third-party databases are external systems with external=true. For a modular monolith, create one Container per module even when modules share a process. Microservices always include a "Discovery Service" container: every service registers with it ("Registers / sends heartbeat") and the gateway resolves service instances through it ("Resolves service instances"); a modular monolith does not need one. In microservices every service owns its own database (one db container or managed external database per service, connected only to its owning service; never shared). Brokers: variant "queue". No components. Add a queue/broker, cache, worker or storage only when a requirement or a non-functional requirement (scale, availability, asynchronous processing) needs it. Give every internal container "instances" (a count, or an autoscaling range with "scaling"). |
| **Component** | One "container_boundary" for the most important container (usually the backend API); its components have "parent" = that boundary id. Components only for responsibilities a requirement needs (controller, service, domain model, repository per feature area; gateway client). A backend service or module (N-Tier/layered) always shows all four layers Controller → Service → Domain Model ← Repository (Repository → database); never fold the domain model into the service or repository. Include peer Containers only for direct dependencies: other modules in a modular monolith, or other services in microservices. Place each peer outside the focused boundary and draw dependencies from the calling component to the target Container; show specified horizontal dependencies between modules/services as well as vertical gateway dependencies; do not show only gateway links or invent calls. Do not add peer internals. Every component/layer connects to the other Containers and external systems it uses (outside the boundary), each relationship labelled with its direction and purpose; no component is left isolated. In microservices each service has its own database, connected only to that service. |
| **Sequence** | The single most important end-to-end flow. Participants are a FLAT list: no boundaries, no parent, external=false. Relationships are messages in time order (array order = top to bottom); include a reply only when it carries meaning; optional "phase" groups consecutive messages under a step heading. About 12 messages at most. |

## 3. Universal rules (mọi sơ đồ)

| # | Rule (nguyên văn) |
|---|---|
| U1 | ids: lower_snake_case ASCII (letters, digits, _), unique within a diagram; reuse the same id for the same thing across diagrams. |
| U2 | Every element and relationship lists in "covers" the requirement ids it demonstrates. An element with empty "covers" must still be an endpoint of a relationship that covers something; otherwise leave it out. |
| U3 | Every relationship has a short verb label; add "tech" (protocol) at container/component level. |
| U4 | Containers and components ALWAYS have "tech". People always have external=false. |
| U5 | Internal containers have "instances": a count ("3"), an autoscaling range ("2..10") or "auto"; add "scaling" ("fixed", "hpa" or "serverless") when known. People, external systems and components have no "instances". |
| U6 | Connectivity (the connectivity rules): every element has at least one relationship and the diagram is one connected graph; each database links to the service that owns it; each queue has a producer and a consumer. |
| U7 | "dir" is a layout hint: "D" from people to the system, "R" towards external systems, "D" towards databases. Use it to avoid crossing lines; omit when unsure. |

Ghi chú áp dụng khi vẽ Excalidraw: `id` (U1) dùng làm **element id / tên group** trong file Excalidraw để giữ thống nhất giữa các level; `covers` (U2) ghi bằng mã requirement của SRS (ví dụ `PP-LOGIN-S02`) trong bảng traceability của note đi kèm sơ đồ.

## 4. Spec trước khi vẽ

Trước khi vẽ, lập spec theo shape sau (có thể để trong note đi kèm sơ đồ) để kiểm tra coverage và connectivity:

```json
{ "title": "…",
  "elements": [ { "id": "…", "kind": "person|system|container|component|system_boundary|container_boundary",
                  "variant": "standard|db|queue", "external": false, "name": "…", "tech": "…", "desc": "…",
                  "parent": "boundary id or null", "covers": ["R1"],
                  "instances": "3 or 2..10 (internal containers only)", "scaling": "fixed|hpa|serverless" } ],
  "rels": [ { "from": "…", "to": "…", "label": "…", "tech": "…", "dir": "D|U|L|R", "phase": "sequence only", "covers": ["R2"] } ] }
```

## 5. Critic checklist (tự kiểm tra sau khi vẽ)

| # | Check | Rule (nguyên văn) |
|---|---|---|
| 5 | Instances | Every internal container has "instances" (a count, or an autoscaling range with "scaling"). |
| 6 | Infrastructure has a reason | A broker, cache, identity/security service or observability element is there because a requirement or a non-functional requirement needs it, and it is connected. |
| 7 | Connectivity | No orphan or disconnected element; fix every connectivity warning unless the problem statement makes it intentional (then say why in "issues"). |
| 8 | Layered completeness | A component diagram of a backend service/module has Controller, Service, Domain Model and Repository components, linked Controller → Service → Domain Model, Repository → Domain Model, Repository → database; add any missing layer (most often the Domain Model). |
| 9 | Discovery Service | A microservice design has a "Discovery Service" container, every service links to it (registers) and the gateway links to it (resolves instances); add it or the missing links. Not for a modular monolith. |

Khi **sửa** một sơ đồ đã có: keep every element, id and relationship that the change does not touch; apply exactly the requested change (and only the minimal follow-up edits it needs on other levels to stay consistent).

## 🔗 Liên kết kiến thức
- [[c4-rules/01-c4-modeling-rules|C4 Modeling Rules]]
- [[c4-rules/03-excalidraw-c4-drawing|Excalidraw C4 Drawing]]
- [[c4-rules/04-c4-review-and-discussion|C4 Review and Discussion]]
- [[technical-documents/c4/00-index|C4 Architecture]]
