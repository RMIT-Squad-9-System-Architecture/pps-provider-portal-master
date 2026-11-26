---
excalidraw-plugin: parsed
excalidraw-autoexport: svg
tags: [c4, excalidraw, context, pps]
aliases: [Provider Portal System Context, C4 L1 Provider Portal]
---

# ✏️ D02 — Sơ đồ System Context

> [!abstract] Tóm tắt
> Sơ đồ C4 System Context v0.3 thể hiện phạm vi Provider Portal, các tác nhân và hệ thống bên ngoài tham gia vào RoomScanner.

**Điều hướng:** ⬆ [[technical-documents/c4/00-index|C4 Architecture]] · [[technical-documents/c4/01-context-provider-portal|Đặc tả D02]]

## 🔗 Liên kết kiến thức

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/01-system-context-walkthrough|D02 Walkthrough]]

%%
# Excalidraw Data

## Text Elements
[System Context Diagram] Provider Portal - RoomScanner Squad 9 ^3c6de1b7

Team 17 (Provider Portal) - Updated 2026-11-24 - Draft v0.3 for team review (PLAN-M1-02 D02) ^556858cc

RoomScanner Squad 9 [Ecosystem: Team 17 + Team 18] ^99967a8b

Third-party services [External] ^c72d1b31

Cross-squad PMS network [Shared by two squads] ^e5e9e06b

Accommodation Provider
[Person]
One provider account, also
used by the receptionist ^95f2d30a

Guest
[Person]
Searches, books, pays for and
reviews accommodation ^7c8fbde4

Provider Portal
[Software System]
Manages branches, rooms, bookings,
discounts and PMS subscription
Frontend: React SPA. Backend:
Spring Boot microservices ^d2ba5427

Customer Portal
[Software System: partner, Team
18]
Guest search, booking, payment,
reviews and events ^79b4ee49

Email Service
[External System: SMTP]
Delivers account activation
emails ^5377cde8

Google Identity*
[External System: SSO, OIDC]
Provider sign-up and sign-in
with Google ^ddcb32b8

PayPal Sandbox*
[External System: payment
gateway]
Shared platform account: escrow
release, refund, PMS fee ^79fdc301

Shared PMS
[Software System: shared, Machine
5]
Stores rooms shared across
RoomScanner ecosystems ^8006cee9

Partner Squad RoomScanner
[Software System: other sub-region]
Customer and Provider Portals of
the partner squad ^5ee45227

Manages account, rooms
and bookings [HTTPS] ^8c79df15

Searches, books, pays
and reviews [HTTPS] ^f4633021

Requests, favorites, rating replies [Kafka] ^4dca4e42

Gets cities and booking status [REST/HTTPS] ^5184555f

Replies, outcomes, rating requests,
event notices [Kafka] ^3167c92b

Sends
activation
email [SMTP] ^419841ee

Delivers
activation link
[Email] ^2a522c43

Authenticates
provider
[OIDC/HTTPS] ^de6290b1

Releases or
refunds escrow;
charges PMS fee
[HTTPS] ^cdab9a0c

Publishes shared
rooms [Kafka] ^ed88bcf2

Forwards partner
bookings* [Kafka] ^d25f880e

Reads partner-
squad rooms
[Kafka] ^e556624c

Shares partner rooms and bookings [Kafka] ^684f5e0e

Legend ^ec95d4cb

Person ^076c5797

Software System (in scope) ^c968d7ac

External / partner software system ^cec4fd17

Boundary (dashed frame) ^0d733255

Synchronous call (HTTPS, REST, JDBC, Redis, SMTP) ^fa2ee9fe

Asynchronous message (Kafka) ^ed0c2606

Stacked boxes = number of running instances
(not used at Context level: no containers)
Boundaries group ecosystems, not containers
* Proposed, pending confirmation - see D02 note ^6cd8ca8a

Cloudflare R2*
[External System: S3-compatible
object storage]
Room images and provider logos ^fb86c1cd

Stores and serves
images [S3
API/HTTPS] ^bf3b86ba

Approves PMS
fee payment
[HTTPS] ^930dd6a0

Provides PP shared
rooms [Kafka] ^b8477f9e

## Drawing
```json
{
 "type": "excalidraw",
 "version": 2,
 "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin/releases/tag/2.29.4",
 "elements": [
  {
   "id": "3c6de1b7",
   "type": "text",
   "x": -131.79365232679356,
   "y": 30.834318845642713,
   "width": 909.119384765625,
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
   "seed": 478163328,
   "version": 70,
   "versionNonce": 1630069089,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627377,
   "link": null,
   "locked": false,
   "text": "[System Context Diagram] Provider Portal - RoomScanner Squad 9",
   "originalText": "[System Context Diagram] Provider Portal - RoomScanner Squad 9",
   "fontSize": 32,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "[System Context Diagram] Provider Portal - RoomScanner Squad 9",
   "hasTextLink": false,
   "index": "a0",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "556858cc",
   "type": "text",
   "x": -251.34099729749664,
   "y": 79.93431884564271,
   "width": 754.5593872070312,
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
   "seed": 1181241944,
   "version": 70,
   "versionNonce": 187174209,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627378,
   "link": null,
   "locked": false,
   "text": "Team 17 (Provider Portal) - Updated 2026-11-24 - Draft v0.3 for team review (PLAN-M1-02 D02)",
   "originalText": "Team 17 (Provider Portal) - Updated 2026-11-24 - Draft v0.3 for team review (PLAN-M1-02 D02)",
   "fontSize": 18,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Team 17 (Provider Portal) - Updated 2026-11-24 - Draft v0.3 for team review (PLAN-M1-02 D02)",
   "hasTextLink": false,
   "index": "a1",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "squad_boundary",
   "type": "rectangle",
   "x": 400,
   "y": 470,
   "width": 1261.3143209429547,
   "height": 390,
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
   "seed": 958682847,
   "version": 65,
   "versionNonce": 995511375,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462529526,
   "link": null,
   "locked": false,
   "index": "a2",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "99967a8b",
   "type": "text",
   "x": 776.8825818715203,
   "y": 473.76629520948416,
   "width": 416.75360107421875,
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
   "seed": 440213416,
   "version": 412,
   "versionNonce": 1025437711,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462584867,
   "link": null,
   "locked": false,
   "text": "RoomScanner Squad 9 [Ecosystem: Team 17 + Team 18]",
   "originalText": "RoomScanner Squad 9 [Ecosystem: Team 17 + Team 18]",
   "fontSize": 18,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "RoomScanner Squad 9 [Ecosystem: Team 17 + Team 18]",
   "hasTextLink": false,
   "index": "a3",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "third_party_boundary",
   "type": "rectangle",
   "x": -120,
   "y": 300,
   "width": 400,
   "height": 960,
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
   "seed": 1812140442,
   "version": 2,
   "versionNonce": 1613170785,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462493566,
   "link": null,
   "locked": false,
   "index": "a4",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "c72d1b31",
   "type": "text",
   "x": -104,
   "y": 1226,
   "width": 241.32574462890625,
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
   "seed": 127978095,
   "version": 4,
   "versionNonce": 672578849,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627378,
   "link": null,
   "locked": false,
   "text": "Third-party services [External]",
   "originalText": "Third-party services [External]",
   "fontSize": 18,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Third-party services [External]",
   "hasTextLink": false,
   "index": "a5",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "pms_network_boundary",
   "type": "rectangle",
   "x": 531.1325072845252,
   "y": 917.4752500022878,
   "width": 1073.7361033693107,
   "height": 330,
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
   "seed": 939042956,
   "version": 155,
   "versionNonce": 852945007,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463067579,
   "link": null,
   "locked": false,
   "index": "a6",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "e5e9e06b",
   "type": "text",
   "x": 547.7960635363856,
   "y": 1215.066674926675,
   "width": 390.74365234375,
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
   "seed": 113971124,
   "version": 203,
   "versionNonce": 1071514255,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463067579,
   "link": null,
   "locked": false,
   "text": "Cross-squad PMS network [Shared by two squads]",
   "originalText": "Cross-squad PMS network [Shared by two squads]",
   "fontSize": 18,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Cross-squad PMS network [Shared by two squads]",
   "hasTextLink": false,
   "index": "a7",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "accommodation_provider-head",
   "type": "ellipse",
   "x": 551.7935434354793,
   "y": 173.51795641180507,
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
   "seed": 1801823909,
   "version": 253,
   "versionNonce": 933428335,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462599169,
   "link": null,
   "locked": false,
   "index": "a8",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "accommodation_provider",
   "type": "rectangle",
   "x": 436.79354343547925,
   "y": 235.51795641180507,
   "width": 300,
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
   "seed": 1929338155,
   "version": 253,
   "versionNonce": 2047317647,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "95f2d30a"
    },
    {
     "type": "arrow",
     "id": "r_provider_pp"
    },
    {
     "type": "arrow",
     "id": "r_email_provider"
    },
    {
     "type": "arrow",
     "id": "r_provider_paypal"
    }
   ],
   "updated": 1795462599169,
   "link": null,
   "locked": false,
   "customData": {
    "legacyTextWrap": true
   },
   "index": "a9",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "95f2d30a",
   "type": "text",
   "x": 495.59363803997144,
   "y": 253.71795641180506,
   "width": 182.39981079101562,
   "height": 73.6,
   "angle": 0,
   "strokeColor": "#ffffff",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 27911968,
   "version": 258,
   "versionNonce": 1605468367,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462617836,
   "link": null,
   "locked": false,
   "text": "Accommodation Provider\n[Person]\nOne provider account, also\nused by the receptionist",
   "originalText": "Accommodation Provider\n[Person]\nOne provider account, also\nused by the receptionist",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "accommodation_provider",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Accommodation Provider\n[Person]\nOne provider account, also\nused by the receptionist",
   "hasTextLink": false,
   "index": "aA",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "guest-head",
   "type": "ellipse",
   "x": 1398.0687105909205,
   "y": 189.52775626375802,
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
    "g-guest"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1815115026,
   "version": 201,
   "versionNonce": 2037072225,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462560260,
   "link": null,
   "locked": false,
   "index": "aB",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "guest",
   "type": "rectangle",
   "x": 1283.0687105909205,
   "y": 251.52775626375802,
   "width": 300,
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
    "g-guest"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1193448330,
   "version": 201,
   "versionNonce": 740191553,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "7c8fbde4"
    },
    {
     "type": "arrow",
     "id": "r_guest_cp"
    }
   ],
   "updated": 1795462560260,
   "link": null,
   "locked": false,
   "customData": {
    "legacyTextWrap": true
   },
   "index": "aC",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "7c8fbde4",
   "type": "text",
   "x": 1332.1808169141627,
   "y": 269.727756263758,
   "width": 201.77578735351562,
   "height": 73.6,
   "angle": 0,
   "strokeColor": "#ffffff",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 924765564,
   "version": 203,
   "versionNonce": 929329409,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627379,
   "link": null,
   "locked": false,
   "text": "Guest\n[Person]\nSearches, books, pays for and\nreviews accommodation",
   "originalText": "Guest\n[Person]\nSearches, books, pays for and\nreviews accommodation",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "guest",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Guest\n[Person]\nSearches, books, pays for and\nreviews accommodation",
   "hasTextLink": false,
   "index": "aD",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "provider_portal",
   "type": "rectangle",
   "x": 450,
   "y": 520,
   "width": 360,
   "height": 210,
   "angle": 0,
   "strokeColor": "#0B4884",
   "backgroundColor": "#1168BD",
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
   "seed": 438989806,
   "version": 3,
   "versionNonce": 1871736911,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "d2ba5427"
    },
    {
     "type": "arrow",
     "id": "r_provider_pp"
    },
    {
     "type": "arrow",
     "id": "r_cp_pp_kafka"
    },
    {
     "type": "arrow",
     "id": "r_cp_pp_rest"
    },
    {
     "type": "arrow",
     "id": "r_pp_cp"
    },
    {
     "type": "arrow",
     "id": "r_pp_email"
    },
    {
     "type": "arrow",
     "id": "r_pp_sso"
    },
    {
     "type": "arrow",
     "id": "r_pp_paypal"
    },
    {
     "id": "r_pp_pms",
     "type": "arrow"
    },
    {
     "id": "r_pms_pp",
     "type": "arrow"
    },
    {
     "type": "arrow",
     "id": "r_pp_r2"
    }
   ],
   "updated": 1795463058503,
   "link": null,
   "locked": false,
   "customData": {
    "legacyTextWrap": true
   },
   "index": "aE",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "d2ba5427",
   "type": "text",
   "x": 503.64012145996094,
   "y": 569.8,
   "width": 252.71975708007812,
   "height": 110.39999999999999,
   "angle": 0,
   "strokeColor": "#ffffff",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1631775358,
   "version": 5,
   "versionNonce": 512796897,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627379,
   "link": null,
   "locked": false,
   "text": "Provider Portal\n[Software System]\nManages branches, rooms, bookings,\ndiscounts and PMS subscription\nFrontend: React SPA. Backend:\nSpring Boot microservices",
   "originalText": "Provider Portal\n[Software System]\nManages branches, rooms, bookings,\ndiscounts and PMS subscription\nFrontend: React SPA. Backend:\nSpring Boot microservices",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "provider_portal",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Provider Portal\n[Software System]\nManages branches, rooms, bookings,\ndiscounts and PMS subscription\nFrontend: React SPA. Backend:\nSpring Boot microservices",
   "hasTextLink": false,
   "index": "aF",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "customer_portal",
   "type": "rectangle",
   "x": 1279.137493148656,
   "y": 522.6542715924074,
   "width": 340,
   "height": 210,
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
   "seed": 1541804687,
   "version": 99,
   "versionNonce": 1212027905,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "79b4ee49"
    },
    {
     "type": "arrow",
     "id": "r_guest_cp"
    },
    {
     "type": "arrow",
     "id": "r_cp_pp_kafka"
    },
    {
     "type": "arrow",
     "id": "r_cp_pp_rest"
    },
    {
     "type": "arrow",
     "id": "r_pp_cp"
    },
    {
     "id": "r_cp_pms",
     "type": "arrow"
    }
   ],
   "updated": 1795463058503,
   "link": null,
   "locked": false,
   "customData": {
    "legacyTextWrap": true
   },
   "index": "aG",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "79b4ee49",
   "type": "text",
   "x": 1336.1296272428942,
   "y": 581.6542715924074,
   "width": 226.01573181152344,
   "height": 92,
   "angle": 0,
   "strokeColor": "#ffffff",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1136108455,
   "version": 100,
   "versionNonce": 1730864321,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627379,
   "link": null,
   "locked": false,
   "text": "Customer Portal\n[Software System: partner, Team\n18]\nGuest search, booking, payment,\nreviews and events",
   "originalText": "Customer Portal\n[Software System: partner, Team\n18]\nGuest search, booking, payment,\nreviews and events",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "customer_portal",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Customer Portal\n[Software System: partner, Team\n18]\nGuest search, booking, payment,\nreviews and events",
   "hasTextLink": false,
   "index": "aH",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "email_service",
   "type": "rectangle",
   "x": -80,
   "y": 340,
   "width": 320,
   "height": 150,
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
   "seed": 1973214823,
   "version": 2,
   "versionNonce": 603418497,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "5377cde8"
    },
    {
     "type": "arrow",
     "id": "r_pp_email"
    },
    {
     "type": "arrow",
     "id": "r_email_provider"
    }
   ],
   "updated": 1795462493566,
   "link": null,
   "locked": false,
   "customData": {
    "legacyTextWrap": true
   },
   "index": "aI",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "5377cde8",
   "type": "text",
   "x": -12.335899353027344,
   "y": 378.2,
   "width": 184.6717987060547,
   "height": 73.6,
   "angle": 0,
   "strokeColor": "#ffffff",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1625792788,
   "version": 4,
   "versionNonce": 1020437665,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627379,
   "link": null,
   "locked": false,
   "text": "Email Service\n[External System: SMTP]\nDelivers account activation\nemails",
   "originalText": "Email Service\n[External System: SMTP]\nDelivers account activation\nemails",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "email_service",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Email Service\n[External System: SMTP]\nDelivers account activation\nemails",
   "hasTextLink": false,
   "index": "aJ",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "google_identity",
   "type": "rectangle",
   "x": -80,
   "y": 590,
   "width": 320,
   "height": 150,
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
   "seed": 1259191106,
   "version": 2,
   "versionNonce": 759158625,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "ddcb32b8"
    },
    {
     "type": "arrow",
     "id": "r_pp_sso"
    }
   ],
   "updated": 1795462493566,
   "link": null,
   "locked": false,
   "customData": {
    "legacyTextWrap": true
   },
   "index": "aK",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "ddcb32b8",
   "type": "text",
   "x": -22.207862854003906,
   "y": 628.2,
   "width": 204.4157257080078,
   "height": 73.6,
   "angle": 0,
   "strokeColor": "#ffffff",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 825873197,
   "version": 4,
   "versionNonce": 725051521,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627379,
   "link": null,
   "locked": false,
   "text": "Google Identity*\n[External System: SSO, OIDC]\nProvider sign-up and sign-in\nwith Google",
   "originalText": "Google Identity*\n[External System: SSO, OIDC]\nProvider sign-up and sign-in\nwith Google",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "google_identity",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Google Identity*\n[External System: SSO, OIDC]\nProvider sign-up and sign-in\nwith Google",
   "hasTextLink": false,
   "index": "aL",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "payment_gateway",
   "type": "rectangle",
   "x": -80,
   "y": 840,
   "width": 320,
   "height": 170,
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
   "seed": 196814234,
   "version": 2,
   "versionNonce": 1693467457,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "79fdc301"
    },
    {
     "type": "arrow",
     "id": "r_pp_paypal"
    },
    {
     "type": "arrow",
     "id": "r_provider_paypal"
    }
   ],
   "updated": 1795462493566,
   "link": null,
   "locked": false,
   "customData": {
    "legacyTextWrap": true
   },
   "index": "aM",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "79fdc301",
   "type": "text",
   "x": -31.66388702392578,
   "y": 879,
   "width": 223.32777404785156,
   "height": 92,
   "angle": 0,
   "strokeColor": "#ffffff",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1242911822,
   "version": 4,
   "versionNonce": 471380065,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627379,
   "link": null,
   "locked": false,
   "text": "PayPal Sandbox*\n[External System: payment\ngateway]\nShared platform account: escrow\nrelease, refund, PMS fee",
   "originalText": "PayPal Sandbox*\n[External System: payment\ngateway]\nShared platform account: escrow\nrelease, refund, PMS fee",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "payment_gateway",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "PayPal Sandbox*\n[External System: payment\ngateway]\nShared platform account: escrow\nrelease, refund, PMS fee",
   "hasTextLink": false,
   "index": "aN",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "shared_pms",
   "type": "rectangle",
   "x": 591.7960635363856,
   "y": 979.066674926675,
   "width": 360,
   "height": 170,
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
   "seed": 999829241,
   "version": 201,
   "versionNonce": 1832704175,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "8006cee9"
    },
    {
     "id": "r_pp_pms",
     "type": "arrow"
    },
    {
     "id": "r_pms_pp",
     "type": "arrow"
    },
    {
     "id": "r_cp_pms",
     "type": "arrow"
    },
    {
     "id": "r_partner_pms",
     "type": "arrow"
    },
    {
     "type": "arrow",
     "id": "r_pms_partner"
    }
   ],
   "updated": 1795463067579,
   "link": null,
   "locked": false,
   "customData": {
    "legacyTextWrap": true
   },
   "index": "aO",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "8006cee9",
   "type": "text",
   "x": 650.4121981799403,
   "y": 1018.066674926675,
   "width": 242.76773071289062,
   "height": 92,
   "angle": 0,
   "strokeColor": "#ffffff",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1632629720,
   "version": 203,
   "versionNonce": 1352395471,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463067579,
   "link": null,
   "locked": false,
   "text": "Shared PMS\n[Software System: shared, Machine\n5]\nStores rooms shared across\nRoomScanner ecosystems",
   "originalText": "Shared PMS\n[Software System: shared, Machine\n5]\nStores rooms shared across\nRoomScanner ecosystems",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "shared_pms",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Shared PMS\n[Software System: shared, Machine\n5]\nStores rooms shared across\nRoomScanner ecosystems",
   "hasTextLink": false,
   "index": "aP",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "partner_squad",
   "type": "rectangle",
   "x": 1196.8128095271866,
   "y": 978.4031652597803,
   "width": 360,
   "height": 170,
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
   "seed": 1947382420,
   "version": 261,
   "versionNonce": 940870479,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "5ee45227"
    },
    {
     "id": "r_partner_pms",
     "type": "arrow"
    },
    {
     "type": "arrow",
     "id": "r_pms_partner"
    }
   ],
   "updated": 1795463067581,
   "link": null,
   "locked": false,
   "customData": {
    "legacyTextWrap": true
   },
   "index": "aQ",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "5ee45227",
   "type": "text",
   "x": 1251.076946795253,
   "y": 1026.6031652597803,
   "width": 251.4717254638672,
   "height": 73.6,
   "angle": 0,
   "strokeColor": "#ffffff",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 698594026,
   "version": 263,
   "versionNonce": 1461995887,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463067581,
   "link": null,
   "locked": false,
   "text": "Partner Squad RoomScanner\n[Software System: other sub-region]\nCustomer and Provider Portals of\nthe partner squad",
   "originalText": "Partner Squad RoomScanner\n[Software System: other sub-region]\nCustomer and Provider Portals of\nthe partner squad",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "partner_squad",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Partner Squad RoomScanner\n[Software System: other sub-region]\nCustomer and Provider Portals of\nthe partner squad",
   "hasTextLink": false,
   "index": "aR",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_provider_pp",
   "type": "arrow",
   "x": 586.1116601913532,
   "y": 351.5179564118051,
   "width": 1.562359456922536,
   "height": 162.48204358819493,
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
   "seed": 1525876052,
   "version": 254,
   "versionNonce": 1416658639,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "8c79df15"
    }
   ],
   "updated": 1795462599169,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     1.562359456922536,
     162.48204358819493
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
     0.4957867421986604,
     0.5042132578013394
    ]
   },
   "endBinding": {
    "elementId": "provider_portal",
    "mode": "orbit",
    "fixedPoint": [
     0.38474616781056326,
     0.38474616781056303
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "aS",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "8c79df15",
   "type": "text",
   "x": 512.5109353177636,
   "y": 416.6589782059025,
   "width": 148.76380920410156,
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
   "seed": 1146660998,
   "version": 4,
   "versionNonce": 2014486529,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627380,
   "link": null,
   "locked": false,
   "text": "Manages account, rooms\nand bookings [HTTPS]",
   "originalText": "Manages account, rooms\nand bookings [HTTPS]",
   "fontSize": 14,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_provider_pp",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Manages account, rooms\nand bookings [HTTPS]",
   "hasTextLink": false,
   "index": "aT",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_guest_cp",
   "type": "arrow",
   "x": 1431.0134990394274,
   "y": 367.527756263758,
   "width": 1.109348523127892,
   "height": 149.12651532864953,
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
   "seed": 735034882,
   "version": 298,
   "versionNonce": 373477633,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "f4633021"
    }
   ],
   "updated": 1795462560260,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     1.109348523127892,
     149.12651532864953
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "guest",
    "mode": "orbit",
    "fixedPoint": [
     0.49165945298327945,
     0.508340547016721
    ]
   },
   "endBinding": {
    "elementId": "customer_portal",
    "mode": "orbit",
    "fixedPoint": [
     0.4521657493300548,
     0.4521657493300538
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "aU",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "f4633021",
   "type": "text",
   "x": 1366.1672791359524,
   "y": 425.9910139280828,
   "width": 130.80178833007812,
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
   "seed": 701808368,
   "version": 4,
   "versionNonce": 664860641,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627380,
   "link": null,
   "locked": false,
   "text": "Searches, books, pays\nand reviews [HTTPS]",
   "originalText": "Searches, books, pays\nand reviews [HTTPS]",
   "fontSize": 14,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_guest_cp",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Searches, books, pays\nand reviews [HTTPS]",
   "hasTextLink": false,
   "index": "aV",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_cp_pp_kafka",
   "type": "arrow",
   "x": 1273.137493148656,
   "y": 559.2933851411696,
   "width": 457.13749314865584,
   "height": 2.2978173487276763,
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
   "seed": 1629748728,
   "version": 99,
   "versionNonce": 1892419791,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "4dca4e42"
    }
   ],
   "updated": 1795462519960,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -457.13749314865584,
     -2.2978173487276763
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
     0.1760483005828706,
     0.17604830058286974
    ]
   },
   "endBinding": {
    "elementId": "provider_portal",
    "mode": "orbit",
    "fixedPoint": [
     0.8254780855353737,
     0.17452191446462578
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "aW",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "4dca4e42",
   "type": "text",
   "x": 918.778936393664,
   "y": 550.0944764668058,
   "width": 251.57962036132812,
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
   "seed": 943239975,
   "version": 4,
   "versionNonce": 660165569,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627380,
   "link": null,
   "locked": false,
   "text": "Requests, favorites, rating replies [Kafka]",
   "originalText": "Requests, favorites, rating replies [Kafka]",
   "fontSize": 14,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_cp_pp_kafka",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Requests, favorites, rating replies [Kafka]",
   "hasTextLink": false,
   "index": "aX",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_cp_pp_rest",
   "type": "arrow",
   "x": 1273.137493148656,
   "y": 627.1048628512334,
   "width": 457.13749314865606,
   "height": 1.4812776055214272,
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
   "seed": 240251662,
   "version": 99,
   "versionNonce": 1460672239,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "5184555f"
    }
   ],
   "updated": 1795462519961,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -457.13749314865606,
     -1.4812776055214272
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
     0.5001
    ]
   },
   "endBinding": {
    "elementId": "provider_portal",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     0.5001
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "aY",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "5184555f",
   "type": "text",
   "x": 910.9109096602654,
   "y": 618.3142240484727,
   "width": 267.315673828125,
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
   "seed": 137869476,
   "version": 4,
   "versionNonce": 1801139105,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627381,
   "link": null,
   "locked": false,
   "text": "Gets cities and booking status [REST/HTTPS]",
   "originalText": "Gets cities and booking status [REST/HTTPS]",
   "fontSize": 14,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_cp_pp_rest",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Gets cities and booking status [REST/HTTPS]",
   "hasTextLink": false,
   "index": "aZ",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_pp_cp",
   "type": "arrow",
   "x": 816,
   "y": 693.6187302696939,
   "width": 457.13749314865595,
   "height": 1.8027234027773602,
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
   "seed": 1722989660,
   "version": 99,
   "versionNonce": 300769551,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "3167c92b"
    }
   ],
   "updated": 1795462519961,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     457.13749314865595,
     1.8027234027773602
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "provider_portal",
    "mode": "orbit",
    "fixedPoint": [
     0.8254632676020008,
     0.8254632676020011
    ]
   },
   "endBinding": {
    "elementId": "customer_portal",
    "mode": "orbit",
    "fixedPoint": [
     0.17606235254075153,
     0.8239376474592459
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "aa",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "3167c92b",
   "type": "text",
   "x": 939.6459102706172,
   "y": 678.4200919710826,
   "width": 209.84567260742188,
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
   "seed": 284277890,
   "version": 4,
   "versionNonce": 936777601,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627381,
   "link": null,
   "locked": false,
   "text": "Replies, outcomes, rating requests,\nevent notices [Kafka]",
   "originalText": "Replies, outcomes, rating requests,\nevent notices [Kafka]",
   "fontSize": 14,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_pp_cp",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Replies, outcomes, rating requests,\nevent notices [Kafka]",
   "hasTextLink": false,
   "index": "ab",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_pp_email",
   "type": "arrow",
   "x": 448.9399496231279,
   "y": 530.126233495919,
   "width": 202.93994962312794,
   "height": 98.55029653716895,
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
   "seed": 1351531224,
   "version": 3,
   "versionNonce": 2112425775,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "419841ee"
    }
   ],
   "updated": 1795462493787,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -202.93994962312794,
     -98.55029653716895
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "provider_portal",
    "mode": "orbit",
    "fixedPoint": [
     0.30243910794169787,
     0.30243910794169737
    ]
   },
   "endBinding": {
    "elementId": "email_service",
    "mode": "orbit",
    "fixedPoint": [
     0.7096797244147649,
     0.2903202755852347
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "ac",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "419841ee",
   "type": "text",
   "x": 306.8420069770913,
   "y": 456.70108522733454,
   "width": 81.25593566894531,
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
   "seed": 2144181938,
   "version": 4,
   "versionNonce": 520716129,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627381,
   "link": null,
   "locked": false,
   "text": "Sends\nactivation\nemail [SMTP]",
   "originalText": "Sends\nactivation\nemail [SMTP]",
   "fontSize": 14,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_pp_email",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Sends\nactivation\nemail [SMTP]",
   "hasTextLink": false,
   "index": "ad",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_email_provider",
   "type": "arrow",
   "x": 132.47054345220502,
   "y": 334,
   "width": 298.46316986638146,
   "height": 74.99152736918916,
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
   "seed": 1970753706,
   "version": 322,
   "versionNonce": 2058734831,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "2a522c43"
    }
   ],
   "updated": 1795462599169,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     183.48030818399346,
     -70.09013744222273
    ],
    [
     298.46316986638146,
     -74.99152736918916
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "email_service",
    "mode": "orbit",
    "fixedPoint": [
     0.2760953345606144,
     0.27609533456061475
    ]
   },
   "endBinding": {
    "elementId": "accommodation_provider",
    "mode": "orbit",
    "fixedPoint": [
     0.18927299247868784,
     0.18927299247868787
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "ae",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "2a522c43",
   "type": "text",
   "x": 272.97091694381567,
   "y": 239.75986255777727,
   "width": 85.95986938476562,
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
   "seed": 1137651679,
   "version": 4,
   "versionNonce": 1061481281,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627381,
   "link": null,
   "locked": false,
   "text": "Delivers\nactivation link\n[Email]",
   "originalText": "Delivers\nactivation link\n[Email]",
   "fontSize": 14,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_email_provider",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Delivers\nactivation link\n[Email]",
   "hasTextLink": false,
   "index": "af",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_pp_sso",
   "type": "arrow",
   "x": 444.00000000000006,
   "y": 627.5221054609635,
   "width": 198.00000000000006,
   "height": 23.764953426997295,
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
   "seed": 1059257081,
   "version": 3,
   "versionNonce": 461197647,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "de6290b1"
    }
   ],
   "updated": 1795462493788,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -198.00000000000006,
     23.764953426997295
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "provider_portal",
    "mode": "orbit",
    "fixedPoint": [
     0.4217936674010752,
     0.42179366740107516
    ]
   },
   "endBinding": {
    "elementId": "google_identity",
    "mode": "orbit",
    "fixedPoint": [
     0.5329668144585724,
     0.5329668144585731
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "ag",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "de6290b1",
   "type": "text",
   "x": 300.2420349121094,
   "y": 615.2545821744621,
   "width": 89.51593017578125,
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
   "seed": 1840109256,
   "version": 4,
   "versionNonce": 1088936737,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627381,
   "link": null,
   "locked": false,
   "text": "Authenticates\nprovider\n[OIDC/HTTPS]",
   "originalText": "Authenticates\nprovider\n[OIDC/HTTPS]",
   "fontSize": 14,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_pp_sso",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Authenticates\nprovider\n[OIDC/HTTPS]",
   "hasTextLink": false,
   "index": "ah",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_pp_paypal",
   "type": "arrow",
   "x": 454.64134145909117,
   "y": 727.0896165110707,
   "width": 208.64134145909114,
   "height": 160.66566154835607,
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
   "seed": 1554762904,
   "version": 26,
   "versionNonce": 1053878145,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "cdab9a0c"
    }
   ],
   "updated": 1795462499678,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -114.89452498593266,
     87.3072917569474
    ],
    [
     -208.64134145909114,
     160.66566154835607
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "provider_portal",
    "mode": "orbit",
    "fixedPoint": [
     0.43555760093880264,
     0.43555760093880247
    ]
   },
   "endBinding": {
    "elementId": "payment_gateway",
    "mode": "orbit",
    "fixedPoint": [
     0.7203896083675418,
     0.7203896083675412
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "ai",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "cdab9a0c",
   "type": "text",
   "x": 290.774885015639,
   "y": 782.1969082680181,
   "width": 97.94386291503906,
   "height": 64.39999999999999,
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
   "seed": 594130309,
   "version": 4,
   "versionNonce": 341954305,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627381,
   "link": null,
   "locked": false,
   "text": "Releases or\nrefunds escrow;\ncharges PMS fee\n[HTTPS]",
   "originalText": "Releases or\nrefunds escrow;\ncharges PMS fee\n[HTTPS]",
   "fontSize": 14,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_pp_paypal",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Releases or\nrefunds escrow;\ncharges PMS fee\n[HTTPS]",
   "hasTextLink": false,
   "index": "aj",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_pp_pms",
   "type": "arrow",
   "x": 627.0775544109965,
   "y": 736,
   "width": 58.126307447106456,
   "height": 237.0666749266751,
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
   "seed": 390452953,
   "version": 259,
   "versionNonce": 1229832705,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "ed88bcf2"
    }
   ],
   "updated": 1795463076698,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     16.08791088232931,
     62.46327935978081
    ],
    [
     58.126307447106456,
     237.0666749266751
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "provider_portal",
    "mode": "orbit",
    "fixedPoint": [
     0.42390159526723353,
     0.5760984047327665
    ]
   },
   "endBinding": {
    "elementId": "shared_pms",
    "mode": "orbit",
    "fixedPoint": [
     0.29727773351839787,
     0.2972777335183978
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "ak",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "ed88bcf2",
   "type": "text",
   "x": 592.98253530065,
   "y": 782.3632793597808,
   "width": 100.36585998535156,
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
   "seed": 470939446,
   "version": 4,
   "versionNonce": 1882343137,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627381,
   "link": null,
   "locked": false,
   "text": "Publishes shared\nrooms [Kafka]",
   "originalText": "Publishes shared\nrooms [Kafka]",
   "fontSize": 14,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_pp_pms",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Publishes shared\nrooms [Kafka]",
   "hasTextLink": false,
   "index": "al",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_pms_pp",
   "type": "arrow",
   "x": 870.2987369196156,
   "y": 973.0666749266749,
   "width": 90.15463560364037,
   "height": 237.10046107145376,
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
   "seed": 687117442,
   "version": 237,
   "versionNonce": 1064409391,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "d25f880e"
    }
   ],
   "updated": 1795463074658,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -66.59958140932758,
     -176.7156975495799
    ],
    [
     -90.15463560364037,
     -237.10046107145376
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
     0.8131526832548865,
     0.186847316745113
    ]
   },
   "endBinding": {
    "elementId": "provider_portal",
    "mode": "orbit",
    "fixedPoint": [
     0.8842674957269373,
     0.8842674957269364
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "am",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "d25f880e",
   "type": "text",
   "x": 748.2102181323584,
   "y": 780.250977377095,
   "width": 110.97787475585938,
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
   "seed": 272849425,
   "version": 4,
   "versionNonce": 250135233,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627381,
   "link": null,
   "locked": false,
   "text": "Forwards partner\nbookings* [Kafka]",
   "originalText": "Forwards partner\nbookings* [Kafka]",
   "fontSize": 14,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_pms_pp",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Forwards partner\nbookings* [Kafka]",
   "hasTextLink": false,
   "index": "an",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_cp_pms",
   "type": "arrow",
   "x": 1381.8450946900052,
   "y": 738.6542715924074,
   "width": 424.0490311536196,
   "height": 314.2788067032941,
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
   "seed": 1639042339,
   "version": 384,
   "versionNonce": 53153423,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "e556624c"
    }
   ],
   "updated": 1795463071796,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -91.26400721611708,
     74.59501042848342
    ],
    [
     -424.0490311536196,
     314.2788067032941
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
     0.6147740050433533,
     0.6147740050433538
    ]
   },
   "endBinding": {
    "elementId": "shared_pms",
    "mode": "orbit",
    "fixedPoint": [
     0.7861276802876616,
     0.7861276802876612
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "ao",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "e556624c",
   "type": "text",
   "x": 1244.451158885021,
   "y": 789.0992820208909,
   "width": 92.25985717773438,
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
   "seed": 1079815405,
   "version": 4,
   "versionNonce": 757383841,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627381,
   "link": null,
   "locked": false,
   "text": "Reads partner-\nsquad rooms\n[Kafka]",
   "originalText": "Reads partner-\nsquad rooms\n[Kafka]",
   "fontSize": 14,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_cp_pms",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Reads partner-\nsquad rooms\n[Kafka]",
   "hasTextLink": false,
   "index": "ap",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_partner_pms",
   "type": "arrow",
   "x": 1190.8128095271866,
   "y": 1103.9737236430085,
   "width": 233.01674599080093,
   "height": 0.35593930300160537,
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
   "seed": 491995980,
   "version": 263,
   "versionNonce": 377942048,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "684f5e0e"
    }
   ],
   "updated": 1795599131986,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -233.01674599080093,
     0.35593930300160537
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "partner_squad",
    "mode": "orbit",
    "fixedPoint": [
     0.2622518918464992,
     0.7377481081534999
    ]
   },
   "endBinding": {
    "elementId": "shared_pms",
    "mode": "orbit",
    "fixedPoint": [
     0.7377433566433511,
     0.7377433566433518
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "aq",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "684f5e0e",
   "type": "text",
   "x": 997.2555550010243,
   "y": 1088.0516932945095,
   "width": 154.09776306152344,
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
   "seed": 1461042544,
   "version": 4,
   "versionNonce": 1200998017,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795462627381,
   "link": null,
   "locked": false,
   "text": "Shares partner rooms and\nbookings [Kafka]",
   "originalText": "Shares partner rooms and bookings [Kafka]",
   "fontSize": 14,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_partner_pms",
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Shares partner rooms and bookings [Kafka]",
   "hasTextLink": false,
   "index": "ar",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "ec95d4cb",
   "type": "text",
   "x": 1705.2515446018733,
   "y": 478.91151386306376,
   "width": 66.85794067382812,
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
   "seed": 1260573449,
   "version": 62,
   "versionNonce": 1447206383,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "text": "Legend",
   "originalText": "Legend",
   "fontSize": 22,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Legend",
   "hasTextLink": false,
   "index": "as",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "legend-box0",
   "type": "rectangle",
   "x": 1705.2515446018733,
   "y": 522.9115138630638,
   "width": 64,
   "height": 36,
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
   "seed": 679282379,
   "version": 60,
   "versionNonce": 926353423,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "index": "at",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "076c5797",
   "type": "text",
   "x": 1785.2515446018733,
   "y": 530.9115138630638,
   "width": 47.135955810546875,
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
   "seed": 13938522,
   "version": 62,
   "versionNonce": 1851338287,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "text": "Person",
   "originalText": "Person",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Person",
   "hasTextLink": false,
   "index": "au",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "legend-box1",
   "type": "rectangle",
   "x": 1705.2515446018733,
   "y": 574.9115138630638,
   "width": 64,
   "height": 36,
   "angle": 0,
   "strokeColor": "#0B4884",
   "backgroundColor": "#1168BD",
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
   "seed": 767303989,
   "version": 60,
   "versionNonce": 1720815695,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "index": "av",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "c968d7ac",
   "type": "text",
   "x": 1785.2515446018733,
   "y": 582.9115138630638,
   "width": 187.7758026123047,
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
   "seed": 1281810601,
   "version": 62,
   "versionNonce": 431533679,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "text": "Software System (in scope)",
   "originalText": "Software System (in scope)",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Software System (in scope)",
   "hasTextLink": false,
   "index": "aw",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "legend-box2",
   "type": "rectangle",
   "x": 1705.2515446018733,
   "y": 626.9115138630638,
   "width": 64,
   "height": 36,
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
   "seed": 656439678,
   "version": 60,
   "versionNonce": 848758927,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "index": "ax",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "cec4fd17",
   "type": "text",
   "x": 1785.2515446018733,
   "y": 634.9115138630638,
   "width": 242.23973083496094,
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
   "seed": 693847830,
   "version": 62,
   "versionNonce": 1860509359,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "text": "External / partner software system",
   "originalText": "External / partner software system",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "External / partner software system",
   "hasTextLink": false,
   "index": "ay",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "legend-bnd",
   "type": "rectangle",
   "x": 1705.2515446018733,
   "y": 678.9115138630638,
   "width": 64,
   "height": 36,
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
   "seed": 1392239676,
   "version": 60,
   "versionNonce": 1095463119,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "index": "az",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "0d733255",
   "type": "text",
   "x": 1785.2515446018733,
   "y": 686.9115138630638,
   "width": 177.45584106445312,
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
   "seed": 83651971,
   "version": 62,
   "versionNonce": 862093039,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "text": "Boundary (dashed frame)",
   "originalText": "Boundary (dashed frame)",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Boundary (dashed frame)",
   "hasTextLink": false,
   "index": "b00",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "legend-solid",
   "type": "arrow",
   "x": 1705.2515446018733,
   "y": 744.9115138630638,
   "width": 64,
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
   "seed": 1558990518,
   "version": 60,
   "versionNonce": 129157391,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     64,
     0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": null,
   "endBinding": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "index": "b01",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "fa2ee9fe",
   "type": "text",
   "x": 1785.2515446018733,
   "y": 734.9115138630638,
   "width": 354.6876220703125,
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
   "seed": 1028439864,
   "version": 62,
   "versionNonce": 464834351,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "text": "Synchronous call (HTTPS, REST, JDBC, Redis, SMTP)",
   "originalText": "Synchronous call (HTTPS, REST, JDBC, Redis, SMTP)",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Synchronous call (HTTPS, REST, JDBC, Redis, SMTP)",
   "hasTextLink": false,
   "index": "b02",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "legend-dashed",
   "type": "arrow",
   "x": 1705.2515446018733,
   "y": 786.9115138630638,
   "width": 64,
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
   "seed": 1034535594,
   "version": 60,
   "versionNonce": 164696399,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     64,
     0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": null,
   "endBinding": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "index": "b03",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "ed0c2606",
   "type": "text",
   "x": 1785.2515446018733,
   "y": 776.9115138630638,
   "width": 216.81581115722656,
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
   "seed": 367878762,
   "version": 62,
   "versionNonce": 190844783,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "text": "Asynchronous message (Kafka)",
   "originalText": "Asynchronous message (Kafka)",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Asynchronous message (Kafka)",
   "hasTextLink": false,
   "index": "b04",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "6cd8ca8a",
   "type": "text",
   "x": 1705.2515446018733,
   "y": 820.9115138630638,
   "width": 313.649658203125,
   "height": 69,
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
   "seed": 297265481,
   "version": 62,
   "versionNonce": 447367567,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "text": "Stacked boxes = number of running instances\n(not used at Context level: no containers)\nBoundaries group ecosystems, not containers\n* Proposed, pending confirmation - see D02 note",
   "originalText": "Stacked boxes = number of running instances\n(not used at Context level: no containers)\nBoundaries group ecosystems, not containers\n* Proposed, pending confirmation - see D02 note",
   "fontSize": 15,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "rawText": "Stacked boxes = number of running instances\n(not used at Context level: no containers)\nBoundaries group ecosystems, not containers\n* Proposed, pending confirmation - see D02 note",
   "hasTextLink": false,
   "index": "b05",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "legend-frame",
   "type": "rectangle",
   "x": 1683.2515446018733,
   "y": 456.91151386306376,
   "width": 500,
   "height": 464,
   "angle": 0,
   "strokeColor": "#444444",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 551437150,
   "version": 60,
   "versionNonce": 1424506799,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795463086697,
   "link": null,
   "locked": false,
   "index": "b06",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "object_storage",
   "type": "rectangle",
   "x": -80,
   "y": 1070,
   "width": 320,
   "height": 150,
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
   "seed": 1390851129,
   "version": 2,
   "versionNonce": 1153401312,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "fb86c1cd"
    },
    {
     "type": "arrow",
     "id": "r_pp_r2"
    }
   ],
   "updated": 1795599131894,
   "link": null,
   "locked": false,
   "customData": {
    "legacyTextWrap": true
   },
   "index": "b07",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "fb86c1cd",
   "type": "text",
   "x": -37.39453125,
   "y": 1105,
   "width": 234.7890625,
   "height": 80,
   "angle": 0,
   "strokeColor": "#ffffff",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1695753999,
   "version": 2,
   "versionNonce": 173673504,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795599131894,
   "link": null,
   "locked": false,
   "text": "Cloudflare R2*\n[External System: S3-compatible\nobject storage]\nRoom images and provider logos",
   "originalText": "Cloudflare R2*\n[External System: S3-compatible\nobject storage]\nRoom images and provider logos",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "object_storage",
   "lineHeight": 1.25,
   "autoResize": true,
   "rawText": "Cloudflare R2*\n[External System: S3-compatible\nobject storage]\nRoom images and provider logos",
   "hasTextLink": false,
   "index": "b08",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_pp_r2",
   "type": "arrow",
   "x": 477.9688548535624,
   "y": 735.8774106362795,
   "width": 231.9688548535624,
   "height": 409.1302665568679,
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
   "seed": 311111476,
   "version": 3,
   "versionNonce": 799700000,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "bf3b86ba"
    }
   ],
   "updated": 1795599131981,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -57.96885485356239,
     409.1225893637205
    ],
    [
     -231.9688548535624,
     409.1302665568679
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "mode": "orbit",
    "elementId": "provider_portal",
    "fixedPoint": [
     0.08720777515105106,
     0.9127922248489496
    ]
   },
   "endBinding": {
    "mode": "orbit",
    "elementId": "object_storage",
    "fixedPoint": [
     0.5001,
     0.5001
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "b09",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "bf3b86ba",
   "type": "text",
   "x": 363.5830078125,
   "y": 1118.75,
   "width": 112.833984375,
   "height": 52.5,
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
   "seed": 1570621945,
   "version": 2,
   "versionNonce": 662931488,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795599131894,
   "link": null,
   "locked": false,
   "text": "Stores and serves\nimages [S3\nAPI/HTTPS]",
   "originalText": "Stores and serves\nimages [S3\nAPI/HTTPS]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_pp_r2",
   "lineHeight": 1.25,
   "autoResize": true,
   "rawText": "Stores and serves\nimages [S3\nAPI/HTTPS]",
   "hasTextLink": false,
   "index": "b0A",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_provider_paypal",
   "type": "arrow",
   "x": 431.9856850123998,
   "y": 329.0177291750714,
   "width": 631.9856850123998,
   "height": 595.98919146257,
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
   "seed": 922121677,
   "version": 3,
   "versionNonce": 1743681568,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "930dd6a0"
    }
   ],
   "updated": 1795599131977,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -631.9856850123998,
     0.0002272367336786374
    ],
    [
     -631.9856850123998,
     595.9822708249287
    ],
    [
     -517.9856850123998,
     595.98919146257
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "mode": "orbit",
    "elementId": "accommodation_provider",
    "fixedPoint": [
     0.15,
     0.85
    ]
   },
   "endBinding": {
    "mode": "orbit",
    "elementId": "payment_gateway",
    "fixedPoint": [
     0.5001,
     0.5001
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "b0B",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "930dd6a0",
   "type": "text",
   "x": -246.68603515625,
   "y": 600.7589782059025,
   "width": 93.3720703125,
   "height": 52.5,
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
   "seed": 369140571,
   "version": 2,
   "versionNonce": 1511883808,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795599131894,
   "link": null,
   "locked": false,
   "text": "Approves PMS\nfee payment\n[HTTPS]",
   "originalText": "Approves PMS\nfee payment\n[HTTPS]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_provider_paypal",
   "lineHeight": 1.25,
   "autoResize": true,
   "rawText": "Approves PMS\nfee payment\n[HTTPS]",
   "hasTextLink": false,
   "index": "b0C",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_pms_partner",
   "type": "arrow",
   "x": 957.7960635363855,
   "y": 1022.5905002658059,
   "width": 233.01674599080104,
   "height": 0.4940695819901748,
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
   "seed": 1796035740,
   "version": 3,
   "versionNonce": 1685318688,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "b8477f9e"
    }
   ],
   "updated": 1795599131986,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     233.01674599080104,
     -0.4940695819901748
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "mode": "orbit",
    "elementId": "shared_pms",
    "fixedPoint": [
     0.7427475780124806,
     0.25725242198751763
    ]
   },
   "endBinding": {
    "mode": "orbit",
    "elementId": "partner_squad",
    "fixedPoint": [
     0.2557958286121239,
     0.25579582861212335
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "index": "b0D",
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "b8477f9e",
   "type": "text",
   "x": 1012.439202156786,
   "y": 1012.2349200932276,
   "width": 123.73046875,
   "height": 35,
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
   "seed": 1033639717,
   "version": 2,
   "versionNonce": 538443808,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795599131894,
   "link": null,
   "locked": false,
   "text": "Provides PP shared\nrooms [Kafka]",
   "originalText": "Provides PP shared\nrooms [Kafka]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_pms_partner",
   "lineHeight": 1.25,
   "autoResize": true,
   "rawText": "Provides PP shared\nrooms [Kafka]",
   "hasTextLink": false,
   "index": "b0E",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  }
 ],
 "appState": {
  "theme": "light",
  "viewBackgroundColor": "#ffffff",
  "currentItemStrokeColor": "#1e1e1e",
  "currentItemBackgroundColor": "transparent",
  "currentItemFillStyle": "solid",
  "currentItemStickynoteStrokeColor": "#1e1e1e",
  "currentItemStrokeWidthKey": "medium",
  "currentItemStrokeVariability": "constant",
  "currentItemStrokeStyle": "solid",
  "currentItemRoughness": 1,
  "currentItemOpacity": 100,
  "currentItemFontFamily": 5,
  "currentItemFontSize": 20,
  "currentItemTextAlign": "left",
  "currentItemStartArrowhead": null,
  "currentItemEndArrowhead": "arrow",
  "currentItemArrowType": "round",
  "currentItemFrameRole": null,
  "scrollX": -135.8694020112661,
  "scrollY": 66.21698764161815,
  "zoom": {
   "value": 0.57441
  },
  "currentItemRoundness": "round",
  "gridSize": null,
  "gridStep": 5,
  "gridModeEnabled": false,
  "gridColor": {
   "Bold": "rgba(179, 179, 179, 0.5)",
   "Regular": "rgba(204, 204, 204, 0.5)"
  },
  "colorTopPicks": {
   "elementStroke": null,
   "elementBackground": null,
   "bucketFill": null,
   "stickyNoteStroke": null,
   "stickyNoteBackground": null
  },
  "fontTopPicks": null,
  "currentStrokeOptions": null,
  "frameRendering": {
   "enabled": true,
   "clip": true,
   "name": true,
   "outline": true,
   "markerName": true,
   "markerEnabled": true
  },
  "objectsSnapModeEnabled": false,
  "activeTool": {
   "type": "selection",
   "customType": null,
   "locked": false,
   "fromSelection": false,
   "lastActiveTool": null
  },
  "disableContextMenu": false,
  "bindingPreference": "enabled",
  "isMidpointSnappingEnabled": true,
  "boxSelectionMode": "contain",
  "inputDevice": "auto",
  "showHints": true
 },
 "files": {}
}
```
%%
