---

excalidraw-plugin: parsed
excalidraw-autoexport: svg
tags: [c4, excalidraw, context, pps]
aliases: [Provider Portal System Context, C4 L1 Provider Portal]

---
==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'. For more info check in plugin settings under 'Saving'


# Excalidraw Data

## Text Elements
[System Context Diagram] Provider Portal - RoomScanner Squad 9 ^3c6de1b7

Team 17 (Provider Portal) - Updated 2026-11-24 - Draft v0.2 for team review (PLAN-M1-02 D02) ^556858cc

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

Search, quote, book, cancel requests [Kafka] ^4dca4e42

Gets cities and booking status [REST/HTTPS] ^5184555f

Outcomes, rating requests, event notices [Kafka] ^3167c92b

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

Shares rooms and
bookings [Kafka] ^684f5e0e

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

%%
## Drawing
```json
{
 "type": "excalidraw",
 "version": 2,
 "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
 "elements": [
  {
   "id": "3c6de1b7",
   "type": "text",
   "x": -120,
   "y": -150,
   "width": 1190.3999999999999,
   "height": 40.0,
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
   "version": 1,
   "versionNonce": 107420370,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "[System Context Diagram] Provider Portal - RoomScanner Squad 9",
   "originalText": "[System Context Diagram] Provider Portal - RoomScanner Squad 9",
   "fontSize": 32,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "556858cc",
   "type": "text",
   "x": -120,
   "y": -100,
   "width": 993.5999999999999,
   "height": 22.5,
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
   "version": 1,
   "versionNonce": 1051802513,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Team 17 (Provider Portal) - Updated 2026-11-24 - Draft v0.2 for team review (PLAN-M1-02 D02)",
   "originalText": "Team 17 (Provider Portal) - Updated 2026-11-24 - Draft v0.2 for team review (PLAN-M1-02 D02)",
   "fontSize": 18,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "squad_boundary",
   "type": "rectangle",
   "x": 400,
   "y": 470,
   "width": 1400,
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
   "version": 1,
   "versionNonce": 599310826,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "99967a8b",
   "type": "text",
   "x": 416,
   "y": 826,
   "width": 540.0,
   "height": 22.5,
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
   "version": 1,
   "versionNonce": 373399427,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "RoomScanner Squad 9 [Ecosystem: Team 17 + Team 18]",
   "originalText": "RoomScanner Squad 9 [Ecosystem: Team 17 + Team 18]",
   "fontSize": 18,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "third_party_boundary",
   "type": "rectangle",
   "x": -120,
   "y": 300,
   "width": 400,
   "height": 800,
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
   "version": 1,
   "versionNonce": 136505588,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "c72d1b31",
   "type": "text",
   "x": -104,
   "y": 1066,
   "width": 334.8,
   "height": 22.5,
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
   "version": 1,
   "versionNonce": 402418011,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Third-party services [External]",
   "originalText": "Third-party services [External]",
   "fontSize": 18,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "pms_network_boundary",
   "type": "rectangle",
   "x": 640,
   "y": 1040,
   "width": 1160,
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
   "version": 1,
   "versionNonce": 999270937,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "e5e9e06b",
   "type": "text",
   "x": 656,
   "y": 1336,
   "width": 496.79999999999995,
   "height": 22.5,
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
   "version": 1,
   "versionNonce": 854001194,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Cross-squad PMS network [Shared by two squads]",
   "originalText": "Cross-squad PMS network [Shared by two squads]",
   "fontSize": 18,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "accommodation_provider-head",
   "type": "ellipse",
   "x": 585.0,
   "y": 20,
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
   "version": 1,
   "versionNonce": 946785249,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "accommodation_provider",
   "type": "rectangle",
   "x": 470,
   "y": 82,
   "width": 300,
   "height": 110.0,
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
   "version": 1,
   "versionNonce": 1194819985,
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
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "95f2d30a",
   "type": "text",
   "x": 495.2,
   "y": 97.0,
   "width": 249.6,
   "height": 80.0,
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
   "version": 1,
   "versionNonce": 685731525,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Accommodation Provider\n[Person]\nOne provider account, also\nused by the receptionist",
   "originalText": "Accommodation Provider\n[Person]\nOne provider account, also\nused by the receptionist",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "accommodation_provider",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "guest-head",
   "type": "ellipse",
   "x": 1495.0,
   "y": 20,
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
   "version": 1,
   "versionNonce": 1461364855,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "guest",
   "type": "rectangle",
   "x": 1380,
   "y": 82,
   "width": 300,
   "height": 110.0,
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
   "version": 1,
   "versionNonce": 667779377,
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
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "7c8fbde4",
   "type": "text",
   "x": 1390.8,
   "y": 97.0,
   "width": 278.4,
   "height": 80.0,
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
   "version": 1,
   "versionNonce": 1445662586,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Guest\n[Person]\nSearches, books, pays for and\nreviews accommodation",
   "originalText": "Guest\n[Person]\nSearches, books, pays for and\nreviews accommodation",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "guest",
   "lineHeight": 1.25,
   "autoResize": true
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
   "version": 1,
   "versionNonce": 398340370,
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
     "type": "arrow",
     "id": "r_pp_pms"
    },
    {
     "type": "arrow",
     "id": "r_pms_pp"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "d2ba5427",
   "type": "text",
   "x": 466.8,
   "y": 565.0,
   "width": 326.4,
   "height": 120.0,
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
   "version": 1,
   "versionNonce": 415393688,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Provider Portal\n[Software System]\nManages branches, rooms, bookings,\ndiscounts and PMS subscription\nFrontend: React SPA. Backend:\nSpring Boot microservices",
   "originalText": "Provider Portal\n[Software System]\nManages branches, rooms, bookings,\ndiscounts and PMS subscription\nFrontend: React SPA. Backend:\nSpring Boot microservices",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "provider_portal",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "customer_portal",
   "type": "rectangle",
   "x": 1380,
   "y": 520,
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
   "version": 1,
   "versionNonce": 1477278578,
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
     "type": "arrow",
     "id": "r_cp_pms"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "79b4ee49",
   "type": "text",
   "x": 1401.2,
   "y": 575.0,
   "width": 297.59999999999997,
   "height": 100.0,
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
   "version": 1,
   "versionNonce": 186618212,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Customer Portal\n[Software System: partner, Team\n18]\nGuest search, booking, payment,\nreviews and events",
   "originalText": "Customer Portal\n[Software System: partner, Team\n18]\nGuest search, booking, payment,\nreviews and events",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "customer_portal",
   "lineHeight": 1.25,
   "autoResize": true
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
   "version": 1,
   "versionNonce": 536124281,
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
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "5377cde8",
   "type": "text",
   "x": -49.599999999999994,
   "y": 375.0,
   "width": 259.2,
   "height": 80.0,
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
   "version": 1,
   "versionNonce": 338444265,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Email Service\n[External System: SMTP]\nDelivers account activation\nemails",
   "originalText": "Email Service\n[External System: SMTP]\nDelivers account activation\nemails",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "email_service",
   "lineHeight": 1.25,
   "autoResize": true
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
   "version": 1,
   "versionNonce": 1553210609,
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
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "ddcb32b8",
   "type": "text",
   "x": -54.400000000000006,
   "y": 625.0,
   "width": 268.8,
   "height": 80.0,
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
   "version": 1,
   "versionNonce": 298737107,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Google Identity*\n[External System: SSO, OIDC]\nProvider sign-up and sign-in\nwith Google",
   "originalText": "Google Identity*\n[External System: SSO, OIDC]\nProvider sign-up and sign-in\nwith Google",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "google_identity",
   "lineHeight": 1.25,
   "autoResize": true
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
   "version": 1,
   "versionNonce": 978815631,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "79fdc301"
    },
    {
     "type": "arrow",
     "id": "r_pp_paypal"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "79fdc301",
   "type": "text",
   "x": -68.79999999999998,
   "y": 875.0,
   "width": 297.59999999999997,
   "height": 100.0,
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
   "version": 1,
   "versionNonce": 342703922,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "PayPal Sandbox*\n[External System: payment\ngateway]\nShared platform account: escrow\nrelease, refund, PMS fee",
   "originalText": "PayPal Sandbox*\n[External System: payment\ngateway]\nShared platform account: escrow\nrelease, refund, PMS fee",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "payment_gateway",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "shared_pms",
   "type": "rectangle",
   "x": 700,
   "y": 1100,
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
   "version": 1,
   "versionNonce": 433797841,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "8006cee9"
    },
    {
     "type": "arrow",
     "id": "r_pp_pms"
    },
    {
     "type": "arrow",
     "id": "r_pms_pp"
    },
    {
     "type": "arrow",
     "id": "r_cp_pms"
    },
    {
     "type": "arrow",
     "id": "r_partner_pms"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "8006cee9",
   "type": "text",
   "x": 721.6,
   "y": 1135.0,
   "width": 316.8,
   "height": 100.0,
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
   "version": 1,
   "versionNonce": 1193887546,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Shared PMS\n[Software System: shared, Machine\n5]\nStores rooms shared across\nRoomScanner ecosystems",
   "originalText": "Shared PMS\n[Software System: shared, Machine\n5]\nStores rooms shared across\nRoomScanner ecosystems",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "shared_pms",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "partner_squad",
   "type": "rectangle",
   "x": 1380,
   "y": 1100,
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
   "version": 1,
   "versionNonce": 1566942274,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "5ee45227"
    },
    {
     "type": "arrow",
     "id": "r_partner_pms"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "5ee45227",
   "type": "text",
   "x": 1392.0,
   "y": 1145.0,
   "width": 336.0,
   "height": 80.0,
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
   "version": 1,
   "versionNonce": 1589915145,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Partner Squad RoomScanner\n[Software System: other sub-region]\nCustomer and Provider Portals of\nthe partner squad",
   "originalText": "Partner Squad RoomScanner\n[Software System: other sub-region]\nCustomer and Provider Portals of\nthe partner squad",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "partner_squad",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r_provider_pp",
   "type": "arrow",
   "x": 620.0,
   "y": 192.0,
   "width": 26.0,
   "height": 328.0,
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
   "version": 1,
   "versionNonce": 899825839,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "8c79df15"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     -26.0,
     328.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "accommodation_provider",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "provider_portal",
    "focus": 0,
    "gap": 4
   }
  },
  {
   "id": "8c79df15",
   "type": "text",
   "x": 514.6,
   "y": 338.5,
   "width": 184.79999999999998,
   "height": 35.0,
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
   "version": 1,
   "versionNonce": 306671448,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Manages account, rooms\nand bookings [HTTPS]",
   "originalText": "Manages account, rooms\nand bookings [HTTPS]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_provider_pp",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r_guest_cp",
   "type": "arrow",
   "x": 1530.0,
   "y": 192.0,
   "width": 3.0,
   "height": 328.0,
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
   "version": 1,
   "versionNonce": 1051454924,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "f4633021"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     3.0,
     328.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "guest",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "customer_portal",
    "focus": 0,
    "gap": 4
   }
  },
  {
   "id": "f4633021",
   "type": "text",
   "x": 1443.3,
   "y": 338.5,
   "width": 176.4,
   "height": 35.0,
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
   "version": 1,
   "versionNonce": 1985392499,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Searches, books, pays\nand reviews [HTTPS]",
   "originalText": "Searches, books, pays\nand reviews [HTTPS]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_guest_cp",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r_cp_pp_kafka",
   "type": "arrow",
   "x": 1380,
   "y": 562.0,
   "width": 570,
   "height": 0.0,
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
   "version": 1,
   "versionNonce": 1159417076,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "4dca4e42"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0.0
    ],
    [
     -570,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "customer_portal",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "provider_portal",
    "focus": 0,
    "gap": 4
   }
  },
  {
   "id": "4dca4e42",
   "type": "text",
   "x": 910.2,
   "y": 553.25,
   "width": 369.59999999999997,
   "height": 17.5,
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
   "version": 1,
   "versionNonce": 1392783744,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Search, quote, book, cancel requests [Kafka]",
   "originalText": "Search, quote, book, cancel requests [Kafka]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_cp_pp_kafka",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r_cp_pp_rest",
   "type": "arrow",
   "x": 1380,
   "y": 625.0,
   "width": 570,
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
   "seed": 240251662,
   "version": 1,
   "versionNonce": 983753978,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "5184555f"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0.0
    ],
    [
     -570,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "customer_portal",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "provider_portal",
    "focus": 0,
    "gap": 4
   }
  },
  {
   "id": "5184555f",
   "type": "text",
   "x": 914.4,
   "y": 616.25,
   "width": 361.2,
   "height": 17.5,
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
   "version": 1,
   "versionNonce": 1354860541,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Gets cities and booking status [REST/HTTPS]",
   "originalText": "Gets cities and booking status [REST/HTTPS]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_cp_pp_rest",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r_pp_cp",
   "type": "arrow",
   "x": 810,
   "y": 688.0,
   "width": 570,
   "height": 0.0,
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
   "version": 1,
   "versionNonce": 1149938335,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "3167c92b"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0.0
    ],
    [
     570,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "provider_portal",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "customer_portal",
    "focus": 0,
    "gap": 4
   }
  },
  {
   "id": "3167c92b",
   "type": "text",
   "x": 893.4,
   "y": 679.25,
   "width": 403.2,
   "height": 17.5,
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
   "version": 1,
   "versionNonce": 906164397,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Outcomes, rating requests, event notices [Kafka]",
   "originalText": "Outcomes, rating requests, event notices [Kafka]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_pp_cp",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r_pp_email",
   "type": "arrow",
   "x": 450,
   "y": 545.2,
   "width": 210,
   "height": 115.20000000000005,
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
   "version": 1,
   "versionNonce": 913224048,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "419841ee"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0.0
    ],
    [
     -210,
     -115.20000000000005
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "provider_portal",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "email_service",
    "focus": 0,
    "gap": 4
   }
  },
  {
   "id": "419841ee",
   "type": "text",
   "x": 294.6,
   "y": 461.35,
   "width": 100.8,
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
   "seed": 2144181938,
   "version": 1,
   "versionNonce": 1699226065,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Sends\nactivation\nemail [SMTP]",
   "originalText": "Sends\nactivation\nemail [SMTP]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_pp_email",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r_email_provider",
   "type": "arrow",
   "x": 112.0,
   "y": 340,
   "width": 358.0,
   "height": 197.5,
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
   "version": 1,
   "versionNonce": 613628804,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "2a522c43"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     358.0,
     -197.5
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "email_service",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "accommodation_provider",
    "focus": 0,
    "gap": 4
   }
  },
  {
   "id": "2a522c43",
   "type": "text",
   "x": 228.0,
   "y": 215.0,
   "width": 126.0,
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
   "seed": 1137651679,
   "version": 1,
   "versionNonce": 599707678,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Delivers\nactivation link\n[Email]",
   "originalText": "Delivers\nactivation link\n[Email]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_email_provider",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r_pp_sso",
   "type": "arrow",
   "x": 450,
   "y": 625.0,
   "width": 210,
   "height": 32.5,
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
   "version": 1,
   "versionNonce": 1128466621,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "de6290b1"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0.0
    ],
    [
     -210,
     32.5
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "provider_portal",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "google_identity",
    "focus": 0,
    "gap": 4
   }
  },
  {
   "id": "de6290b1",
   "type": "text",
   "x": 290.4,
   "y": 615.0,
   "width": 109.2,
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
   "seed": 1840109256,
   "version": 1,
   "versionNonce": 1715412120,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Authenticates\nprovider\n[OIDC/HTTPS]",
   "originalText": "Authenticates\nprovider\n[OIDC/HTTPS]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_pp_sso",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r_pp_paypal",
   "type": "arrow",
   "x": 450,
   "y": 704.8,
   "width": 210,
   "height": 194.70000000000005,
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
   "version": 1,
   "versionNonce": 941975481,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "cdab9a0c"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0.0
    ],
    [
     -210,
     194.70000000000005
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "provider_portal",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "payment_gateway",
    "focus": 0,
    "gap": 4
   }
  },
  {
   "id": "cdab9a0c",
   "type": "text",
   "x": 282.0,
   "y": 767.15,
   "width": 126.0,
   "height": 70.0,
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
   "version": 1,
   "versionNonce": 2119634400,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Releases or\nrefunds escrow;\ncharges PMS fee\n[HTTPS]",
   "originalText": "Releases or\nrefunds escrow;\ncharges PMS fee\n[HTTPS]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_pp_paypal",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r_pp_pms",
   "type": "arrow",
   "x": 648.0,
   "y": 730,
   "width": 142.0,
   "height": 370,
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
   "version": 1,
   "versionNonce": 202363286,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "ed88bcf2"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     142.0,
     370
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "provider_portal",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "shared_pms",
    "focus": 0,
    "gap": 4
   }
  },
  {
   "id": "ed88bcf2",
   "type": "text",
   "x": 651.8,
   "y": 897.5,
   "width": 134.4,
   "height": 35.0,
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
   "version": 1,
   "versionNonce": 656448480,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Publishes shared\nrooms [Kafka]",
   "originalText": "Publishes shared\nrooms [Kafka]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_pp_pms",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r_pms_pp",
   "type": "arrow",
   "x": 970.0,
   "y": 1100,
   "width": 196.0,
   "height": 370,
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
   "version": 1,
   "versionNonce": 1813163241,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "d25f880e"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     -196.0,
     -370
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "shared_pms",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "provider_portal",
    "focus": 0,
    "gap": 4
   }
  },
  {
   "id": "d25f880e",
   "type": "text",
   "x": 800.6,
   "y": 897.5,
   "width": 142.79999999999998,
   "height": 35.0,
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
   "version": 1,
   "versionNonce": 1652563014,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Forwards partner\nbookings* [Kafka]",
   "originalText": "Forwards partner\nbookings* [Kafka]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_pms_pp",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r_cp_pms",
   "type": "arrow",
   "x": 1482.0,
   "y": 730,
   "width": 422.0,
   "height": 421.0,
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
   "version": 1,
   "versionNonce": 2010258947,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "e556624c"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     -422.0,
     421.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "customer_portal",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "shared_pms",
    "focus": 0,
    "gap": 4
   }
  },
  {
   "id": "e556624c",
   "type": "text",
   "x": 1212.2,
   "y": 914.25,
   "width": 117.6,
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
   "seed": 1079815405,
   "version": 1,
   "versionNonce": 49310609,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Reads partner-\nsquad rooms\n[Kafka]",
   "originalText": "Reads partner-\nsquad rooms\n[Kafka]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_cp_pms",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r_partner_pms",
   "type": "arrow",
   "x": 1380,
   "y": 1219.0,
   "width": 320,
   "height": 0.0,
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
   "version": 1,
   "versionNonce": 1146005449,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "684f5e0e"
    }
   ],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0.0
    ],
    [
     -320,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false,
   "startBinding": {
    "elementId": "partner_squad",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "shared_pms",
    "focus": 0,
    "gap": 4
   }
  },
  {
   "id": "684f5e0e",
   "type": "text",
   "x": 1152.8,
   "y": 1201.5,
   "width": 134.4,
   "height": 35.0,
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
   "version": 1,
   "versionNonce": 479112938,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Shares rooms and\nbookings [Kafka]",
   "originalText": "Shares rooms and\nbookings [Kafka]",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "r_partner_pms",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ec95d4cb",
   "type": "text",
   "x": 1960,
   "y": 520,
   "width": 79.2,
   "height": 27.5,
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
   "version": 1,
   "versionNonce": 1867302555,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Legend",
   "originalText": "Legend",
   "fontSize": 22,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "legend-box0",
   "type": "rectangle",
   "x": 1960,
   "y": 564,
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
   "version": 1,
   "versionNonce": 1948728484,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "076c5797",
   "type": "text",
   "x": 2040,
   "y": 572,
   "width": 57.599999999999994,
   "height": 20.0,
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
   "version": 1,
   "versionNonce": 1131247331,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Person",
   "originalText": "Person",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "legend-box1",
   "type": "rectangle",
   "x": 1960,
   "y": 616,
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
   "version": 1,
   "versionNonce": 457031005,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "c968d7ac",
   "type": "text",
   "x": 2040,
   "y": 624,
   "width": 249.6,
   "height": 20.0,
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
   "version": 1,
   "versionNonce": 854316682,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Software System (in scope)",
   "originalText": "Software System (in scope)",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "legend-box2",
   "type": "rectangle",
   "x": 1960,
   "y": 668,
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
   "version": 1,
   "versionNonce": 1605947757,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "cec4fd17",
   "type": "text",
   "x": 2040,
   "y": 676,
   "width": 326.4,
   "height": 20.0,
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
   "version": 1,
   "versionNonce": 2456274,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "External / partner software system",
   "originalText": "External / partner software system",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "legend-bnd",
   "type": "rectangle",
   "x": 1960,
   "y": 720,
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
   "version": 1,
   "versionNonce": 2098545542,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  },
  {
   "id": "0d733255",
   "type": "text",
   "x": 2040,
   "y": 728,
   "width": 220.79999999999998,
   "height": 20.0,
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
   "version": 1,
   "versionNonce": 480468220,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Boundary (dashed frame)",
   "originalText": "Boundary (dashed frame)",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "legend-solid",
   "type": "arrow",
   "x": 1960,
   "y": 786,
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
   "version": 1,
   "versionNonce": 1320763136,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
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
   "elbowed": false
  },
  {
   "id": "fa2ee9fe",
   "type": "text",
   "x": 2040,
   "y": 776,
   "width": 470.4,
   "height": 20.0,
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
   "version": 1,
   "versionNonce": 248786715,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Synchronous call (HTTPS, REST, JDBC, Redis, SMTP)",
   "originalText": "Synchronous call (HTTPS, REST, JDBC, Redis, SMTP)",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "legend-dashed",
   "type": "arrow",
   "x": 1960,
   "y": 828,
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
   "version": 1,
   "versionNonce": 338258952,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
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
   "elbowed": false
  },
  {
   "id": "ed0c2606",
   "type": "text",
   "x": 2040,
   "y": 818,
   "width": 268.8,
   "height": 20.0,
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
   "version": 1,
   "versionNonce": 2087313122,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Asynchronous message (Kafka)",
   "originalText": "Asynchronous message (Kafka)",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "6cd8ca8a",
   "type": "text",
   "x": 1960,
   "y": 862,
   "width": 423.0,
   "height": 75.0,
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
   "version": 1,
   "versionNonce": 540137297,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false,
   "text": "Stacked boxes = number of running instances\n(not used at Context level: no containers)\nBoundaries group ecosystems, not containers\n* Proposed, pending confirmation - see D02 note",
   "originalText": "Stacked boxes = number of running instances\n(not used at Context level: no containers)\nBoundaries group ecosystems, not containers\n* Proposed, pending confirmation - see D02 note",
   "fontSize": 15,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "legend-frame",
   "type": "rectangle",
   "x": 1938,
   "y": 498,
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
   "version": 1,
   "versionNonce": 2041322271,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764000000000,
   "link": null,
   "locked": false
  }
 ],
 "appState": {
  "gridSize": null,
  "viewBackgroundColor": "#ffffff"
 },
 "files": {}
}
```
%%