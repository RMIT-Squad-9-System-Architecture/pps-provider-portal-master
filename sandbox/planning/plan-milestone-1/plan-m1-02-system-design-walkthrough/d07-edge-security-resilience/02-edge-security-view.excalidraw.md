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

Two doors into the system: REST through the gateway, Kafka through the broker. v2, 2026-11-30, not yet reviewed; v0.1 approved (PQ-61).
Working view, not a submitted container diagram. Databases, other caches and external systems are in the backend container diagram (D08). ^1c9e9516

Provider Portal [Software System] ^218f4b43

Accommodation Provider
[Person]
Provider account, also
used by the receptionist ^6d4754a2

Provider Web App
[Container: React SPA]
Access token in memory, refresh
token in HttpOnly cookie ^de5ffac1

API Gateway
[Container: Spring Cloud Gateway]
Rate limit, token and key check, revocation check, instance breakers ^a9203a40

PMS
Integration
Service
[Container:
Spring Boot]
PMS
subscription,
shared rooms,
partner
bookings ^6f508c74

Token
Revocation
Store
[Container:
Redis]
Revoked
tokens; no
answer means
503 (fail
closed) ^f0f2c559

Account Service
x 2
[Container:
Spring Boot]
Only issuer of
signed and
encrypted JWE
tokens ^976f9c8b

Catalogue
Service
[Container:
Spring Boot]
Branches,
rooms, images,
discounts,
cities ^acbfa7b3

Rating Service
[Container:
Spring Boot]
Rating
statistics and
reviews from CP ^d94f236d

Booking Service
x 2
[Container:
Spring Boot]
Either instance
serves REST and
Kafka requests ^b390f4f9

Discovery Service x 2
[Container: Eureka]
Registry of instances; one credential per service ^d989b1be

Search Service x 2
[Container: Spring Boot]
Answers CP search
requests ^693c8eee

Event Notification Service
[Container: Spring Boot]
Regional event suggestions ^2116c552

Kafka Broker
[Container: Kafka KRaft]
Shared with CP; topic ACLs; PP quota 5 MiB/s ^04d82cf5

Customer Portal
[External System: RoomScanner
partner]
Books rooms, searches, reads
booking status ^feaefbe7

Shared PMS
[External System: Cross-squad
partner]
Forwards partner bookings ^70f87ac1

Uses [HTTPS] ^065e1463

Calls APIs with JWE,
cookie [HTTPS] ^dcc67656

Gets cities, status
with key [HTTPS] ^e91a4ada

Routes
/pms
[HTTPS] ^fd2d03a2

Checks revoked tokens,
read only [RESP] ^41b32ef2

Routes /auth,
/providers
[HTTPS] ^e2182ac4

Routes /branches,
/rooms,
/discounts,
/locations [HTTPS] ^2305e41d

Resolves service
instances [HTTPS] ^45a5e476

Routes /ratings
[HTTPS] ^a671a907

Routes /bookings
to healthy
instance [HTTPS] ^5f5c3588

Revokes
tokens
[RESP] ^e91da021

Registers,
sends
heartbeat
[HTTPS] ^f93a03bb

Registers,
sends
heartbeat
[HTTPS] ^3743b677

Registers,
sends
heartbeat
[HTTPS] ^10e6bef5

Registers,
sends
heartbeat
[HTTPS] ^d17166f6

Registers,
sends
heartbeat
[HTTPS] ^cf54ae76

Registers, sends
heartbeat [HTTPS] ^a7c80f33

Registers, sends
heartbeat [HTTPS] ^7a1a3535

Consumes and
publishes
[Kafka] ^fe12130e

One group
consumes,
publishes [Kafka] ^1e1d9073

Consumes, publishes [Kafka] ^8e558533

Consumes, publishes [Kafka] ^7fc3294f

Booking and search
requests, outcomes
[Kafka, SASL_SSL] ^0c9ce8c6

Partner-room messages
[Kafka, SASL_SSL] ^542d0665

Legend ^787f6df4

Person ^a9ef99c7

Container (application or data store) ^11b876c5

External / partner software system ^46d6e197

Boundary (dashed frame) ^e2f91943

Call (HTTPS, RESP) ^4bd61fdf

Kafka message ^f91574f7

Stacked boxes = number of running instances.
Arrow points from caller to callee.
Search and Event have no REST route.
Account, Catalogue and Rating also
use Kafka; those links are in the
backend container diagram. ^51fe4ad8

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
   "x": 0,
   "y": 0,
   "width": 965.0,
   "height": 32.2,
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
   "version": 4,
   "versionNonce": 30764,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "[Edge, Security & Resilience View] Provider Portal backend - D07 working draft",
   "originalText": "[Edge, Security & Resilience View] Provider Portal backend - D07 working draft",
   "rawText": "[Edge, Security & Resilience View] Provider Portal backend - D07 working draft",
   "fontSize": 28,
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
   "x": 0,
   "y": 40,
   "width": 1058.0,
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
   "seed": 1001,
   "version": 4,
   "versionNonce": 30771,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Two doors into the system: REST through the gateway, Kafka through the broker. v2, 2026-11-30, not yet reviewed; v0.1 approved (PQ-61).\nWorking view, not a submitted container diagram. Databases, other caches and external systems are in the backend container diagram (D08).",
   "originalText": "Two doors into the system: REST through the gateway, Kafka through the broker. v2, 2026-11-30, not yet reviewed; v0.1 approved (PQ-61).\nWorking view, not a submitted container diagram. Databases, other caches and external systems are in the backend container diagram (D08).",
   "rawText": "Two doors into the system: REST through the gateway, Kafka through the broker. v2, 2026-11-30, not yet reviewed; v0.1 approved (PQ-61).\nWorking view, not a submitted container diagram. Databases, other caches and external systems are in the backend container diagram (D08).",
   "fontSize": 16,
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
   "x": 0,
   "y": 240,
   "width": 1180,
   "height": 1145,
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
   "version": 4,
   "versionNonce": 30778,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false
  },
  {
   "id": "218f4b43",
   "type": "text",
   "x": 14,
   "y": 1360.6,
   "width": 260.0,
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
   "seed": 1003,
   "version": 4,
   "versionNonce": 30785,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Provider Portal [Software System]",
   "originalText": "Provider Portal [Software System]",
   "rawText": "Provider Portal [Software System]",
   "fontSize": 16,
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
   "x": 162,
   "y": 82,
   "width": 36,
   "height": 36,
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
   "version": 4,
   "versionNonce": 30792,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false
  },
  {
   "id": "accommodation_provider",
   "type": "rectangle",
   "x": 75,
   "y": 114,
   "width": 210,
   "height": 86,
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
   "version": 4,
   "versionNonce": 30799,
   "isDeleted": false,
   "boundElements": [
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
   "x": 86.5,
   "y": 120.2,
   "width": 187.0,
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
   "version": 4,
   "versionNonce": 30806,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Accommodation Provider\n[Person]\nProvider account, also\nused by the receptionist",
   "originalText": "Accommodation Provider\n[Person]\nProvider account, also\nused by the receptionist",
   "rawText": "Accommodation Provider\n[Person]\nProvider account, also\nused by the receptionist",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "provider_web_app",
   "type": "rectangle",
   "x": 30,
   "y": 266,
   "width": 300,
   "height": 104,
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
   "version": 4,
   "versionNonce": 30813,
   "isDeleted": false,
   "boundElements": [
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
   "x": 60.5,
   "y": 281.2,
   "width": 239.0,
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
    "g-provider_web_app"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1008,
   "version": 4,
   "versionNonce": 30820,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Provider Web App\n[Container: React SPA]\nAccess token in memory, refresh\ntoken in HttpOnly cookie",
   "originalText": "Provider Web App\n[Container: React SPA]\nAccess token in memory, refresh\ntoken in HttpOnly cookie",
   "rawText": "Provider Web App\n[Container: React SPA]\nAccess token in memory, refresh\ntoken in HttpOnly cookie",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "api_gateway",
   "type": "rectangle",
   "x": 30,
   "y": 450,
   "width": 1050,
   "height": 84,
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
   "version": 4,
   "versionNonce": 30827,
   "isDeleted": false,
   "boundElements": [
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
   "x": 300.0,
   "y": 464.4,
   "width": 510.0,
   "height": 55.2,
   "angle": 0,
   "strokeColor": "#ffffff",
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
   "version": 4,
   "versionNonce": 30834,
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
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "pms_integration_service",
   "type": "rectangle",
   "x": 30,
   "y": 660,
   "width": 130,
   "height": 200,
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
   "version": 4,
   "versionNonce": 30841,
   "isDeleted": false,
   "boundElements": [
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
   "x": 42.0,
   "y": 668.0,
   "width": 106.0,
   "height": 184.0,
   "angle": 0,
   "strokeColor": "#ffffff",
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
   "version": 4,
   "versionNonce": 30848,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "PMS\nIntegration\nService\n[Container:\nSpring Boot]\nPMS\nsubscription,\nshared rooms,\npartner\nbookings",
   "originalText": "PMS\nIntegration\nService\n[Container:\nSpring Boot]\nPMS\nsubscription,\nshared rooms,\npartner\nbookings",
   "rawText": "PMS\nIntegration\nService\n[Container:\nSpring Boot]\nPMS\nsubscription,\nshared rooms,\npartner\nbookings",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "token_revocation_store-bot",
   "type": "ellipse",
   "x": 210,
   "y": 847,
   "width": 135,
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
   "version": 4,
   "versionNonce": 30855,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false
  },
  {
   "id": "token_revocation_store",
   "type": "rectangle",
   "x": 210,
   "y": 660,
   "width": 135,
   "height": 200,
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
   "version": 4,
   "versionNonce": 30862,
   "isDeleted": false,
   "boundElements": [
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
   "x": 210,
   "y": 660,
   "width": 0,
   "height": 200,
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
   "version": 4,
   "versionNonce": 30869,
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
     200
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
   "x": 345,
   "y": 660,
   "width": 0,
   "height": 200,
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
   "version": 4,
   "versionNonce": 30876,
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
     200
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
   "x": 210,
   "y": 647,
   "width": 135,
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
   "version": 4,
   "versionNonce": 30883,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false
  },
  {
   "id": "f0f2c559",
   "type": "text",
   "x": 225.0,
   "y": 668.0,
   "width": 105.0,
   "height": 184.0,
   "angle": 0,
   "strokeColor": "#ffffff",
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
   "version": 4,
   "versionNonce": 30890,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Token\nRevocation\nStore\n[Container:\nRedis]\nRevoked\ntokens; no\nanswer means\n503 (fail\nclosed)",
   "originalText": "Token\nRevocation\nStore\n[Container:\nRedis]\nRevoked\ntokens; no\nanswer means\n503 (fail\nclosed)",
   "rawText": "Token\nRevocation\nStore\n[Container:\nRedis]\nRevoked\ntokens; no\nanswer means\n503 (fail\nclosed)",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "account_service-back1",
   "type": "rectangle",
   "x": 440,
   "y": 670,
   "width": 140,
   "height": 200,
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
   "version": 4,
   "versionNonce": 30897,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false
  },
  {
   "id": "account_service",
   "type": "rectangle",
   "x": 430,
   "y": 660,
   "width": 140,
   "height": 200,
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
   "version": 4,
   "versionNonce": 30904,
   "isDeleted": false,
   "boundElements": [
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
   "x": 440.5,
   "y": 686.4,
   "width": 119.0,
   "height": 147.2,
   "angle": 0,
   "strokeColor": "#ffffff",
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
   "version": 4,
   "versionNonce": 30911,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Account Service\nx 2\n[Container:\nSpring Boot]\nOnly issuer of\nsigned and\nencrypted JWE\ntokens",
   "originalText": "Account Service\nx 2\n[Container:\nSpring Boot]\nOnly issuer of\nsigned and\nencrypted JWE\ntokens",
   "rawText": "Account Service\nx 2\n[Container:\nSpring Boot]\nOnly issuer of\nsigned and\nencrypted JWE\ntokens",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "catalogue_service",
   "type": "rectangle",
   "x": 602,
   "y": 660,
   "width": 140,
   "height": 200,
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
   "version": 4,
   "versionNonce": 30918,
   "isDeleted": false,
   "boundElements": [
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
   "x": 615.5,
   "y": 686.4,
   "width": 113.0,
   "height": 147.2,
   "angle": 0,
   "strokeColor": "#ffffff",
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
   "version": 4,
   "versionNonce": 30925,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Catalogue\nService\n[Container:\nSpring Boot]\nBranches,\nrooms, images,\ndiscounts,\ncities",
   "originalText": "Catalogue\nService\n[Container:\nSpring Boot]\nBranches,\nrooms, images,\ndiscounts,\ncities",
   "rawText": "Catalogue\nService\n[Container:\nSpring Boot]\nBranches,\nrooms, images,\ndiscounts,\ncities",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "rating_service",
   "type": "rectangle",
   "x": 764,
   "y": 660,
   "width": 140,
   "height": 200,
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
   "version": 4,
   "versionNonce": 30932,
   "isDeleted": false,
   "boundElements": [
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
   "x": 774.5,
   "y": 704.8,
   "width": 119.0,
   "height": 110.4,
   "angle": 0,
   "strokeColor": "#ffffff",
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
   "version": 4,
   "versionNonce": 30939,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Rating Service\n[Container:\nSpring Boot]\nRating\nstatistics and\nreviews from CP",
   "originalText": "Rating Service\n[Container:\nSpring Boot]\nRating\nstatistics and\nreviews from CP",
   "rawText": "Rating Service\n[Container:\nSpring Boot]\nRating\nstatistics and\nreviews from CP",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "booking_service-back1",
   "type": "rectangle",
   "x": 936,
   "y": 670,
   "width": 140,
   "height": 200,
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
   "version": 4,
   "versionNonce": 30946,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false
  },
  {
   "id": "booking_service",
   "type": "rectangle",
   "x": 926,
   "y": 660,
   "width": 140,
   "height": 200,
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
   "version": 4,
   "versionNonce": 30953,
   "isDeleted": false,
   "boundElements": [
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
   "x": 936.0,
   "y": 695.6,
   "width": 120.0,
   "height": 128.8,
   "angle": 0,
   "strokeColor": "#ffffff",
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
   "version": 4,
   "versionNonce": 30960,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Booking Service\nx 2\n[Container:\nSpring Boot]\nEither instance\nserves REST and\nKafka requests",
   "originalText": "Booking Service\nx 2\n[Container:\nSpring Boot]\nEither instance\nserves REST and\nKafka requests",
   "rawText": "Booking Service\nx 2\n[Container:\nSpring Boot]\nEither instance\nserves REST and\nKafka requests",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "discovery_service-back1",
   "type": "rectangle",
   "x": 240,
   "y": 974,
   "width": 760,
   "height": 80,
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
   "version": 4,
   "versionNonce": 30967,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false
  },
  {
   "id": "discovery_service",
   "type": "rectangle",
   "x": 230,
   "y": 964,
   "width": 760,
   "height": 80,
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
   "version": 4,
   "versionNonce": 30974,
   "isDeleted": false,
   "boundElements": [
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
   "x": 429.5,
   "y": 976.4,
   "width": 361.0,
   "height": 55.2,
   "angle": 0,
   "strokeColor": "#ffffff",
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
   "version": 4,
   "versionNonce": 30981,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Discovery Service x 2\n[Container: Eureka]\nRegistry of instances; one credential per service",
   "originalText": "Discovery Service x 2\n[Container: Eureka]\nRegistry of instances; one credential per service",
   "rawText": "Discovery Service x 2\n[Container: Eureka]\nRegistry of instances; one credential per service",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "search_service-back1",
   "type": "rectangle",
   "x": 340,
   "y": 1124,
   "width": 200,
   "height": 86,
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
   "version": 4,
   "versionNonce": 30988,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false
  },
  {
   "id": "search_service",
   "type": "rectangle",
   "x": 330,
   "y": 1114,
   "width": 200,
   "height": 86,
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
   "version": 4,
   "versionNonce": 30995,
   "isDeleted": false,
   "boundElements": [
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
   "x": 340.0,
   "y": 1120.2,
   "width": 180.0,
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
    "g-search_service"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1034,
   "version": 4,
   "versionNonce": 31002,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Search Service x 2\n[Container: Spring Boot]\nAnswers CP search\nrequests",
   "originalText": "Search Service x 2\n[Container: Spring Boot]\nAnswers CP search\nrequests",
   "rawText": "Search Service x 2\n[Container: Spring Boot]\nAnswers CP search\nrequests",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "event_notification_service",
   "type": "rectangle",
   "x": 640,
   "y": 1114,
   "width": 220,
   "height": 86,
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
   "version": 4,
   "versionNonce": 31009,
   "isDeleted": false,
   "boundElements": [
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
   "x": 648.0,
   "y": 1129.4,
   "width": 204.0,
   "height": 55.2,
   "angle": 0,
   "strokeColor": "#ffffff",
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
   "version": 4,
   "versionNonce": 31016,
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
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "kafka_broker",
   "type": "rectangle",
   "x": 30,
   "y": 1270,
   "width": 1050,
   "height": 70,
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
   "version": 4,
   "versionNonce": 31023,
   "isDeleted": false,
   "boundElements": [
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
   "x": 389.0,
   "y": 1277.4,
   "width": 332.0,
   "height": 55.2,
   "angle": 0,
   "strokeColor": "#ffffff",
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
   "version": 4,
   "versionNonce": 31030,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Kafka Broker\n[Container: Kafka KRaft]\nShared with CP; topic ACLs; PP quota 5 MiB/s",
   "originalText": "Kafka Broker\n[Container: Kafka KRaft]\nShared with CP; topic ACLs; PP quota 5 MiB/s",
   "rawText": "Kafka Broker\n[Container: Kafka KRaft]\nShared with CP; topic ACLs; PP quota 5 MiB/s",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "customer_portal",
   "type": "rectangle",
   "x": 900,
   "y": 104,
   "width": 270,
   "height": 104,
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
   "version": 4,
   "versionNonce": 31037,
   "isDeleted": false,
   "boundElements": [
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
   "x": 917.0,
   "y": 110.0,
   "width": 236.0,
   "height": 92.0,
   "angle": 0,
   "strokeColor": "#ffffff",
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
   "version": 4,
   "versionNonce": 31044,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Customer Portal\n[External System: RoomScanner\npartner]\nBooks rooms, searches, reads\nbooking status",
   "originalText": "Customer Portal\n[External System: RoomScanner\npartner]\nBooks rooms, searches, reads\nbooking status",
   "rawText": "Customer Portal\n[External System: RoomScanner\npartner]\nBooks rooms, searches, reads\nbooking status",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "shared_pms",
   "type": "rectangle",
   "x": 160,
   "y": 1450,
   "width": 280,
   "height": 86,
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
   "version": 4,
   "versionNonce": 31051,
   "isDeleted": false,
   "boundElements": [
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
   "x": 183.5,
   "y": 1456.2,
   "width": 233.0,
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
    "g-shared_pms"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1042,
   "version": 4,
   "versionNonce": 31058,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Shared PMS\n[External System: Cross-squad\npartner]\nForwards partner bookings",
   "originalText": "Shared PMS\n[External System: Cross-squad\npartner]\nForwards partner bookings",
   "rawText": "Shared PMS\n[External System: Cross-squad\npartner]\nForwards partner bookings",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_provider_web",
   "type": "arrow",
   "x": 180,
   "y": 206,
   "width": 0,
   "height": 54,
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
   "version": 4,
   "versionNonce": 31065,
   "isDeleted": false,
   "boundElements": null,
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
     54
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
     1
    ]
   },
   "endBinding": {
    "elementId": "provider_web_app",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     0
    ]
   }
  },
  {
   "id": "065e1463",
   "type": "text",
   "x": 188,
   "y": 212,
   "width": 100.0,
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
   "seed": 1044,
   "version": 4,
   "versionNonce": 31072,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Uses [HTTPS]",
   "originalText": "Uses [HTTPS]",
   "rawText": "Uses [HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_web_gw",
   "type": "arrow",
   "x": 180,
   "y": 376,
   "width": 0,
   "height": 68,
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
   "version": 4,
   "versionNonce": 31079,
   "isDeleted": false,
   "boundElements": null,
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
     68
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
     0.5001,
     1
    ]
   },
   "endBinding": {
    "elementId": "api_gateway",
    "mode": "orbit",
    "fixedPoint": [
     0.1429,
     0
    ]
   }
  },
  {
   "id": "dcc67656",
   "type": "text",
   "x": 188,
   "y": 383,
   "width": 150.0,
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
   "seed": 1046,
   "version": 4,
   "versionNonce": 31086,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Calls APIs with JWE,\ncookie [HTTPS]",
   "originalText": "Calls APIs with JWE,\ncookie [HTTPS]",
   "rawText": "Calls APIs with JWE,\ncookie [HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_cp_gw",
   "type": "arrow",
   "x": 940,
   "y": 214,
   "width": 0,
   "height": 230,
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
   "version": 4,
   "versionNonce": 31093,
   "isDeleted": false,
   "boundElements": null,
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
     230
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
     0.1481,
     1
    ]
   },
   "endBinding": {
    "elementId": "api_gateway",
    "mode": "orbit",
    "fixedPoint": [
     0.8667,
     0
    ]
   }
  },
  {
   "id": "e91a4ada",
   "type": "text",
   "x": 790.0,
   "y": 300,
   "width": 142.0,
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
   "seed": 1048,
   "version": 4,
   "versionNonce": 31100,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Gets cities, status\nwith key [HTTPS]",
   "originalText": "Gets cities, status\nwith key [HTTPS]",
   "rawText": "Gets cities, status\nwith key [HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_gw_pms",
   "type": "arrow",
   "x": 95,
   "y": 540,
   "width": 0,
   "height": 114,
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
   "version": 4,
   "versionNonce": 31107,
   "isDeleted": false,
   "boundElements": null,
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
     114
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
     0.0619,
     1
    ]
   },
   "endBinding": {
    "elementId": "pms_integration_service",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     0
    ]
   }
  },
  {
   "id": "fd2d03a2",
   "type": "text",
   "x": 26.0,
   "y": 556,
   "width": 61.0,
   "height": 55.2,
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
   "version": 4,
   "versionNonce": 31114,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Routes\n/pms\n[HTTPS]",
   "originalText": "Routes\n/pms\n[HTTPS]",
   "rawText": "Routes\n/pms\n[HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_gw_rev",
   "type": "arrow",
   "x": 277.5,
   "y": 540,
   "width": 0.0,
   "height": 106,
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
   "version": 4,
   "versionNonce": 31121,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     0.0,
     106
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
     0.2357,
     1
    ]
   },
   "endBinding": {
    "elementId": "token_revocation_store",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     0
    ]
   }
  },
  {
   "id": "41b32ef2",
   "type": "text",
   "x": 285.5,
   "y": 548,
   "width": 175.0,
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
   "seed": 1052,
   "version": 4,
   "versionNonce": 31128,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Checks revoked tokens,\nread only [RESP]",
   "originalText": "Checks revoked tokens,\nread only [RESP]",
   "rawText": "Checks revoked tokens,\nread only [RESP]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_gw_acc",
   "type": "arrow",
   "x": 500,
   "y": 540,
   "width": 0,
   "height": 114,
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
   "version": 4,
   "versionNonce": 31135,
   "isDeleted": false,
   "boundElements": null,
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
     114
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
     0.4476,
     1
    ]
   },
   "endBinding": {
    "elementId": "account_service",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     0
    ]
   }
  },
  {
   "id": "e2182ac4",
   "type": "text",
   "x": 385.0,
   "y": 592,
   "width": 107.0,
   "height": 55.2,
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
   "version": 4,
   "versionNonce": 31142,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Routes /auth,\n/providers\n[HTTPS]",
   "originalText": "Routes /auth,\n/providers\n[HTTPS]",
   "rawText": "Routes /auth,\n/providers\n[HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_gw_cat",
   "type": "arrow",
   "x": 672,
   "y": 540,
   "width": 0,
   "height": 114,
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
   "version": 4,
   "versionNonce": 31149,
   "isDeleted": false,
   "boundElements": null,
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
     114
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
     0.6114,
     1
    ]
   },
   "endBinding": {
    "elementId": "catalogue_service",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     0
    ]
   }
  },
  {
   "id": "2305e41d",
   "type": "text",
   "x": 521.0,
   "y": 556,
   "width": 143.0,
   "height": 73.6,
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
   "version": 4,
   "versionNonce": 31156,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Routes /branches,\n/rooms,\n/discounts,\n/locations [HTTPS]",
   "originalText": "Routes /branches,\n/rooms,\n/discounts,\n/locations [HTTPS]",
   "rawText": "Routes /branches,\n/rooms,\n/discounts,\n/locations [HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_gw_disc",
   "type": "arrow",
   "x": 185,
   "y": 540,
   "width": 39,
   "height": 450.67,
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
   "version": 4,
   "versionNonce": 31163,
   "isDeleted": false,
   "boundElements": null,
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
     450.67
    ],
    [
     39,
     450.67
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
     0.1476,
     1
    ]
   },
   "endBinding": {
    "elementId": "discovery_service",
    "mode": "orbit",
    "fixedPoint": [
     0,
     0.3334
    ]
   }
  },
  {
   "id": "45a5e476",
   "type": "text",
   "x": 193,
   "y": 880,
   "width": 136.0,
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
   "seed": 1058,
   "version": 4,
   "versionNonce": 31170,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Resolves service\ninstances [HTTPS]",
   "originalText": "Resolves service\ninstances [HTTPS]",
   "rawText": "Resolves service\ninstances [HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_gw_rat",
   "type": "arrow",
   "x": 834,
   "y": 540,
   "width": 0,
   "height": 114,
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
   "version": 4,
   "versionNonce": 31177,
   "isDeleted": false,
   "boundElements": null,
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
     114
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
     0.7657,
     1
    ]
   },
   "endBinding": {
    "elementId": "rating_service",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     0
    ]
   }
  },
  {
   "id": "a671a907",
   "type": "text",
   "x": 705.0,
   "y": 592,
   "width": 121.0,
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
   "seed": 1060,
   "version": 4,
   "versionNonce": 31184,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Routes /ratings\n[HTTPS]",
   "originalText": "Routes /ratings\n[HTTPS]",
   "rawText": "Routes /ratings\n[HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_gw_book",
   "type": "arrow",
   "x": 996,
   "y": 540,
   "width": 0,
   "height": 114,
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
   "version": 4,
   "versionNonce": 31191,
   "isDeleted": false,
   "boundElements": null,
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
     114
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
     0.92,
     1
    ]
   },
   "endBinding": {
    "elementId": "booking_service",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     0
    ]
   }
  },
  {
   "id": "5f5c3588",
   "type": "text",
   "x": 856.0,
   "y": 574,
   "width": 132.0,
   "height": 55.2,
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
   "version": 4,
   "versionNonce": 31198,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Routes /bookings\nto healthy\ninstance [HTTPS]",
   "originalText": "Routes /bookings\nto healthy\ninstance [HTTPS]",
   "rawText": "Routes /bookings\nto healthy\ninstance [HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_acc_rev",
   "type": "arrow",
   "x": 424,
   "y": 760.0,
   "width": 65,
   "height": 0.0,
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
   "version": 4,
   "versionNonce": 31205,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0.0
    ],
    [
     -65,
     0.0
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
     0,
     0.5001
    ]
   },
   "endBinding": {
    "elementId": "token_revocation_store",
    "mode": "orbit",
    "fixedPoint": [
     1,
     0.5001
    ]
   }
  },
  {
   "id": "e91da021",
   "type": "text",
   "x": 356.5,
   "y": 698,
   "width": 62.0,
   "height": 55.2,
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
   "version": 4,
   "versionNonce": 31212,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Revokes\ntokens\n[RESP]",
   "originalText": "Revokes\ntokens\n[RESP]",
   "rawText": "Revokes\ntokens\n[RESP]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_acc_disc",
   "type": "arrow",
   "x": 500,
   "y": 876,
   "width": 0,
   "height": 82,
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
   "version": 4,
   "versionNonce": 31219,
   "isDeleted": false,
   "boundElements": null,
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
     82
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
     1
    ]
   },
   "endBinding": {
    "elementId": "discovery_service",
    "mode": "orbit",
    "fixedPoint": [
     0.3553,
     0
    ]
   }
  },
  {
   "id": "f93a03bb",
   "type": "text",
   "x": 414.0,
   "y": 880,
   "width": 78.0,
   "height": 73.6,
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
   "version": 4,
   "versionNonce": 31226,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "originalText": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "rawText": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_cat_disc",
   "type": "arrow",
   "x": 672,
   "y": 866,
   "width": 0,
   "height": 92,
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
   "version": 4,
   "versionNonce": 31233,
   "isDeleted": false,
   "boundElements": null,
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
     92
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
     0.5001,
     1
    ]
   },
   "endBinding": {
    "elementId": "discovery_service",
    "mode": "orbit",
    "fixedPoint": [
     0.5816,
     0
    ]
   }
  },
  {
   "id": "3743b677",
   "type": "text",
   "x": 586.0,
   "y": 880,
   "width": 78.0,
   "height": 73.6,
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
   "version": 4,
   "versionNonce": 31240,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "originalText": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "rawText": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_rat_disc",
   "type": "arrow",
   "x": 834,
   "y": 866,
   "width": 0,
   "height": 92,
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
   "version": 4,
   "versionNonce": 31247,
   "isDeleted": false,
   "boundElements": null,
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
     92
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
     0.5001,
     1
    ]
   },
   "endBinding": {
    "elementId": "discovery_service",
    "mode": "orbit",
    "fixedPoint": [
     0.7947,
     0
    ]
   }
  },
  {
   "id": "10e6bef5",
   "type": "text",
   "x": 748.0,
   "y": 880,
   "width": 78.0,
   "height": 73.6,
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
   "version": 4,
   "versionNonce": 31254,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "originalText": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "rawText": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_pms_disc",
   "type": "arrow",
   "x": 116.67,
   "y": 866,
   "width": 107.33,
   "height": 151.33,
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
   "version": 4,
   "versionNonce": 31261,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     0.0,
     151.33
    ],
    [
     107.33,
     151.33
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
     0.6667,
     1
    ]
   },
   "endBinding": {
    "elementId": "discovery_service",
    "mode": "orbit",
    "fixedPoint": [
     0,
     0.6666
    ]
   }
  },
  {
   "id": "d17166f6",
   "type": "text",
   "x": 90,
   "y": 1025.33,
   "width": 78.0,
   "height": 73.6,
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
   "version": 4,
   "versionNonce": 31268,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "originalText": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "rawText": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_book_disc",
   "type": "arrow",
   "x": 972.67,
   "y": 876,
   "width": 0.0,
   "height": 82,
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
   "version": 4,
   "versionNonce": 31275,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     0.0,
     82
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
     0.3334,
     1
    ]
   },
   "endBinding": {
    "elementId": "discovery_service",
    "mode": "orbit",
    "fixedPoint": [
     0.9772,
     0
    ]
   }
  },
  {
   "id": "cf54ae76",
   "type": "text",
   "x": 886.67,
   "y": 880,
   "width": 78.0,
   "height": 73.6,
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
   "version": 4,
   "versionNonce": 31282,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "originalText": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "rawText": "Registers,\nsends\nheartbeat\n[HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_sea_disc",
   "type": "arrow",
   "x": 430,
   "y": 1108,
   "width": 0,
   "height": 48,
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
   "version": 4,
   "versionNonce": 31289,
   "isDeleted": false,
   "boundElements": null,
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
     -48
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
     0.5001,
     0
    ]
   },
   "endBinding": {
    "elementId": "discovery_service",
    "mode": "orbit",
    "fixedPoint": [
     0.2632,
     1
    ]
   }
  },
  {
   "id": "a7c80f33",
   "type": "text",
   "x": 438,
   "y": 1066,
   "width": 142.0,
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
   "seed": 1076,
   "version": 4,
   "versionNonce": 31296,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Registers, sends\nheartbeat [HTTPS]",
   "originalText": "Registers, sends\nheartbeat [HTTPS]",
   "rawText": "Registers, sends\nheartbeat [HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_evt_disc",
   "type": "arrow",
   "x": 750,
   "y": 1108,
   "width": 0,
   "height": 48,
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
   "version": 4,
   "versionNonce": 31303,
   "isDeleted": false,
   "boundElements": null,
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
     -48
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
     0.5001,
     0
    ]
   },
   "endBinding": {
    "elementId": "discovery_service",
    "mode": "orbit",
    "fixedPoint": [
     0.6842,
     1
    ]
   }
  },
  {
   "id": "7a1a3535",
   "type": "text",
   "x": 758,
   "y": 1066,
   "width": 142.0,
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
   "seed": 1078,
   "version": 4,
   "versionNonce": 31310,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Registers, sends\nheartbeat [HTTPS]",
   "originalText": "Registers, sends\nheartbeat [HTTPS]",
   "rawText": "Registers, sends\nheartbeat [HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_pms_kafka",
   "type": "arrow",
   "x": 73.33,
   "y": 866,
   "width": 0.0,
   "height": 398,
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
   "version": 4,
   "versionNonce": 31317,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     0.0,
     398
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
     0.3333,
     1
    ]
   },
   "endBinding": {
    "elementId": "kafka_broker",
    "mode": "orbit",
    "fixedPoint": [
     0.0413,
     0
    ]
   }
  },
  {
   "id": "fe12130e",
   "type": "text",
   "x": 81.33,
   "y": 1140,
   "width": 106.0,
   "height": 55.2,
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
   "version": 4,
   "versionNonce": 31324,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Consumes and\npublishes\n[Kafka]",
   "originalText": "Consumes and\npublishes\n[Kafka]",
   "rawText": "Consumes and\npublishes\n[Kafka]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_book_kafka",
   "type": "arrow",
   "x": 1019.33,
   "y": 876,
   "width": 0.0,
   "height": 388,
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
   "version": 4,
   "versionNonce": 31331,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     0.0,
     388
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
     0.6666,
     1
    ]
   },
   "endBinding": {
    "elementId": "kafka_broker",
    "mode": "orbit",
    "fixedPoint": [
     0.9422,
     0
    ]
   }
  },
  {
   "id": "1e1d9073",
   "type": "text",
   "x": 878.33,
   "y": 1110,
   "width": 133.0,
   "height": 55.2,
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
   "version": 4,
   "versionNonce": 31338,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "One group\nconsumes,\npublishes [Kafka]",
   "originalText": "One group\nconsumes,\npublishes [Kafka]",
   "rawText": "One group\nconsumes,\npublishes [Kafka]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_sea_kafka",
   "type": "arrow",
   "x": 430,
   "y": 1216,
   "width": 0,
   "height": 48,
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
   "version": 4,
   "versionNonce": 31345,
   "isDeleted": false,
   "boundElements": null,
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
     48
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
     0.5001,
     1
    ]
   },
   "endBinding": {
    "elementId": "kafka_broker",
    "mode": "orbit",
    "fixedPoint": [
     0.381,
     0
    ]
   }
  },
  {
   "id": "8e558533",
   "type": "text",
   "x": 438,
   "y": 1228,
   "width": 216.0,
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
   "seed": 1084,
   "version": 4,
   "versionNonce": 31352,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Consumes, publishes [Kafka]",
   "originalText": "Consumes, publishes [Kafka]",
   "rawText": "Consumes, publishes [Kafka]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_evt_kafka",
   "type": "arrow",
   "x": 750,
   "y": 1206,
   "width": 0,
   "height": 58,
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
   "version": 4,
   "versionNonce": 31359,
   "isDeleted": false,
   "boundElements": null,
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
     58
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
     0.5001,
     1
    ]
   },
   "endBinding": {
    "elementId": "kafka_broker",
    "mode": "orbit",
    "fixedPoint": [
     0.6857,
     0
    ]
   }
  },
  {
   "id": "7fc3294f",
   "type": "text",
   "x": 758,
   "y": 1228,
   "width": 216.0,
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
   "seed": 1086,
   "version": 4,
   "versionNonce": 31366,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Consumes, publishes [Kafka]",
   "originalText": "Consumes, publishes [Kafka]",
   "rawText": "Consumes, publishes [Kafka]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_cp_kafka",
   "type": "arrow",
   "x": 1130,
   "y": 214,
   "width": 44,
   "height": 1091.0,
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
   "version": 4,
   "versionNonce": 31373,
   "isDeleted": false,
   "boundElements": null,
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
     1091.0
    ],
    [
     -44,
     1091.0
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
     0.8519,
     1
    ]
   },
   "endBinding": {
    "elementId": "kafka_broker",
    "mode": "orbit",
    "fixedPoint": [
     1,
     0.5001
    ]
   }
  },
  {
   "id": "0c9ce8c6",
   "type": "text",
   "x": 972.0,
   "y": 252,
   "width": 150.0,
   "height": 55.2,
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
   "version": 4,
   "versionNonce": 31380,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Booking and search\nrequests, outcomes\n[Kafka, SASL_SSL]",
   "originalText": "Booking and search\nrequests, outcomes\n[Kafka, SASL_SSL]",
   "rawText": "Booking and search\nrequests, outcomes\n[Kafka, SASL_SSL]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true
  },
  {
   "id": "r_spms_kafka",
   "type": "arrow",
   "x": 300,
   "y": 1444,
   "width": 0,
   "height": 98,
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
   "version": 4,
   "versionNonce": 31387,
   "isDeleted": false,
   "boundElements": null,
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
     -98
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
     0
    ]
   },
   "endBinding": {
    "elementId": "kafka_broker",
    "mode": "orbit",
    "fixedPoint": [
     0.2571,
     1
    ]
   }
  },
  {
   "id": "542d0665",
   "type": "text",
   "x": 308,
   "y": 1392,
   "width": 181.0,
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
   "seed": 1090,
   "version": 4,
   "versionNonce": 31394,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Partner-room messages\n[Kafka, SASL_SSL]",
   "originalText": "Partner-room messages\n[Kafka, SASL_SSL]",
   "rawText": "Partner-room messages\n[Kafka, SASL_SSL]",
   "fontSize": 16,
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
   "x": 480,
   "y": 1450,
   "width": 700,
   "height": 206,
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
   "version": 4,
   "versionNonce": 31415,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false
  },
  {
   "id": "787f6df4",
   "type": "text",
   "x": 494,
   "y": 1455,
   "width": 59.0,
   "height": 20.7,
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
   "version": 4,
   "versionNonce": 31422,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Legend",
   "originalText": "Legend",
   "rawText": "Legend",
   "fontSize": 18,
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
   "x": 494,
   "y": 1484,
   "width": 46,
   "height": 15,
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
   "version": 4,
   "versionNonce": 31429,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false
  },
  {
   "id": "a9ef99c7",
   "type": "text",
   "x": 550,
   "y": 1482,
   "width": 50.0,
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
   "version": 4,
   "versionNonce": 31436,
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
   "x": 494,
   "y": 1508,
   "width": 46,
   "height": 15,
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
   "version": 4,
   "versionNonce": 31443,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false
  },
  {
   "id": "11b876c5",
   "type": "text",
   "x": 550,
   "y": 1506,
   "width": 284.0,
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
   "version": 4,
   "versionNonce": 31450,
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
   "x": 494,
   "y": 1532,
   "width": 46,
   "height": 15,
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
   "version": 4,
   "versionNonce": 31457,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false
  },
  {
   "id": "46d6e197",
   "type": "text",
   "x": 550,
   "y": 1530,
   "width": 269.0,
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
   "version": 4,
   "versionNonce": 31464,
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
   "x": 494,
   "y": 1556,
   "width": 46,
   "height": 15,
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
   "version": 4,
   "versionNonce": 31471,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false
  },
  {
   "id": "e2f91943",
   "type": "text",
   "x": 550,
   "y": 1554,
   "width": 195.0,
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
   "version": 4,
   "versionNonce": 31478,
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
   "x": 840,
   "y": 1491,
   "width": 46,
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
   "version": 4,
   "versionNonce": 31485,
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
     46,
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
   "x": 896,
   "y": 1482,
   "width": 141.0,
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
   "version": 4,
   "versionNonce": 31492,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Call (HTTPS, RESP)",
   "originalText": "Call (HTTPS, RESP)",
   "rawText": "Call (HTTPS, RESP)",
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
   "x": 840,
   "y": 1515,
   "width": 46,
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
   "version": 4,
   "versionNonce": 31499,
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
     46,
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
   "x": 896,
   "y": 1506,
   "width": 115.0,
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
   "version": 4,
   "versionNonce": 31506,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Kafka message",
   "originalText": "Kafka message",
   "rawText": "Kafka message",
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
   "x": 840,
   "y": 1536,
   "width": 337.0,
   "height": 110.4,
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
   "version": 4,
   "versionNonce": 31513,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795600000000,
   "link": null,
   "locked": false,
   "text": "Stacked boxes = number of running instances.\nArrow points from caller to callee.\nSearch and Event have no REST route.\nAccount, Catalogue and Rating also\nuse Kafka; those links are in the\nbackend container diagram.",
   "originalText": "Stacked boxes = number of running instances.\nArrow points from caller to callee.\nSearch and Event have no REST route.\nAccount, Catalogue and Rating also\nuse Kafka; those links are in the\nbackend container diagram.",
   "rawText": "Stacked boxes = number of running instances.\nArrow points from caller to callee.\nSearch and Event have no REST route.\nAccount, Catalogue and Rating also\nuse Kafka; those links are in the\nbackend container diagram.",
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