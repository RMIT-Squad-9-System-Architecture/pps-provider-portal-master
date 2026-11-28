---

excalidraw-plugin: parsed
excalidraw-autoexport: svg
tags: [c4, excalidraw, security, resilience, pps]
aliases: [D07 Edge Security View, Provider Portal Edge Security View]

---
==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'. For more info check in plugin settings under 'Saving'


# Excalidraw Data

## Text Elements
[Edge, Security & Resilience View] Provider Portal backend - D07 working draft ^aed51be6

Two doors into the system: REST through the gateway, Kafka through the broker. Updated 2026-11-28 - v0.1, approved by the team (PQ-61).
Working view, not a submitted container diagram. Databases, other caches, external systems and internal pp.* links: D03 View 1, View 2 and D08. ^1c9e9516

Provider Portal [Software System] ^218f4b43

Accommodation Provider
[Person]
Provider account, also used
by the receptionist ^6d4754a2

Provider Web App
[Container: React SPA, headless UI]
Access token in memory, refresh
token in HttpOnly cookie ^de5ffac1

API Gateway
[Container: Spring Cloud Gateway]
Rate limit, token and key check, revocation check, instance breakers ^a9203a40

PMS Integration Service
[Container: Spring Boot]
PMS subscription, shared
rooms, partner bookings ^6f508c74

Token Revocation Store
[Container: Redis]
Revoked tokens; no answer
means 503 (fail closed) ^f0f2c559

Account Service x 2
[Container: Spring Boot]
Only issuer of signed and
encrypted JWE tokens ^976f9c8b

Catalogue Service
[Container: Spring Boot]
Branches, rooms, images,
discounts, cities ^acbfa7b3

Rating Service
[Container: Spring Boot]
Rating statistics and
reviews from CP ^d94f236d

Booking Service x 2
[Container: Spring Boot]
Either instance serves REST
and Kafka requests ^b390f4f9

Discovery Service x 2
[Container: Eureka peers]
Registry of instances; one credential per service ^d989b1be

Search Service x 2
[Container: Spring Boot]
Answers CP search requests ^693c8eee

Event Notification Service
[Container: Spring Boot]
Regional event suggestions ^2116c552

Kafka Broker
[Container: Apache Kafka]
Shared with CP; topic ACLs, PP quota 5 MiB/s (proposed) ^04d82cf5

Customer Portal
[Software System: partner]
Books rooms, searches,
reads booking status ^feaefbe7

Shared PMS
[Software System: partner]
Forwards partner bookings ^70f87ac1

Uses [HTTPS] ^065e1463

Calls REST APIs with JWE,
refresh cookie on /auth only
[HTTPS/JSON] ^dcc67656

Cities, booking status
with partner key
[HTTPS/JSON] ^e91a4ada

Routes /pms [REST] ^fd2d03a2

Checks revoked tokens,
read only [Redis] ^41b32ef2

Routes /auth, /providers
[REST] ^e2182ac4

Routes /branches, /rooms,
/discounts, /locations
[REST] ^2305e41d

Resolves service
instances [HTTP] ^45a5e476

Routes /ratings
[REST] ^a671a907

Routes /bookings to a
healthy instance [REST] ^5f5c3588

Revokes
tokens
[Redis] ^e91da021

Registers /
sends heartbeat
[HTTP] ^f93a03bb

Registers /
sends heartbeat
[HTTP] ^3743b677

Registers /
sends heartbeat
[HTTP] ^10e6bef5

Registers /
sends heartbeat
[HTTP] ^d17166f6

Registers /
sends heartbeat
[HTTP] ^cf54ae76

Registers /
sends heartbeat
[HTTP] ^a7c80f33

Registers /
sends heartbeat
[HTTP] ^7a1a3535

Consumes and
publishes
[Kafka] ^fe12130e

Consumes as one
group, publishes
[Kafka] ^1e1d9073

Consumes, publishes [Kafka] ^8e558533

Consumes, publishes [Kafka] ^7fc3294f

Booking and search
requests, outcomes
[Kafka, SASL] ^0c9ce8c6

Partner-room messages
[Kafka, SASL] ^542d0665

Rules behind this view
Decided 2026-11-25
E1  No answer from the revocation store: the gateway
     refuses the request with 503.
E2  Access token 15 minutes in memory; refresh token
     7 days in an HttpOnly cookie.

Approved 2026-11-28 (PQ-61)
E3  JWE wraps a token signed by Account Service.
E4  Revoke the whole session; empty store is not trusted.
E5  Refresh rotates; reuse after 10 s ends the session.
E6  REST limit in gateway memory, Kafka limit by quota.
E7  One circuit breaker per service instance.
E8  Retry a write only if it was never delivered.
E9  One Discovery credential per service;
     self-preservation off.
E10 Readiness ignores databases, so one failed shard
     does not remove an instance.
E12 Gateway proves itself to partner endpoints.
E13 Locking an account keeps open sessions.

Needs Customer Portal agreement (PQ-53)
E11 5 MiB/s quota split over seven PP users. ^99a2b29e

Legend ^787f6df4

Person ^a9ef99c7

Container (application or data store) ^11b876c5

External / partner software system ^46d6e197

Boundary (dashed frame) ^e2f91943

Synchronous call (HTTPS, REST, Redis) ^4bd61fdf

Asynchronous message (Kafka) ^f91574f7

Stacked boxes = number of running instances
Arrow points from caller to callee
Account, Catalogue and Rating also use Kafka
(internal topics, CP ratings): see D03 View 2
Search and Event have no REST route ^51fe4ad8

%%
## Drawing
```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
  "elements": [
    {
      "id": "aed51be6",
      "type": "text",
      "x": 370,
      "y": -420,
      "width": 1297.92,
      "height": 36.8,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1000,
      "version": 1,
      "versionNonce": 7007,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "[Edge, Security & Resilience View] Provider Portal backend - D07 working draft",
      "originalText": "[Edge, Security & Resilience View] Provider Portal backend - D07 working draft",
      "rawText": "[Edge, Security & Resilience View] Provider Portal backend - D07 working draft",
      "fontSize": 32,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "1c9e9516",
      "type": "text",
      "x": 370,
      "y": -372,
      "width": 1338.48,
      "height": 41.4,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1001,
      "version": 1,
      "versionNonce": 7014,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Two doors into the system: REST through the gateway, Kafka through the broker. Updated 2026-11-28 - v0.1, approved by the team (PQ-61).\nWorking view, not a submitted container diagram. Databases, other caches, external systems and internal pp.* links: D03 View 1, View 2 and D08.",
      "originalText": "Two doors into the system: REST through the gateway, Kafka through the broker. Updated 2026-11-28 - v0.1, approved by the team (PQ-61).\nWorking view, not a submitted container diagram. Databases, other caches, external systems and internal pp.* links: D03 View 1, View 2 and D08.",
      "rawText": "Two doors into the system: REST through the gateway, Kafka through the broker. Updated 2026-11-28 - v0.1, approved by the team (PQ-61).\nWorking view, not a submitted container diagram. Databases, other caches, external systems and internal pp.* links: D03 View 1, View 2 and D08.",
      "fontSize": 18,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "pp_boundary",
      "type": "rectangle",
      "x": 370,
      "y": -290,
      "width": 2400,
      "height": 1960,
      "angle": 0,
      "strokeColor": "#444444",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1002,
      "version": 1,
      "versionNonce": 7021,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "218f4b43",
      "type": "text",
      "x": 390,
      "y": 1634,
      "width": 411.84000000000003,
      "height": 27.599999999999998,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1003,
      "version": 1,
      "versionNonce": 7028,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Provider Portal [Software System]",
      "originalText": "Provider Portal [Software System]",
      "rawText": "Provider Portal [Software System]",
      "fontSize": 24,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "accommodation_provider-head",
      "type": "ellipse",
      "x": 65,
      "y": -292,
      "width": 70,
      "height": 70,
      "angle": 0,
      "strokeColor": "#052E56",
      "backgroundColor": "#08427B",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-accommodation_provider"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1004,
      "version": 1,
      "versionNonce": 7035,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "accommodation_provider",
      "type": "rectangle",
      "x": -40,
      "y": -230,
      "width": 280,
      "height": 110,
      "angle": 0,
      "strokeColor": "#052E56",
      "backgroundColor": "#08427B",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-accommodation_provider"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1005,
      "version": 1,
      "versionNonce": 7042,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "6d4754a2"
        },
        {
          "type": "arrow",
          "id": "r_provider_web"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "6d4754a2",
      "type": "text",
      "x": -12.320000000000007,
      "y": -211.8,
      "width": 224.64000000000001,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#ffffff",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-accommodation_provider"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1006,
      "version": 1,
      "versionNonce": 7049,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Accommodation Provider\n[Person]\nProvider account, also used\nby the receptionist",
      "originalText": "Accommodation Provider\n[Person]\nProvider account, also used\nby the receptionist",
      "rawText": "Accommodation Provider\n[Person]\nProvider account, also used\nby the receptionist",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "accommodation_provider",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "provider_web_app",
      "type": "rectangle",
      "x": 900,
      "y": -250,
      "width": 400,
      "height": 130,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-provider_web_app"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1007,
      "version": 1,
      "versionNonce": 7056,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "de5ffac1"
        },
        {
          "type": "arrow",
          "id": "r_provider_web"
        },
        {
          "type": "arrow",
          "id": "r_web_gw"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "de5ffac1",
      "type": "text",
      "x": 954.4,
      "y": -221.8,
      "width": 291.2,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#111827",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-provider_web_app"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1008,
      "version": 1,
      "versionNonce": 7063,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Provider Web App\n[Container: React SPA, headless UI]\nAccess token in memory, refresh\ntoken in HttpOnly cookie",
      "originalText": "Provider Web App\n[Container: React SPA, headless UI]\nAccess token in memory, refresh\ntoken in HttpOnly cookie",
      "rawText": "Provider Web App\n[Container: React SPA, headless UI]\nAccess token in memory, refresh\ntoken in HttpOnly cookie",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "provider_web_app",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "api_gateway",
      "type": "rectangle",
      "x": 430,
      "y": 110,
      "width": 2260,
      "height": 150,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-api_gateway"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1009,
      "version": 1,
      "versionNonce": 7070,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "a9203a40"
        },
        {
          "type": "arrow",
          "id": "r_web_gw"
        },
        {
          "type": "arrow",
          "id": "r_cp_gw"
        },
        {
          "type": "arrow",
          "id": "r_gw_pms"
        },
        {
          "type": "arrow",
          "id": "r_gw_rev"
        },
        {
          "type": "arrow",
          "id": "r_gw_acc"
        },
        {
          "type": "arrow",
          "id": "r_gw_cat"
        },
        {
          "type": "arrow",
          "id": "r_gw_disc"
        },
        {
          "type": "arrow",
          "id": "r_gw_rat"
        },
        {
          "type": "arrow",
          "id": "r_gw_book"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "a9203a40",
      "type": "text",
      "x": 1277.12,
      "y": 157.4,
      "width": 565.76,
      "height": 55.199999999999996,
      "angle": 0,
      "strokeColor": "#111827",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-api_gateway"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1010,
      "version": 1,
      "versionNonce": 7077,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "API Gateway\n[Container: Spring Cloud Gateway]\nRate limit, token and key check, revocation check, instance breakers",
      "originalText": "API Gateway\n[Container: Spring Cloud Gateway]\nRate limit, token and key check, revocation check, instance breakers",
      "rawText": "API Gateway\n[Container: Spring Cloud Gateway]\nRate limit, token and key check, revocation check, instance breakers",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "api_gateway",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "pms_integration_service",
      "type": "rectangle",
      "x": 430,
      "y": 560,
      "width": 280,
      "height": 190,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-pms_integration_service"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1011,
      "version": 1,
      "versionNonce": 7084,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "6f508c74"
        },
        {
          "type": "arrow",
          "id": "r_gw_pms"
        },
        {
          "type": "arrow",
          "id": "r_pms_disc"
        },
        {
          "type": "arrow",
          "id": "r_pms_kafka"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "6f508c74",
      "type": "text",
      "x": 470.15999999999997,
      "y": 618.2,
      "width": 199.68,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#111827",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-pms_integration_service"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1012,
      "version": 1,
      "versionNonce": 7091,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "PMS Integration Service\n[Container: Spring Boot]\nPMS subscription, shared\nrooms, partner bookings",
      "originalText": "PMS Integration Service\n[Container: Spring Boot]\nPMS subscription, shared\nrooms, partner bookings",
      "rawText": "PMS Integration Service\n[Container: Spring Boot]\nPMS subscription, shared\nrooms, partner bookings",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "pms_integration_service",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "token_revocation_store-bot",
      "type": "ellipse",
      "x": 830,
      "y": 737,
      "width": 260,
      "height": 26,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-revocation_store"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1013,
      "version": 1,
      "versionNonce": 7098,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "token_revocation_store",
      "type": "rectangle",
      "x": 830,
      "y": 560,
      "width": 260,
      "height": 190,
      "angle": 0,
      "strokeColor": "transparent",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-revocation_store"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1014,
      "version": 1,
      "versionNonce": 7105,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "f0f2c559"
        },
        {
          "type": "arrow",
          "id": "r_gw_rev"
        },
        {
          "type": "arrow",
          "id": "r_acc_rev"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "token_revocation_store-l",
      "type": "line",
      "x": 830,
      "y": 560,
      "width": 0,
      "height": 190,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-revocation_store"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1015,
      "version": 1,
      "versionNonce": 7112,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          190
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": null,
      "endBinding": null,
      "startArrowhead": null,
      "endArrowhead": null
    },
    {
      "id": "token_revocation_store-r",
      "type": "line",
      "x": 1090,
      "y": 560,
      "width": 0,
      "height": 190,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-revocation_store"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1016,
      "version": 1,
      "versionNonce": 7119,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          190
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": null,
      "endBinding": null,
      "startArrowhead": null,
      "endArrowhead": null
    },
    {
      "id": "token_revocation_store-top",
      "type": "ellipse",
      "x": 830,
      "y": 547,
      "width": 260,
      "height": 26,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-revocation_store"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1017,
      "version": 1,
      "versionNonce": 7126,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "f0f2c559",
      "type": "text",
      "x": 856,
      "y": 618.2,
      "width": 208,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#111827",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-revocation_store"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1018,
      "version": 1,
      "versionNonce": 7133,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Token Revocation Store\n[Container: Redis]\nRevoked tokens; no answer\nmeans 503 (fail closed)",
      "originalText": "Token Revocation Store\n[Container: Redis]\nRevoked tokens; no answer\nmeans 503 (fail closed)",
      "rawText": "Token Revocation Store\n[Container: Redis]\nRevoked tokens; no answer\nmeans 503 (fail closed)",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "token_revocation_store",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "account_service-back1",
      "type": "rectangle",
      "x": 1260,
      "y": 570,
      "width": 290,
      "height": 190,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-account_service"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1019,
      "version": 1,
      "versionNonce": 7140,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "account_service",
      "type": "rectangle",
      "x": 1250,
      "y": 560,
      "width": 290,
      "height": 190,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-account_service"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1020,
      "version": 1,
      "versionNonce": 7147,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "976f9c8b"
        },
        {
          "type": "arrow",
          "id": "r_gw_acc"
        },
        {
          "type": "arrow",
          "id": "r_acc_rev"
        },
        {
          "type": "arrow",
          "id": "r_acc_disc"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "976f9c8b",
      "type": "text",
      "x": 1291,
      "y": 618.2,
      "width": 208,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#111827",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-account_service"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1021,
      "version": 1,
      "versionNonce": 7154,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Account Service x 2\n[Container: Spring Boot]\nOnly issuer of signed and\nencrypted JWE tokens",
      "originalText": "Account Service x 2\n[Container: Spring Boot]\nOnly issuer of signed and\nencrypted JWE tokens",
      "rawText": "Account Service x 2\n[Container: Spring Boot]\nOnly issuer of signed and\nencrypted JWE tokens",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "account_service",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "catalogue_service",
      "type": "rectangle",
      "x": 1640,
      "y": 560,
      "width": 270,
      "height": 190,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-catalogue_service"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1022,
      "version": 1,
      "versionNonce": 7161,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "acbfa7b3"
        },
        {
          "type": "arrow",
          "id": "r_gw_cat"
        },
        {
          "type": "arrow",
          "id": "r_cat_disc"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "acbfa7b3",
      "type": "text",
      "x": 1675.16,
      "y": 618.2,
      "width": 199.68,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#111827",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-catalogue_service"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1023,
      "version": 1,
      "versionNonce": 7168,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Catalogue Service\n[Container: Spring Boot]\nBranches, rooms, images,\ndiscounts, cities",
      "originalText": "Catalogue Service\n[Container: Spring Boot]\nBranches, rooms, images,\ndiscounts, cities",
      "rawText": "Catalogue Service\n[Container: Spring Boot]\nBranches, rooms, images,\ndiscounts, cities",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "catalogue_service",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "rating_service",
      "type": "rectangle",
      "x": 2080,
      "y": 560,
      "width": 250,
      "height": 190,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-rating_service"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1024,
      "version": 1,
      "versionNonce": 7175,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "d94f236d"
        },
        {
          "type": "arrow",
          "id": "r_gw_rat"
        },
        {
          "type": "arrow",
          "id": "r_rat_disc"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "d94f236d",
      "type": "text",
      "x": 2105.16,
      "y": 618.2,
      "width": 199.68,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#111827",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-rating_service"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1025,
      "version": 1,
      "versionNonce": 7182,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Rating Service\n[Container: Spring Boot]\nRating statistics and\nreviews from CP",
      "originalText": "Rating Service\n[Container: Spring Boot]\nRating statistics and\nreviews from CP",
      "rawText": "Rating Service\n[Container: Spring Boot]\nRating statistics and\nreviews from CP",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "rating_service",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "booking_service-back1",
      "type": "rectangle",
      "x": 2410,
      "y": 570,
      "width": 290,
      "height": 190,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_service"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1026,
      "version": 1,
      "versionNonce": 7189,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "booking_service",
      "type": "rectangle",
      "x": 2400,
      "y": 560,
      "width": 290,
      "height": 190,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_service"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1027,
      "version": 1,
      "versionNonce": 7196,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "b390f4f9"
        },
        {
          "type": "arrow",
          "id": "r_gw_book"
        },
        {
          "type": "arrow",
          "id": "r_book_disc"
        },
        {
          "type": "arrow",
          "id": "r_book_kafka"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "b390f4f9",
      "type": "text",
      "x": 2432.68,
      "y": 618.2,
      "width": 224.64000000000001,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#111827",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_service"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1028,
      "version": 1,
      "versionNonce": 7203,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Booking Service x 2\n[Container: Spring Boot]\nEither instance serves REST\nand Kafka requests",
      "originalText": "Booking Service x 2\n[Container: Spring Boot]\nEither instance serves REST\nand Kafka requests",
      "rawText": "Booking Service x 2\n[Container: Spring Boot]\nEither instance serves REST\nand Kafka requests",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "booking_service",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "discovery_service-back1",
      "type": "rectangle",
      "x": 960,
      "y": 1010,
      "width": 1340,
      "height": 130,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-discovery_service"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1029,
      "version": 1,
      "versionNonce": 7210,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "discovery_service",
      "type": "rectangle",
      "x": 950,
      "y": 1000,
      "width": 1340,
      "height": 130,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-discovery_service"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1030,
      "version": 1,
      "versionNonce": 7217,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "d989b1be"
        },
        {
          "type": "arrow",
          "id": "r_gw_disc"
        },
        {
          "type": "arrow",
          "id": "r_acc_disc"
        },
        {
          "type": "arrow",
          "id": "r_cat_disc"
        },
        {
          "type": "arrow",
          "id": "r_rat_disc"
        },
        {
          "type": "arrow",
          "id": "r_pms_disc"
        },
        {
          "type": "arrow",
          "id": "r_book_disc"
        },
        {
          "type": "arrow",
          "id": "r_sea_disc"
        },
        {
          "type": "arrow",
          "id": "r_evt_disc"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "d989b1be",
      "type": "text",
      "x": 1416.1599999999999,
      "y": 1037.4,
      "width": 407.68,
      "height": 55.199999999999996,
      "angle": 0,
      "strokeColor": "#111827",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-discovery_service"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1031,
      "version": 1,
      "versionNonce": 7224,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Discovery Service x 2\n[Container: Eureka peers]\nRegistry of instances; one credential per service",
      "originalText": "Discovery Service x 2\n[Container: Eureka peers]\nRegistry of instances; one credential per service",
      "rawText": "Discovery Service x 2\n[Container: Eureka peers]\nRegistry of instances; one credential per service",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "discovery_service",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "search_service-back1",
      "type": "rectangle",
      "x": 1160,
      "y": 1300,
      "width": 290,
      "height": 130,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-search_service"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1032,
      "version": 1,
      "versionNonce": 7231,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "search_service",
      "type": "rectangle",
      "x": 1150,
      "y": 1290,
      "width": 290,
      "height": 130,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-search_service"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1033,
      "version": 1,
      "versionNonce": 7238,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "693c8eee"
        },
        {
          "type": "arrow",
          "id": "r_sea_disc"
        },
        {
          "type": "arrow",
          "id": "r_sea_kafka"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "693c8eee",
      "type": "text",
      "x": 1186.84,
      "y": 1327.4,
      "width": 216.32,
      "height": 55.199999999999996,
      "angle": 0,
      "strokeColor": "#111827",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-search_service"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1034,
      "version": 1,
      "versionNonce": 7245,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Search Service x 2\n[Container: Spring Boot]\nAnswers CP search requests",
      "originalText": "Search Service x 2\n[Container: Spring Boot]\nAnswers CP search requests",
      "rawText": "Search Service x 2\n[Container: Spring Boot]\nAnswers CP search requests",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "search_service",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "event_notification_service",
      "type": "rectangle",
      "x": 1800,
      "y": 1290,
      "width": 290,
      "height": 130,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-event_notification_service"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1035,
      "version": 1,
      "versionNonce": 7252,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "2116c552"
        },
        {
          "type": "arrow",
          "id": "r_evt_disc"
        },
        {
          "type": "arrow",
          "id": "r_evt_kafka"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "2116c552",
      "type": "text",
      "x": 1836.84,
      "y": 1327.4,
      "width": 216.32,
      "height": 55.199999999999996,
      "angle": 0,
      "strokeColor": "#111827",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-event_notification_service"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1036,
      "version": 1,
      "versionNonce": 7259,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Event Notification Service\n[Container: Spring Boot]\nRegional event suggestions",
      "originalText": "Event Notification Service\n[Container: Spring Boot]\nRegional event suggestions",
      "rawText": "Event Notification Service\n[Container: Spring Boot]\nRegional event suggestions",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "event_notification_service",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "kafka_broker",
      "type": "rectangle",
      "x": 430,
      "y": 1520,
      "width": 2260,
      "height": 100,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-kafka_broker"
      ],
      "frameId": null,
      "roundness": {
        "type": 2
      },
      "seed": 1037,
      "version": 1,
      "versionNonce": 7266,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "04d82cf5"
        },
        {
          "type": "arrow",
          "id": "r_pms_kafka"
        },
        {
          "type": "arrow",
          "id": "r_book_kafka"
        },
        {
          "type": "arrow",
          "id": "r_sea_kafka"
        },
        {
          "type": "arrow",
          "id": "r_evt_kafka"
        },
        {
          "type": "arrow",
          "id": "r_cp_kafka"
        },
        {
          "type": "arrow",
          "id": "r_spms_kafka"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "04d82cf5",
      "type": "text",
      "x": 1331.2,
      "y": 1542.4,
      "width": 457.6,
      "height": 55.199999999999996,
      "angle": 0,
      "strokeColor": "#111827",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-kafka_broker"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1038,
      "version": 1,
      "versionNonce": 7273,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Kafka Broker\n[Container: Apache Kafka]\nShared with CP; topic ACLs, PP quota 5 MiB/s (proposed)",
      "originalText": "Kafka Broker\n[Container: Apache Kafka]\nShared with CP; topic ACLs, PP quota 5 MiB/s (proposed)",
      "rawText": "Kafka Broker\n[Container: Apache Kafka]\nShared with CP; topic ACLs, PP quota 5 MiB/s (proposed)",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "kafka_broker",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "customer_portal",
      "type": "rectangle",
      "x": 3180,
      "y": 105,
      "width": 300,
      "height": 150,
      "angle": 0,
      "strokeColor": "#6B6B6B",
      "backgroundColor": "#999999",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-customer_portal"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1039,
      "version": 1,
      "versionNonce": 7280,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "feaefbe7"
        },
        {
          "type": "arrow",
          "id": "r_cp_gw"
        },
        {
          "type": "arrow",
          "id": "r_cp_kafka"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "feaefbe7",
      "type": "text",
      "x": 3221.84,
      "y": 143.2,
      "width": 216.32,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#111827",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-customer_portal"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1040,
      "version": 1,
      "versionNonce": 7287,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Customer Portal\n[Software System: partner]\nBooks rooms, searches,\nreads booking status",
      "originalText": "Customer Portal\n[Software System: partner]\nBooks rooms, searches,\nreads booking status",
      "rawText": "Customer Portal\n[Software System: partner]\nBooks rooms, searches,\nreads booking status",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "customer_portal",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "shared_pms",
      "type": "rectangle",
      "x": 3180,
      "y": 1590,
      "width": 300,
      "height": 120,
      "angle": 0,
      "strokeColor": "#6B6B6B",
      "backgroundColor": "#999999",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-shared_pms"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1041,
      "version": 1,
      "versionNonce": 7294,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "70f87ac1"
        },
        {
          "type": "arrow",
          "id": "r_spms_kafka"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "70f87ac1",
      "type": "text",
      "x": 3221.84,
      "y": 1622.4,
      "width": 216.32,
      "height": 55.199999999999996,
      "angle": 0,
      "strokeColor": "#111827",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-shared_pms"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1042,
      "version": 1,
      "versionNonce": 7301,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Shared PMS\n[Software System: partner]\nForwards partner bookings",
      "originalText": "Shared PMS\n[Software System: partner]\nForwards partner bookings",
      "rawText": "Shared PMS\n[Software System: partner]\nForwards partner bookings",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "shared_pms",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_provider_web",
      "type": "arrow",
      "x": 246,
      "y": -175,
      "width": 648,
      "height": 0,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1043,
      "version": 1,
      "versionNonce": 7308,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "065e1463"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          648,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "accommodation_provider",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      },
      "endBinding": {
        "elementId": "provider_web_app",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5769230769230769
        ]
      }
    },
    {
      "id": "065e1463",
      "type": "text",
      "x": 526.32,
      "y": -183.05,
      "width": 87.36,
      "height": 16.099999999999998,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1044,
      "version": 1,
      "versionNonce": 7315,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Uses [HTTPS]",
      "originalText": "Uses [HTTPS]",
      "rawText": "Uses [HTTPS]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_provider_web",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_web_gw",
      "type": "arrow",
      "x": 1100,
      "y": -114,
      "width": 0,
      "height": 218,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1045,
      "version": 1,
      "versionNonce": 7322,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "dcc67656"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          218
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "provider_web_app",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "api_gateway",
        "mode": "orbit",
        "fixedPoint": [
          0.29646017699115046,
          0.5001
        ]
      }
    },
    {
      "id": "dcc67656",
      "type": "text",
      "x": 998.08,
      "y": -29.15,
      "width": 203.84,
      "height": 48.3,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1046,
      "version": 1,
      "versionNonce": 7329,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Calls REST APIs with JWE,\nrefresh cookie on /auth only\n[HTTPS/JSON]",
      "originalText": "Calls REST APIs with JWE,\nrefresh cookie on /auth only\n[HTTPS/JSON]",
      "rawText": "Calls REST APIs with JWE,\nrefresh cookie on /auth only\n[HTTPS/JSON]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_web_gw",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_cp_gw",
      "type": "arrow",
      "x": 3174,
      "y": 180,
      "width": 478,
      "height": 0,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1047,
      "version": 1,
      "versionNonce": 7336,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "e91a4ada"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          -478,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "customer_portal",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      },
      "endBinding": {
        "elementId": "api_gateway",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.4666666666666667
        ]
      }
    },
    {
      "id": "e91a4ada",
      "type": "text",
      "x": 2854.92,
      "y": 155.85,
      "width": 160.16,
      "height": 48.3,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1048,
      "version": 1,
      "versionNonce": 7343,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Cities, booking status\nwith partner key\n[HTTPS/JSON]",
      "originalText": "Cities, booking status\nwith partner key\n[HTTPS/JSON]",
      "rawText": "Cities, booking status\nwith partner key\n[HTTPS/JSON]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_cp_gw",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_gw_pms",
      "type": "arrow",
      "x": 570,
      "y": 266,
      "width": 0,
      "height": 288,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1049,
      "version": 1,
      "versionNonce": 7350,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "fd2d03a2"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          288
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "api_gateway",
        "mode": "orbit",
        "fixedPoint": [
          0.061946902654867256,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "pms_integration_service",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "fd2d03a2",
      "type": "text",
      "x": 504.48,
      "y": 401.95,
      "width": 131.04,
      "height": 16.099999999999998,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1050,
      "version": 1,
      "versionNonce": 7357,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Routes /pms [REST]",
      "originalText": "Routes /pms [REST]",
      "rawText": "Routes /pms [REST]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_gw_pms",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_gw_rev",
      "type": "arrow",
      "x": 960,
      "y": 266,
      "width": 0,
      "height": 274,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1051,
      "version": 1,
      "versionNonce": 7364,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "41b32ef2"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          274
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "api_gateway",
        "mode": "orbit",
        "fixedPoint": [
          0.2345132743362832,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "token_revocation_store",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "41b32ef2",
      "type": "text",
      "x": 879.92,
      "y": 386.9,
      "width": 160.16,
      "height": 32.199999999999996,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1052,
      "version": 1,
      "versionNonce": 7371,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Checks revoked tokens,\nread only [Redis]",
      "originalText": "Checks revoked tokens,\nread only [Redis]",
      "rawText": "Checks revoked tokens,\nread only [Redis]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_gw_rev",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_gw_acc",
      "type": "arrow",
      "x": 1395,
      "y": 266,
      "width": 0,
      "height": 288,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1053,
      "version": 1,
      "versionNonce": 7378,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "e2182ac4"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          288
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "api_gateway",
        "mode": "orbit",
        "fixedPoint": [
          0.4269911504424779,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "account_service",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "e2182ac4",
      "type": "text",
      "x": 1307.64,
      "y": 393.9,
      "width": 174.72,
      "height": 32.199999999999996,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1054,
      "version": 1,
      "versionNonce": 7385,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Routes /auth, /providers\n[REST]",
      "originalText": "Routes /auth, /providers\n[REST]",
      "rawText": "Routes /auth, /providers\n[REST]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_gw_acc",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_gw_cat",
      "type": "arrow",
      "x": 1730,
      "y": 266,
      "width": 0,
      "height": 288,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1055,
      "version": 1,
      "versionNonce": 7392,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "2305e41d"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          288
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "api_gateway",
        "mode": "orbit",
        "fixedPoint": [
          0.5752212389380531,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "catalogue_service",
        "mode": "orbit",
        "fixedPoint": [
          0.3333333333333333,
          0.5001
        ]
      }
    },
    {
      "id": "2305e41d",
      "type": "text",
      "x": 1639,
      "y": 385.85,
      "width": 182,
      "height": 48.3,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1056,
      "version": 1,
      "versionNonce": 7399,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Routes /branches, /rooms,\n/discounts, /locations\n[REST]",
      "originalText": "Routes /branches, /rooms,\n/discounts, /locations\n[REST]",
      "rawText": "Routes /branches, /rooms,\n/discounts, /locations\n[REST]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_gw_cat",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_gw_disc",
      "type": "arrow",
      "x": 1995,
      "y": 266,
      "width": 0,
      "height": 728,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1057,
      "version": 1,
      "versionNonce": 7406,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "45a5e476"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          728
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "api_gateway",
        "mode": "orbit",
        "fixedPoint": [
          0.6924778761061947,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "discovery_service",
        "mode": "orbit",
        "fixedPoint": [
          0.7798507462686567,
          0.5001
        ]
      }
    },
    {
      "id": "45a5e476",
      "type": "text",
      "x": 1936.76,
      "y": 613.9,
      "width": 116.48,
      "height": 32.199999999999996,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1058,
      "version": 1,
      "versionNonce": 7413,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Resolves service\ninstances [HTTP]",
      "originalText": "Resolves service\ninstances [HTTP]",
      "rawText": "Resolves service\ninstances [HTTP]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_gw_disc",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_gw_rat",
      "type": "arrow",
      "x": 2205,
      "y": 266,
      "width": 0,
      "height": 288,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1059,
      "version": 1,
      "versionNonce": 7420,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "a671a907"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          288
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "api_gateway",
        "mode": "orbit",
        "fixedPoint": [
          0.7853982300884956,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "rating_service",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "a671a907",
      "type": "text",
      "x": 2150.4,
      "y": 393.9,
      "width": 109.2,
      "height": 32.199999999999996,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1060,
      "version": 1,
      "versionNonce": 7427,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Routes /ratings\n[REST]",
      "originalText": "Routes /ratings\n[REST]",
      "rawText": "Routes /ratings\n[REST]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_gw_rat",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_gw_book",
      "type": "arrow",
      "x": 2545,
      "y": 266,
      "width": 0,
      "height": 288,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1061,
      "version": 1,
      "versionNonce": 7434,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "5f5c3588"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          288
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "api_gateway",
        "mode": "orbit",
        "fixedPoint": [
          0.9358407079646017,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "booking_service",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "5f5c3588",
      "type": "text",
      "x": 2461.28,
      "y": 393.9,
      "width": 167.44,
      "height": 32.199999999999996,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1062,
      "version": 1,
      "versionNonce": 7441,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Routes /bookings to a\nhealthy instance [REST]",
      "originalText": "Routes /bookings to a\nhealthy instance [REST]",
      "rawText": "Routes /bookings to a\nhealthy instance [REST]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_gw_book",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_acc_rev",
      "type": "arrow",
      "x": 1244,
      "y": 655,
      "width": 148,
      "height": 0,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1063,
      "version": 1,
      "versionNonce": 7448,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "e91da021"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          -148,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "account_service",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      },
      "endBinding": {
        "elementId": "token_revocation_store",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      }
    },
    {
      "id": "e91da021",
      "type": "text",
      "x": 1144.52,
      "y": 630.85,
      "width": 50.96,
      "height": 48.3,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1064,
      "version": 1,
      "versionNonce": 7455,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Revokes\ntokens\n[Redis]",
      "originalText": "Revokes\ntokens\n[Redis]",
      "rawText": "Revokes\ntokens\n[Redis]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_acc_rev",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_acc_disc",
      "type": "arrow",
      "x": 1395,
      "y": 766,
      "width": 0,
      "height": 228,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1065,
      "version": 1,
      "versionNonce": 7462,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "f93a03bb"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          228
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "account_service",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "discovery_service",
        "mode": "orbit",
        "fixedPoint": [
          0.332089552238806,
          0.5001
        ]
      }
    },
    {
      "id": "f93a03bb",
      "type": "text",
      "x": 1340.4,
      "y": 855.85,
      "width": 109.2,
      "height": 48.3,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1066,
      "version": 1,
      "versionNonce": 7469,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Registers /\nsends heartbeat\n[HTTP]",
      "originalText": "Registers /\nsends heartbeat\n[HTTP]",
      "rawText": "Registers /\nsends heartbeat\n[HTTP]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_acc_disc",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_cat_disc",
      "type": "arrow",
      "x": 1775,
      "y": 756,
      "width": 0,
      "height": 238,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1067,
      "version": 1,
      "versionNonce": 7476,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "3743b677"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          238
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "catalogue_service",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "discovery_service",
        "mode": "orbit",
        "fixedPoint": [
          0.6156716417910447,
          0.5001
        ]
      }
    },
    {
      "id": "3743b677",
      "type": "text",
      "x": 1720.4,
      "y": 850.85,
      "width": 109.2,
      "height": 48.3,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1068,
      "version": 1,
      "versionNonce": 7483,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Registers /\nsends heartbeat\n[HTTP]",
      "originalText": "Registers /\nsends heartbeat\n[HTTP]",
      "rawText": "Registers /\nsends heartbeat\n[HTTP]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_cat_disc",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_rat_disc",
      "type": "arrow",
      "x": 2205,
      "y": 756,
      "width": 0,
      "height": 238,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1069,
      "version": 1,
      "versionNonce": 7490,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "10e6bef5"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          238
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "rating_service",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "discovery_service",
        "mode": "orbit",
        "fixedPoint": [
          0.9365671641791045,
          0.5001
        ]
      }
    },
    {
      "id": "10e6bef5",
      "type": "text",
      "x": 2150.4,
      "y": 850.85,
      "width": 109.2,
      "height": 48.3,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1070,
      "version": 1,
      "versionNonce": 7497,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Registers /\nsends heartbeat\n[HTTP]",
      "originalText": "Registers /\nsends heartbeat\n[HTTP]",
      "rawText": "Registers /\nsends heartbeat\n[HTTP]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_rat_disc",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_pms_disc",
      "type": "arrow",
      "x": 640,
      "y": 756,
      "width": 304,
      "height": 309,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1071,
      "version": 1,
      "versionNonce": 7504,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "d17166f6"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          309
        ],
        [
          304,
          309
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "pms_integration_service",
        "mode": "orbit",
        "fixedPoint": [
          0.75,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "discovery_service",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      }
    },
    {
      "id": "d17166f6",
      "type": "text",
      "x": 585.4,
      "y": 1040.85,
      "width": 109.2,
      "height": 48.3,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1072,
      "version": 1,
      "versionNonce": 7511,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Registers /\nsends heartbeat\n[HTTP]",
      "originalText": "Registers /\nsends heartbeat\n[HTTP]",
      "rawText": "Registers /\nsends heartbeat\n[HTTP]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_pms_disc",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_book_disc",
      "type": "arrow",
      "x": 2450,
      "y": 766,
      "width": 144,
      "height": 299,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1073,
      "version": 1,
      "versionNonce": 7518,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "cf54ae76"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          299
        ],
        [
          -144,
          299
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "booking_service",
        "mode": "orbit",
        "fixedPoint": [
          0.1724137931034483,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "discovery_service",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      }
    },
    {
      "id": "cf54ae76",
      "type": "text",
      "x": 2395.4,
      "y": 1040.85,
      "width": 109.2,
      "height": 48.3,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1074,
      "version": 1,
      "versionNonce": 7525,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Registers /\nsends heartbeat\n[HTTP]",
      "originalText": "Registers /\nsends heartbeat\n[HTTP]",
      "rawText": "Registers /\nsends heartbeat\n[HTTP]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_book_disc",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_sea_disc",
      "type": "arrow",
      "x": 1295,
      "y": 1284,
      "width": 0,
      "height": 138,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1075,
      "version": 1,
      "versionNonce": 7532,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "a7c80f33"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          -138
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "search_service",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "discovery_service",
        "mode": "orbit",
        "fixedPoint": [
          0.2574626865671642,
          0.5001
        ]
      }
    },
    {
      "id": "a7c80f33",
      "type": "text",
      "x": 1240.4,
      "y": 1190.85,
      "width": 109.2,
      "height": 48.3,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1076,
      "version": 1,
      "versionNonce": 7539,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Registers /\nsends heartbeat\n[HTTP]",
      "originalText": "Registers /\nsends heartbeat\n[HTTP]",
      "rawText": "Registers /\nsends heartbeat\n[HTTP]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_sea_disc",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_evt_disc",
      "type": "arrow",
      "x": 1945,
      "y": 1284,
      "width": 0,
      "height": 138,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1077,
      "version": 1,
      "versionNonce": 7546,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "7a1a3535"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          -138
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "event_notification_service",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "discovery_service",
        "mode": "orbit",
        "fixedPoint": [
          0.7425373134328358,
          0.5001
        ]
      }
    },
    {
      "id": "7a1a3535",
      "type": "text",
      "x": 1890.4,
      "y": 1190.85,
      "width": 109.2,
      "height": 48.3,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1078,
      "version": 1,
      "versionNonce": 7553,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Registers /\nsends heartbeat\n[HTTP]",
      "originalText": "Registers /\nsends heartbeat\n[HTTP]",
      "rawText": "Registers /\nsends heartbeat\n[HTTP]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_evt_disc",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_pms_kafka",
      "type": "arrow",
      "x": 500,
      "y": 756,
      "width": 0,
      "height": 758,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1079,
      "version": 1,
      "versionNonce": 7560,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "fe12130e"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          758
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "pms_integration_service",
        "mode": "orbit",
        "fixedPoint": [
          0.25,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "kafka_broker",
        "mode": "orbit",
        "fixedPoint": [
          0.030973451327433628,
          0.5001
        ]
      }
    },
    {
      "id": "fe12130e",
      "type": "text",
      "x": 456.32,
      "y": 1110.85,
      "width": 87.36,
      "height": 48.3,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1080,
      "version": 1,
      "versionNonce": 7567,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Consumes and\npublishes\n[Kafka]",
      "originalText": "Consumes and\npublishes\n[Kafka]",
      "rawText": "Consumes and\npublishes\n[Kafka]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_pms_kafka",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_book_kafka",
      "type": "arrow",
      "x": 2630,
      "y": 766,
      "width": 0,
      "height": 748,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1081,
      "version": 1,
      "versionNonce": 7574,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "1e1d9073"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          748
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "booking_service",
        "mode": "orbit",
        "fixedPoint": [
          0.7931034482758621,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "kafka_broker",
        "mode": "orbit",
        "fixedPoint": [
          0.9734513274336283,
          0.5001
        ]
      }
    },
    {
      "id": "1e1d9073",
      "type": "text",
      "x": 2571.76,
      "y": 1115.85,
      "width": 116.48,
      "height": 48.3,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1082,
      "version": 1,
      "versionNonce": 7581,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Consumes as one\ngroup, publishes\n[Kafka]",
      "originalText": "Consumes as one\ngroup, publishes\n[Kafka]",
      "rawText": "Consumes as one\ngroup, publishes\n[Kafka]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_book_kafka",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_sea_kafka",
      "type": "arrow",
      "x": 1295,
      "y": 1436,
      "width": 0,
      "height": 78,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1083,
      "version": 1,
      "versionNonce": 7588,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "8e558533"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          78
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "search_service",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "kafka_broker",
        "mode": "orbit",
        "fixedPoint": [
          0.3827433628318584,
          0.5001
        ]
      }
    },
    {
      "id": "8e558533",
      "type": "text",
      "x": 1196.72,
      "y": 1466.95,
      "width": 196.56,
      "height": 16.099999999999998,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1084,
      "version": 1,
      "versionNonce": 7595,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Consumes, publishes [Kafka]",
      "originalText": "Consumes, publishes [Kafka]",
      "rawText": "Consumes, publishes [Kafka]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_sea_kafka",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_evt_kafka",
      "type": "arrow",
      "x": 1945,
      "y": 1426,
      "width": 0,
      "height": 88,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1085,
      "version": 1,
      "versionNonce": 7602,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "7fc3294f"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          88
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "event_notification_service",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "kafka_broker",
        "mode": "orbit",
        "fixedPoint": [
          0.6703539823008849,
          0.5001
        ]
      }
    },
    {
      "id": "7fc3294f",
      "type": "text",
      "x": 1846.72,
      "y": 1461.95,
      "width": 196.56,
      "height": 16.099999999999998,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1086,
      "version": 1,
      "versionNonce": 7609,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Consumes, publishes [Kafka]",
      "originalText": "Consumes, publishes [Kafka]",
      "rawText": "Consumes, publishes [Kafka]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_evt_kafka",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_cp_kafka",
      "type": "arrow",
      "x": 3230,
      "y": 261,
      "width": 534,
      "height": 1289,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1087,
      "version": 1,
      "versionNonce": 7616,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "0c9ce8c6"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          889
        ],
        [
          0,
          1289
        ],
        [
          -534,
          1289
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "customer_portal",
        "mode": "orbit",
        "fixedPoint": [
          0.16666666666666666,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "kafka_broker",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.3
        ]
      }
    },
    {
      "id": "0c9ce8c6",
      "type": "text",
      "x": 3164.48,
      "y": 1325.85,
      "width": 131.04,
      "height": 48.3,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1088,
      "version": 1,
      "versionNonce": 7623,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Booking and search\nrequests, outcomes\n[Kafka, SASL]",
      "originalText": "Booking and search\nrequests, outcomes\n[Kafka, SASL]",
      "rawText": "Booking and search\nrequests, outcomes\n[Kafka, SASL]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_cp_kafka",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_spms_kafka",
      "type": "arrow",
      "x": 3174,
      "y": 1605,
      "width": 478,
      "height": 0,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1089,
      "version": 1,
      "versionNonce": 7630,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "542d0665"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          -478,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "shared_pms",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.125
        ]
      },
      "endBinding": {
        "elementId": "kafka_broker",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.85
        ]
      }
    },
    {
      "id": "542d0665",
      "type": "text",
      "x": 2858.56,
      "y": 1588.9,
      "width": 152.88,
      "height": 32.199999999999996,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1090,
      "version": 1,
      "versionNonce": 7637,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Partner-room messages\n[Kafka, SASL]",
      "originalText": "Partner-room messages\n[Kafka, SASL]",
      "rawText": "Partner-room messages\n[Kafka, SASL]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_spms_kafka",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "notes-frame",
      "type": "rectangle",
      "x": -330,
      "y": 110,
      "width": 600,
      "height": 560,
      "angle": 0,
      "strokeColor": "#444444",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1091,
      "version": 1,
      "versionNonce": 7644,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "99a2b29e",
      "type": "text",
      "x": -308,
      "y": 128,
      "width": 533.52,
      "height": 476.09999999999997,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1092,
      "version": 1,
      "versionNonce": 7651,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Rules behind this view\nDecided 2026-11-25\nE1  No answer from the revocation store: the gateway\n     refuses the request with 503.\nE2  Access token 15 minutes in memory; refresh token\n     7 days in an HttpOnly cookie.\n\nApproved 2026-11-28 (PQ-61)\nE3  JWE wraps a token signed by Account Service.\nE4  Revoke the whole session; empty store is not trusted.\nE5  Refresh rotates; reuse after 10 s ends the session.\nE6  REST limit in gateway memory, Kafka limit by quota.\nE7  One circuit breaker per service instance.\nE8  Retry a write only if it was never delivered.\nE9  One Discovery credential per service;\n     self-preservation off.\nE10 Readiness ignores databases, so one failed shard\n     does not remove an instance.\nE12 Gateway proves itself to partner endpoints.\nE13 Locking an account keeps open sessions.\n\nNeeds Customer Portal agreement (PQ-53)\nE11 5 MiB/s quota split over seven PP users.",
      "originalText": "Rules behind this view\nDecided 2026-11-25\nE1  No answer from the revocation store: the gateway\n     refuses the request with 503.\nE2  Access token 15 minutes in memory; refresh token\n     7 days in an HttpOnly cookie.\n\nApproved 2026-11-28 (PQ-61)\nE3  JWE wraps a token signed by Account Service.\nE4  Revoke the whole session; empty store is not trusted.\nE5  Refresh rotates; reuse after 10 s ends the session.\nE6  REST limit in gateway memory, Kafka limit by quota.\nE7  One circuit breaker per service instance.\nE8  Retry a write only if it was never delivered.\nE9  One Discovery credential per service;\n     self-preservation off.\nE10 Readiness ignores databases, so one failed shard\n     does not remove an instance.\nE12 Gateway proves itself to partner endpoints.\nE13 Locking an account keeps open sessions.\n\nNeeds Customer Portal agreement (PQ-53)\nE11 5 MiB/s quota split over seven PP users.",
      "rawText": "Rules behind this view\nDecided 2026-11-25\nE1  No answer from the revocation store: the gateway\n     refuses the request with 503.\nE2  Access token 15 minutes in memory; refresh token\n     7 days in an HttpOnly cookie.\n\nApproved 2026-11-28 (PQ-61)\nE3  JWE wraps a token signed by Account Service.\nE4  Revoke the whole session; empty store is not trusted.\nE5  Refresh rotates; reuse after 10 s ends the session.\nE6  REST limit in gateway memory, Kafka limit by quota.\nE7  One circuit breaker per service instance.\nE8  Retry a write only if it was never delivered.\nE9  One Discovery credential per service;\n     self-preservation off.\nE10 Readiness ignores databases, so one failed shard\n     does not remove an instance.\nE12 Gateway proves itself to partner endpoints.\nE13 Locking an account keeps open sessions.\n\nNeeds Customer Portal agreement (PQ-53)\nE11 5 MiB/s quota split over seven PP users.",
      "fontSize": 18,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "legend-frame",
      "type": "rectangle",
      "x": 3330,
      "y": 480,
      "width": 520,
      "height": 500,
      "angle": 0,
      "strokeColor": "#444444",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1093,
      "version": 1,
      "versionNonce": 7658,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "787f6df4",
      "type": "text",
      "x": 3352,
      "y": 496,
      "width": 68.64,
      "height": 25.299999999999997,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1094,
      "version": 1,
      "versionNonce": 7665,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Legend",
      "originalText": "Legend",
      "rawText": "Legend",
      "fontSize": 22,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "legend-box0",
      "type": "rectangle",
      "x": 3352,
      "y": 540,
      "width": 62,
      "height": 35,
      "angle": 0,
      "strokeColor": "#052E56",
      "backgroundColor": "#08427B",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1095,
      "version": 1,
      "versionNonce": 7672,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "a9ef99c7",
      "type": "text",
      "x": 3430,
      "y": 548,
      "width": 49.92,
      "height": 18.4,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1096,
      "version": 1,
      "versionNonce": 7679,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Person",
      "originalText": "Person",
      "rawText": "Person",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "legend-box1",
      "type": "rectangle",
      "x": 3352,
      "y": 590,
      "width": 62,
      "height": 35,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1097,
      "version": 1,
      "versionNonce": 7686,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "11b876c5",
      "type": "text",
      "x": 3430,
      "y": 598,
      "width": 307.84000000000003,
      "height": 18.4,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1098,
      "version": 1,
      "versionNonce": 7693,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Container (application or data store)",
      "originalText": "Container (application or data store)",
      "rawText": "Container (application or data store)",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "legend-box2",
      "type": "rectangle",
      "x": 3352,
      "y": 640,
      "width": 62,
      "height": 35,
      "angle": 0,
      "strokeColor": "#6B6B6B",
      "backgroundColor": "#999999",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1099,
      "version": 1,
      "versionNonce": 7700,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "46d6e197",
      "type": "text",
      "x": 3430,
      "y": 648,
      "width": 282.88,
      "height": 18.4,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1100,
      "version": 1,
      "versionNonce": 7707,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "External / partner software system",
      "originalText": "External / partner software system",
      "rawText": "External / partner software system",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "legend-bnd",
      "type": "rectangle",
      "x": 3352,
      "y": 690,
      "width": 62,
      "height": 35,
      "angle": 0,
      "strokeColor": "#444444",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1101,
      "version": 1,
      "versionNonce": 7714,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "e2f91943",
      "type": "text",
      "x": 3430,
      "y": 698,
      "width": 191.36,
      "height": 18.4,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1102,
      "version": 1,
      "versionNonce": 7721,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Boundary (dashed frame)",
      "originalText": "Boundary (dashed frame)",
      "rawText": "Boundary (dashed frame)",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "legend-solid",
      "type": "arrow",
      "x": 3352,
      "y": 755,
      "width": 62,
      "height": 0,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1103,
      "version": 1,
      "versionNonce": 7728,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          62,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": null,
      "endBinding": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false
    },
    {
      "id": "4bd61fdf",
      "type": "text",
      "x": 3430,
      "y": 746,
      "width": 307.84000000000003,
      "height": 18.4,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1104,
      "version": 1,
      "versionNonce": 7735,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Synchronous call (HTTPS, REST, Redis)",
      "originalText": "Synchronous call (HTTPS, REST, Redis)",
      "rawText": "Synchronous call (HTTPS, REST, Redis)",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "legend-dashed",
      "type": "arrow",
      "x": 3352,
      "y": 795,
      "width": 62,
      "height": 0,
      "angle": 0,
      "strokeColor": "#555555",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1105,
      "version": 1,
      "versionNonce": 7742,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          62,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": null,
      "endBinding": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false
    },
    {
      "id": "f91574f7",
      "type": "text",
      "x": 3430,
      "y": 786,
      "width": 232.96,
      "height": 18.4,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1106,
      "version": 1,
      "versionNonce": 7749,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Asynchronous message (Kafka)",
      "originalText": "Asynchronous message (Kafka)",
      "rawText": "Asynchronous message (Kafka)",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "51fe4ad8",
      "type": "text",
      "x": 3352,
      "y": 835,
      "width": 374.40000000000003,
      "height": 92,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 1107,
      "version": 1,
      "versionNonce": 7756,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Stacked boxes = number of running instances\nArrow points from caller to callee\nAccount, Catalogue and Rating also use Kafka\n(internal topics, CP ratings): see D03 View 2\nSearch and Event have no REST route",
      "originalText": "Stacked boxes = number of running instances\nArrow points from caller to callee\nAccount, Catalogue and Rating also use Kafka\n(internal topics, CP ratings): see D03 View 2\nSearch and Event have no REST route",
      "rawText": "Stacked boxes = number of running instances\nArrow points from caller to callee\nAccount, Catalogue and Rating also use Kafka\n(internal topics, CP ratings): see D03 View 2\nSearch and Event have no REST route",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    }
  ],
  "appState": {
    "theme": "light",
    "viewBackgroundColor": "#ffffff",
    "currentItemFontFamily": 7,
    "gridSize": 20
  },
  "files": {}
}
```
%%