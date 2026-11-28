---

excalidraw-plugin: parsed
excalidraw-autoexport: svg
tags: [c4, excalidraw, component, frontend, booking, pps]
aliases: [Booking Components Component Diagram, D12 FE Component]

---
==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'. For more info check in plugin settings under 'Saving'


# Excalidraw Data

## Text Elements
[Component Diagram] Booking Components ^e14bd7ca

Provider Portal, Team 17. Updated 2026-11-28 - v1, approved by the team (PQ-59).
Frontend component diagram 1 of 2 (ARCH-D03): the business component. Its headless component is diagram 2. ^afb09a18

Provider Portal [Software System] ^d1297ade

Provider Web App [Frontend subsystem] ^555bc695

Booking Components [Container: React] ^2e81d3f9

Page
[Container: React]
Booking list page and booking detail page ^34c851e0

UI [Component Group] ^7b3826f3

Booking Row
[Component: React]
Row template: guest, stay,
status and funds badges ^d930f836

Booking Workflow
[Component: React]
Four lists; newest pending
first; archive action ^41a207a6

Booking Detail
[Component: React]
Stay, guests, price and
funds status ^4a98adcf

Decision Panel
[Component: React]
Approve, cancel with reason,
retry funds ^a87de068

Hook [Component Group] ^6e314f74

useBookingWorkflow
[Component: React hook]
Filter, page loader, archive
and restore ^fddecdac

useBookingDetail
[Component: React hook]
Loads one booking, reloads
after a decision ^a820a9a3

useBookingDecision
[Component: React hook]
Runs an action, rechecks an
unknown outcome ^1c4f6bd9

Booking API
[Component: TypeScript service]
Lists, reads, approves, cancels, archives and retries funds over REST ^f18cbb28

Booking Mapper
[Component: TypeScript]
DTO to view model and
allowed actions ^d9db3916

Headless Components
[Container: React hooks]
Table behaviour; no service,
no business terms ^b6bea193

Utility
[Container: TypeScript]
Validation, money, dates,
branch time zone ^64f10998

Reusable Components
[Container: React, CSS]
Styled buttons, fields,
tables, dialogs ^1e68a054

State Management
[Container: Redux Toolkit]
Session, cities, notices;
in memory only ^3e141ca6

HttpUtil
[Container: Axios]
REST helper class: token
header, errors, safe retry ^08f671dc

API Gateway
[Container: Spring Cloud
Gateway]
Single REST entry of the
backend ^886a3149

Booking Service x 2
[Container: Spring Boot]
Reservations, approval,
escrow ^de0fbd1c

Renders list
[props] ^461a27d9

Renders detail
[props] ^7b1b5e18

Supplies as
template
[props] ^792b5d25

Renders
[props] ^4784cf2b

Workflow passes loader,
actions, template [props] ^b106ff54

Renders rows through
passed template [callback] ^5f89621a

Uses buttons, fields,
dialogs, badges [props] ^06f4c5cb

User filters, pages,
archives [hook call] ^5de579f9

Opens a booking
[hook call] ^09014e90

Confirms a decision
[hook call] ^e4136eb0

Validates reason, formats money and dates
[import] ^b5a4c9fa

Reads session and cities,
posts notices [selector,
dispatch] ^73596e53

Lists, archives, restores
[function call] ^1928aad8

Reads one booking
[function call] ^adf849c5

Approves, cancels,
retries, rechecks
[function call] ^a9690bb0

Converts DTO
[function call] ^ce4a7257

Sends REST requests
[function call] ^9cacef9e

Calls /api/v1/bookings
with JWE [REST/HTTPS,
JSON] ^1917c678

Routes /bookings to a
healthy instance [REST] ^81cd8f63

Rules shown here (approved, PQ-59)
B1  UI never calls the service or the gateway.
B2  Hooks own the behaviour; the service owns REST.
B3  The backend returns the allowed actions, so the
     screen does not copy the booking rules.
B4  An unknown outcome is read again, never sent again.
B5  Archive hides a booking from the active lists. It
     is not a cancellation.
B6  Table behaviour comes from the headless table; the
     loader, the actions and the row come from here.
B7  The booking REST API is confirmed by D10.

Other containers are shown as black boxes
(ARCH-D04). Stacked boxes = running instances. ^f0286372

Legend ^8019907e

Component ^346be28a

Container, internals not shown ^1f1c8daf

Boundary or group (dashed frame) ^1da66657

Call, render or props ^ccdc2cb6

Callback through a passed template ^973cda29

Text in [brackets] on an arrow is the channel.
Arrow points from caller to callee.
Arrow on a group = every component in it. ^06aa2b88

%%
## Drawing
```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
  "elements": [
    {
      "id": "e14bd7ca",
      "type": "text",
      "x": -120,
      "y": -330,
      "width": 1114.88,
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
      "text": "[Component Diagram] Booking Components",
      "originalText": "[Component Diagram] Booking Components",
      "rawText": "[Component Diagram] Booking Components",
      "fontSize": 32,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "afb09a18",
      "type": "text",
      "x": -120,
      "y": -282,
      "width": 992.1600000000001,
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
      "text": "Provider Portal, Team 17. Updated 2026-11-28 - v1, approved by the team (PQ-59).\nFrontend component diagram 1 of 2 (ARCH-D03): the business component. Its headless component is diagram 2.",
      "originalText": "Provider Portal, Team 17. Updated 2026-11-28 - v1, approved by the team (PQ-59).\nFrontend component diagram 1 of 2 (ARCH-D03): the business component. Its headless component is diagram 2.",
      "rawText": "Provider Portal, Team 17. Updated 2026-11-28 - v1, approved by the team (PQ-59).\nFrontend component diagram 1 of 2 (ARCH-D03): the business component. Its headless component is diagram 2.",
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
      "x": -170,
      "y": -150,
      "width": 3620,
      "height": 1640,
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
      "id": "d1297ade",
      "type": "text",
      "x": -152,
      "y": 1450.4,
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
      "id": "web_boundary",
      "type": "rectangle",
      "x": -130,
      "y": -110,
      "width": 2920,
      "height": 1530,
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
      "id": "555bc695",
      "type": "text",
      "x": -112,
      "y": 1382.7,
      "width": 423.28000000000003,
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
      "seed": 1005,
      "version": 1,
      "versionNonce": 7042,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Provider Web App [Frontend subsystem]",
      "originalText": "Provider Web App [Frontend subsystem]",
      "rawText": "Provider Web App [Frontend subsystem]",
      "fontSize": 22,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "booking_components",
      "type": "rectangle",
      "x": 440,
      "y": 130,
      "width": 1730,
      "height": 1200,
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
      "seed": 1006,
      "version": 1,
      "versionNonce": 7049,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "2e81d3f9",
      "type": "text",
      "x": 458,
      "y": 1292.7,
      "width": 423.28000000000003,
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
      "seed": 1007,
      "version": 1,
      "versionNonce": 7056,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Booking Components [Container: React]",
      "originalText": "Booking Components [Container: React]",
      "rawText": "Booking Components [Container: React]",
      "fontSize": 22,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "page",
      "type": "rectangle",
      "x": 930,
      "y": -70,
      "width": 740,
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
        "g-page"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1008,
      "version": 1,
      "versionNonce": 7063,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "34c851e0"
        },
        {
          "type": "arrow",
          "id": "r_page_workflow"
        },
        {
          "type": "arrow",
          "id": "r_page_detail"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "34c851e0",
      "type": "text",
      "x": 1129.44,
      "y": -47.599999999999994,
      "width": 341.12,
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
        "g-page"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1009,
      "version": 1,
      "versionNonce": 7070,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Page\n[Container: React]\nBooking list page and booking detail page",
      "originalText": "Page\n[Container: React]\nBooking list page and booking detail page",
      "rawText": "Page\n[Container: React]\nBooking list page and booking detail page",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "page",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "ui_group",
      "type": "rectangle",
      "x": 470,
      "y": 170,
      "width": 1670,
      "height": 230,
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
      "seed": 1010,
      "version": 1,
      "versionNonce": 7077,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "arrow",
          "id": "r_ui_headless"
        },
        {
          "type": "arrow",
          "id": "r_ui_reuse"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "7b3826f3",
      "type": "text",
      "x": 488,
      "y": 369.6,
      "width": 166.4,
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
      "seed": 1011,
      "version": 1,
      "versionNonce": 7084,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "UI [Component Group]",
      "originalText": "UI [Component Group]",
      "rawText": "UI [Component Group]",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "booking_row",
      "type": "rectangle",
      "x": 490,
      "y": 195,
      "width": 300,
      "height": 140,
      "angle": 0,
      "strokeColor": "#5D82A8",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_row"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1012,
      "version": 1,
      "versionNonce": 7091,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "d930f836"
        },
        {
          "type": "arrow",
          "id": "r_workflow_row"
        },
        {
          "type": "arrow",
          "id": "r_headless_row"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "d930f836",
      "type": "text",
      "x": 531.84,
      "y": 228.2,
      "width": 216.32,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_row"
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
      "locked": false,
      "text": "Booking Row\n[Component: React]\nRow template: guest, stay,\nstatus and funds badges",
      "originalText": "Booking Row\n[Component: React]\nRow template: guest, stay,\nstatus and funds badges",
      "rawText": "Booking Row\n[Component: React]\nRow template: guest, stay,\nstatus and funds badges",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "booking_row",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "booking_workflow",
      "type": "rectangle",
      "x": 930,
      "y": 195,
      "width": 300,
      "height": 140,
      "angle": 0,
      "strokeColor": "#5D82A8",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_workflow"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1014,
      "version": 1,
      "versionNonce": 7105,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "41a207a6"
        },
        {
          "type": "arrow",
          "id": "r_page_workflow"
        },
        {
          "type": "arrow",
          "id": "r_workflow_row"
        },
        {
          "type": "arrow",
          "id": "r_wf_hook"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "41a207a6",
      "type": "text",
      "x": 971.84,
      "y": 228.2,
      "width": 216.32,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_workflow"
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
      "text": "Booking Workflow\n[Component: React]\nFour lists; newest pending\nfirst; archive action",
      "originalText": "Booking Workflow\n[Component: React]\nFour lists; newest pending\nfirst; archive action",
      "rawText": "Booking Workflow\n[Component: React]\nFour lists; newest pending\nfirst; archive action",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "booking_workflow",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "booking_detail",
      "type": "rectangle",
      "x": 1370,
      "y": 195,
      "width": 300,
      "height": 140,
      "angle": 0,
      "strokeColor": "#5D82A8",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_detail"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1016,
      "version": 1,
      "versionNonce": 7119,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "4a98adcf"
        },
        {
          "type": "arrow",
          "id": "r_page_detail"
        },
        {
          "type": "arrow",
          "id": "r_detail_decision"
        },
        {
          "type": "arrow",
          "id": "r_dt_hook"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "4a98adcf",
      "type": "text",
      "x": 1424.32,
      "y": 228.2,
      "width": 191.36,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_detail"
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
      "locked": false,
      "text": "Booking Detail\n[Component: React]\nStay, guests, price and\nfunds status",
      "originalText": "Booking Detail\n[Component: React]\nStay, guests, price and\nfunds status",
      "rawText": "Booking Detail\n[Component: React]\nStay, guests, price and\nfunds status",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "booking_detail",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "decision_panel",
      "type": "rectangle",
      "x": 1810,
      "y": 195,
      "width": 300,
      "height": 140,
      "angle": 0,
      "strokeColor": "#5D82A8",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-decision_panel"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1018,
      "version": 1,
      "versionNonce": 7133,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "a87de068"
        },
        {
          "type": "arrow",
          "id": "r_detail_decision"
        },
        {
          "type": "arrow",
          "id": "r_dc_hook"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "a87de068",
      "type": "text",
      "x": 1843.52,
      "y": 228.2,
      "width": 232.96,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-decision_panel"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1019,
      "version": 1,
      "versionNonce": 7140,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Decision Panel\n[Component: React]\nApprove, cancel with reason,\nretry funds",
      "originalText": "Decision Panel\n[Component: React]\nApprove, cancel with reason,\nretry funds",
      "rawText": "Decision Panel\n[Component: React]\nApprove, cancel with reason,\nretry funds",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "decision_panel",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "hook_group",
      "type": "rectangle",
      "x": 800,
      "y": 550,
      "width": 1340,
      "height": 210,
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
      "seed": 1020,
      "version": 1,
      "versionNonce": 7147,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "arrow",
          "id": "r_hook_util"
        },
        {
          "type": "arrow",
          "id": "r_hook_state"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "6e314f74",
      "type": "text",
      "x": 818,
      "y": 729.6,
      "width": 183.04000000000002,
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
      "seed": 1021,
      "version": 1,
      "versionNonce": 7154,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Hook [Component Group]",
      "originalText": "Hook [Component Group]",
      "rawText": "Hook [Component Group]",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "use_booking_workflow",
      "type": "rectangle",
      "x": 930,
      "y": 570,
      "width": 300,
      "height": 130,
      "angle": 0,
      "strokeColor": "#5D82A8",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-use_booking_workflow"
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
          "id": "fddecdac"
        },
        {
          "type": "arrow",
          "id": "r_wf_hook"
        },
        {
          "type": "arrow",
          "id": "r_wh_api"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "fddecdac",
      "type": "text",
      "x": 963.52,
      "y": 598.2,
      "width": 232.96,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-use_booking_workflow"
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
      "text": "useBookingWorkflow\n[Component: React hook]\nFilter, page loader, archive\nand restore",
      "originalText": "useBookingWorkflow\n[Component: React hook]\nFilter, page loader, archive\nand restore",
      "rawText": "useBookingWorkflow\n[Component: React hook]\nFilter, page loader, archive\nand restore",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "use_booking_workflow",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "use_booking_detail",
      "type": "rectangle",
      "x": 1370,
      "y": 570,
      "width": 300,
      "height": 130,
      "angle": 0,
      "strokeColor": "#5D82A8",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-use_booking_detail"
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
          "id": "a820a9a3"
        },
        {
          "type": "arrow",
          "id": "r_dt_hook"
        },
        {
          "type": "arrow",
          "id": "r_dh_api"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "a820a9a3",
      "type": "text",
      "x": 1411.84,
      "y": 598.2,
      "width": 216.32,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-use_booking_detail"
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
      "text": "useBookingDetail\n[Component: React hook]\nLoads one booking, reloads\nafter a decision",
      "originalText": "useBookingDetail\n[Component: React hook]\nLoads one booking, reloads\nafter a decision",
      "rawText": "useBookingDetail\n[Component: React hook]\nLoads one booking, reloads\nafter a decision",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "use_booking_detail",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "use_booking_decision",
      "type": "rectangle",
      "x": 1810,
      "y": 570,
      "width": 300,
      "height": 130,
      "angle": 0,
      "strokeColor": "#5D82A8",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-use_booking_decision"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1026,
      "version": 1,
      "versionNonce": 7189,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "1c4f6bd9"
        },
        {
          "type": "arrow",
          "id": "r_dc_hook"
        },
        {
          "type": "arrow",
          "id": "r_ch_api"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "1c4f6bd9",
      "type": "text",
      "x": 1847.68,
      "y": 598.2,
      "width": 224.64000000000001,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-use_booking_decision"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1027,
      "version": 1,
      "versionNonce": 7196,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "useBookingDecision\n[Component: React hook]\nRuns an action, rechecks an\nunknown outcome",
      "originalText": "useBookingDecision\n[Component: React hook]\nRuns an action, rechecks an\nunknown outcome",
      "rawText": "useBookingDecision\n[Component: React hook]\nRuns an action, rechecks an\nunknown outcome",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "use_booking_decision",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "booking_api",
      "type": "rectangle",
      "x": 930,
      "y": 910,
      "width": 1180,
      "height": 110,
      "angle": 0,
      "strokeColor": "#5D82A8",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_api"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1028,
      "version": 1,
      "versionNonce": 7203,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "f18cbb28"
        },
        {
          "type": "arrow",
          "id": "r_wh_api"
        },
        {
          "type": "arrow",
          "id": "r_dh_api"
        },
        {
          "type": "arrow",
          "id": "r_ch_api"
        },
        {
          "type": "arrow",
          "id": "r_api_mapper"
        },
        {
          "type": "arrow",
          "id": "r_api_http"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "f18cbb28",
      "type": "text",
      "x": 1232.96,
      "y": 937.4,
      "width": 574.08,
      "height": 55.199999999999996,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_api"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1029,
      "version": 1,
      "versionNonce": 7210,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Booking API\n[Component: TypeScript service]\nLists, reads, approves, cancels, archives and retries funds over REST",
      "originalText": "Booking API\n[Component: TypeScript service]\nLists, reads, approves, cancels, archives and retries funds over REST",
      "rawText": "Booking API\n[Component: TypeScript service]\nLists, reads, approves, cancels, archives and retries funds over REST",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "booking_api",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "booking_mapper",
      "type": "rectangle",
      "x": 1370,
      "y": 1150,
      "width": 300,
      "height": 120,
      "angle": 0,
      "strokeColor": "#5D82A8",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_mapper"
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
          "id": "d9db3916"
        },
        {
          "type": "arrow",
          "id": "r_api_mapper"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "d9db3916",
      "type": "text",
      "x": 1424.32,
      "y": 1173.2,
      "width": 191.36,
      "height": 73.6,
      "angle": 0,
      "strokeColor": "#1a1a1a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_mapper"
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
      "text": "Booking Mapper\n[Component: TypeScript]\nDTO to view model and\nallowed actions",
      "originalText": "Booking Mapper\n[Component: TypeScript]\nDTO to view model and\nallowed actions",
      "rawText": "Booking Mapper\n[Component: TypeScript]\nDTO to view model and\nallowed actions",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "booking_mapper",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "headless_components",
      "type": "rectangle",
      "x": -80,
      "y": 195,
      "width": 310,
      "height": 140,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-headless_components"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1032,
      "version": 1,
      "versionNonce": 7231,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "b6bea193"
        },
        {
          "type": "arrow",
          "id": "r_ui_headless"
        },
        {
          "type": "arrow",
          "id": "r_headless_row"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "b6bea193",
      "type": "text",
      "x": -41.480000000000004,
      "y": 228.2,
      "width": 232.96,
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
        "g-headless_components"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1033,
      "version": 1,
      "versionNonce": 7238,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Headless Components\n[Container: React hooks]\nTable behaviour; no service,\nno business terms",
      "originalText": "Headless Components\n[Container: React hooks]\nTable behaviour; no service,\nno business terms",
      "rawText": "Headless Components\n[Container: React hooks]\nTable behaviour; no service,\nno business terms",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "headless_components",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "utility",
      "type": "rectangle",
      "x": -80,
      "y": 570,
      "width": 310,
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
        "g-utility"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1034,
      "version": 1,
      "versionNonce": 7245,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "64f10998"
        },
        {
          "type": "arrow",
          "id": "r_hook_util"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "64f10998",
      "type": "text",
      "x": -29,
      "y": 598.2,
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
        "g-utility"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1035,
      "version": 1,
      "versionNonce": 7252,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Utility\n[Container: TypeScript]\nValidation, money, dates,\nbranch time zone",
      "originalText": "Utility\n[Container: TypeScript]\nValidation, money, dates,\nbranch time zone",
      "rawText": "Utility\n[Container: TypeScript]\nValidation, money, dates,\nbranch time zone",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "utility",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "reusable_components",
      "type": "rectangle",
      "x": 2440,
      "y": 195,
      "width": 300,
      "height": 140,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-reusable_components"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1036,
      "version": 1,
      "versionNonce": 7259,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "1e68a054"
        },
        {
          "type": "arrow",
          "id": "r_ui_reuse"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "1e68a054",
      "type": "text",
      "x": 2494.32,
      "y": 228.2,
      "width": 191.36,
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
        "g-reusable_components"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1037,
      "version": 1,
      "versionNonce": 7266,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Reusable Components\n[Container: React, CSS]\nStyled buttons, fields,\ntables, dialogs",
      "originalText": "Reusable Components\n[Container: React, CSS]\nStyled buttons, fields,\ntables, dialogs",
      "rawText": "Reusable Components\n[Container: React, CSS]\nStyled buttons, fields,\ntables, dialogs",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "reusable_components",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "state_management",
      "type": "rectangle",
      "x": 2440,
      "y": 570,
      "width": 300,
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
        "g-state_management"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1038,
      "version": 1,
      "versionNonce": 7273,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "3e141ca6"
        },
        {
          "type": "arrow",
          "id": "r_hook_state"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "3e141ca6",
      "type": "text",
      "x": 2481.84,
      "y": 598.2,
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
        "g-state_management"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1039,
      "version": 1,
      "versionNonce": 7280,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "State Management\n[Container: Redux Toolkit]\nSession, cities, notices;\nin memory only",
      "originalText": "State Management\n[Container: Redux Toolkit]\nSession, cities, notices;\nin memory only",
      "rawText": "State Management\n[Container: Redux Toolkit]\nSession, cities, notices;\nin memory only",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "state_management",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "http_util",
      "type": "rectangle",
      "x": 2440,
      "y": 900,
      "width": 300,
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
        "g-http_util"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1040,
      "version": 1,
      "versionNonce": 7287,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "08f671dc"
        },
        {
          "type": "arrow",
          "id": "r_api_http"
        },
        {
          "type": "arrow",
          "id": "r_http_gw"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "08f671dc",
      "type": "text",
      "x": 2481.84,
      "y": 928.2,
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
        "g-http_util"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1041,
      "version": 1,
      "versionNonce": 7294,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "HttpUtil\n[Container: Axios]\nREST helper class: token\nheader, errors, safe retry",
      "originalText": "HttpUtil\n[Container: Axios]\nREST helper class: token\nheader, errors, safe retry",
      "rawText": "HttpUtil\n[Container: Axios]\nREST helper class: token\nheader, errors, safe retry",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "http_util",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "api_gateway",
      "type": "rectangle",
      "x": 3090,
      "y": 890,
      "width": 310,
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
      "seed": 1042,
      "version": 1,
      "versionNonce": 7301,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "886a3149"
        },
        {
          "type": "arrow",
          "id": "r_http_gw"
        },
        {
          "type": "arrow",
          "id": "r_gw_booking"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "886a3149",
      "type": "text",
      "x": 3145.16,
      "y": 919,
      "width": 199.68,
      "height": 92,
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
      "seed": 1043,
      "version": 1,
      "versionNonce": 7308,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "API Gateway\n[Container: Spring Cloud\nGateway]\nSingle REST entry of the\nbackend",
      "originalText": "API Gateway\n[Container: Spring Cloud\nGateway]\nSingle REST entry of the\nbackend",
      "rawText": "API Gateway\n[Container: Spring Cloud\nGateway]\nSingle REST entry of the\nbackend",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "api_gateway",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "booking_service-back1",
      "type": "rectangle",
      "x": 3100,
      "y": 1240,
      "width": 310,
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
        "g-booking_service"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1044,
      "version": 1,
      "versionNonce": 7315,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "booking_service",
      "type": "rectangle",
      "x": 3090,
      "y": 1230,
      "width": 310,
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
        "g-booking_service"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1045,
      "version": 1,
      "versionNonce": 7322,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "de0fbd1c"
        },
        {
          "type": "arrow",
          "id": "r_gw_booking"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "de0fbd1c",
      "type": "text",
      "x": 3145.16,
      "y": 1258.2,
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
        "g-booking_service"
      ],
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
      "text": "Booking Service x 2\n[Container: Spring Boot]\nReservations, approval,\nescrow",
      "originalText": "Booking Service x 2\n[Container: Spring Boot]\nReservations, approval,\nescrow",
      "rawText": "Booking Service x 2\n[Container: Spring Boot]\nReservations, approval,\nescrow",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "booking_service",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_page_workflow",
      "type": "arrow",
      "x": 1080,
      "y": 36,
      "width": 0,
      "height": 153,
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
          "id": "461a27d9"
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
          153
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "page",
        "mode": "orbit",
        "fixedPoint": [
          0.20270270270270271,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "booking_workflow",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "461a27d9",
      "type": "text",
      "x": 1036.32,
      "y": 96.4,
      "width": 87.36,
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
      "seed": 1048,
      "version": 1,
      "versionNonce": 7343,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Renders list\n[props]",
      "originalText": "Renders list\n[props]",
      "rawText": "Renders list\n[props]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_page_workflow",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_page_detail",
      "type": "arrow",
      "x": 1520,
      "y": 36,
      "width": 0,
      "height": 153,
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
          "id": "7b1b5e18"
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
          153
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "page",
        "mode": "orbit",
        "fixedPoint": [
          0.7972972972972973,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "booking_detail",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "7b1b5e18",
      "type": "text",
      "x": 1469.04,
      "y": 96.4,
      "width": 101.92,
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
      "seed": 1050,
      "version": 1,
      "versionNonce": 7357,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Renders detail\n[props]",
      "originalText": "Renders detail\n[props]",
      "rawText": "Renders detail\n[props]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_page_detail",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_workflow_row",
      "type": "arrow",
      "x": 924,
      "y": 265,
      "width": 128,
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
      "seed": 1051,
      "version": 1,
      "versionNonce": 7364,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "792b5d25"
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
          -128,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "booking_workflow",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      },
      "endBinding": {
        "elementId": "booking_row",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      }
    },
    {
      "id": "792b5d25",
      "type": "text",
      "x": 819.96,
      "y": 240.85,
      "width": 80.08,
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
      "seed": 1052,
      "version": 1,
      "versionNonce": 7371,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Supplies as\ntemplate\n[props]",
      "originalText": "Supplies as\ntemplate\n[props]",
      "rawText": "Supplies as\ntemplate\n[props]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_workflow_row",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_detail_decision",
      "type": "arrow",
      "x": 1676,
      "y": 265,
      "width": 128,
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
      "seed": 1053,
      "version": 1,
      "versionNonce": 7378,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "4784cf2b"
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
          128,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "booking_detail",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      },
      "endBinding": {
        "elementId": "decision_panel",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      }
    },
    {
      "id": "4784cf2b",
      "type": "text",
      "x": 1714.52,
      "y": 248.9,
      "width": 50.96,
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
      "text": "Renders\n[props]",
      "originalText": "Renders\n[props]",
      "rawText": "Renders\n[props]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_detail_decision",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_ui_headless",
      "type": "arrow",
      "x": 464,
      "y": 225,
      "width": 228,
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
      "seed": 1055,
      "version": 1,
      "versionNonce": 7392,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "b106ff54"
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
          -228,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "ui_group",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.2391304347826087
        ]
      },
      "endBinding": {
        "elementId": "headless_components",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.21428571428571427
        ]
      }
    },
    {
      "id": "b106ff54",
      "type": "text",
      "x": 259,
      "y": 208.9,
      "width": 182,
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
      "seed": 1056,
      "version": 1,
      "versionNonce": 7399,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Workflow passes loader,\nactions, template [props]",
      "originalText": "Workflow passes loader,\nactions, template [props]",
      "rawText": "Workflow passes loader,\nactions, template [props]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_ui_headless",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_headless_row",
      "type": "arrow",
      "x": 236,
      "y": 305,
      "width": 248,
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
      "seed": 1057,
      "version": 1,
      "versionNonce": 7406,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "5f89621a"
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
          248,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "headless_components",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.7857142857142857
        ]
      },
      "endBinding": {
        "elementId": "booking_row",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.7857142857142857
        ]
      }
    },
    {
      "id": "5f89621a",
      "type": "text",
      "x": 265.36,
      "y": 288.9,
      "width": 189.28,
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
      "text": "Renders rows through\npassed template [callback]",
      "originalText": "Renders rows through\npassed template [callback]",
      "rawText": "Renders rows through\npassed template [callback]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_headless_row",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_ui_reuse",
      "type": "arrow",
      "x": 2146,
      "y": 265,
      "width": 288,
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
      "seed": 1059,
      "version": 1,
      "versionNonce": 7420,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "06f4c5cb"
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
          288,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "ui_group",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.41304347826086957
        ]
      },
      "endBinding": {
        "elementId": "reusable_components",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      }
    },
    {
      "id": "06f4c5cb",
      "type": "text",
      "x": 2206.28,
      "y": 248.9,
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
      "seed": 1060,
      "version": 1,
      "versionNonce": 7427,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Uses buttons, fields,\ndialogs, badges [props]",
      "originalText": "Uses buttons, fields,\ndialogs, badges [props]",
      "rawText": "Uses buttons, fields,\ndialogs, badges [props]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_ui_reuse",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_wf_hook",
      "type": "arrow",
      "x": 1080,
      "y": 341,
      "width": 0,
      "height": 223,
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
          "id": "5de579f9"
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
          223
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "booking_workflow",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "use_booking_workflow",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "5de579f9",
      "type": "text",
      "x": 1007.2,
      "y": 436.4,
      "width": 145.6,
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
      "text": "User filters, pages,\narchives [hook call]",
      "originalText": "User filters, pages,\narchives [hook call]",
      "rawText": "User filters, pages,\narchives [hook call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_wf_hook",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_dt_hook",
      "type": "arrow",
      "x": 1520,
      "y": 341,
      "width": 0,
      "height": 223,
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
          "id": "09014e90"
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
          223
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "booking_detail",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "use_booking_detail",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "09014e90",
      "type": "text",
      "x": 1465.4,
      "y": 436.4,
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
      "seed": 1064,
      "version": 1,
      "versionNonce": 7455,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Opens a booking\n[hook call]",
      "originalText": "Opens a booking\n[hook call]",
      "rawText": "Opens a booking\n[hook call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_dt_hook",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_dc_hook",
      "type": "arrow",
      "x": 1960,
      "y": 341,
      "width": 0,
      "height": 223,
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
          "id": "e4136eb0"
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
          223
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "decision_panel",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "use_booking_decision",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "e4136eb0",
      "type": "text",
      "x": 1890.84,
      "y": 436.4,
      "width": 138.32,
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
      "seed": 1066,
      "version": 1,
      "versionNonce": 7469,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Confirms a decision\n[hook call]",
      "originalText": "Confirms a decision\n[hook call]",
      "rawText": "Confirms a decision\n[hook call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_dc_hook",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_hook_util",
      "type": "arrow",
      "x": 794,
      "y": 635,
      "width": 558,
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
      "seed": 1067,
      "version": 1,
      "versionNonce": 7476,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "b5a4c9fa"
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
          -558,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "hook_group",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.40476190476190477
        ]
      },
      "endBinding": {
        "elementId": "utility",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      }
    },
    {
      "id": "b5a4c9fa",
      "type": "text",
      "x": 365.76,
      "y": 618.9,
      "width": 298.48,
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
      "seed": 1068,
      "version": 1,
      "versionNonce": 7483,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Validates reason, formats money and dates\n[import]",
      "originalText": "Validates reason, formats money and dates\n[import]",
      "rawText": "Validates reason, formats money and dates\n[import]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_hook_util",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_hook_state",
      "type": "arrow",
      "x": 2146,
      "y": 635,
      "width": 288,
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
      "seed": 1069,
      "version": 1,
      "versionNonce": 7490,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "73596e53"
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
          288,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "hook_group",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.40476190476190477
        ]
      },
      "endBinding": {
        "elementId": "state_management",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      }
    },
    {
      "id": "73596e53",
      "type": "text",
      "x": 2199,
      "y": 610.85,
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
      "seed": 1070,
      "version": 1,
      "versionNonce": 7497,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Reads session and cities,\nposts notices [selector,\ndispatch]",
      "originalText": "Reads session and cities,\nposts notices [selector,\ndispatch]",
      "rawText": "Reads session and cities,\nposts notices [selector,\ndispatch]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_hook_state",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_wh_api",
      "type": "arrow",
      "x": 1080,
      "y": 706,
      "width": 0,
      "height": 198,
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
          "id": "1928aad8"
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
          198
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "use_booking_workflow",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "booking_api",
        "mode": "orbit",
        "fixedPoint": [
          0.1271186440677966,
          0.5001
        ]
      }
    },
    {
      "id": "1928aad8",
      "type": "text",
      "x": 989,
      "y": 788.9,
      "width": 182,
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
      "seed": 1072,
      "version": 1,
      "versionNonce": 7511,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Lists, archives, restores\n[function call]",
      "originalText": "Lists, archives, restores\n[function call]",
      "rawText": "Lists, archives, restores\n[function call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_wh_api",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_dh_api",
      "type": "arrow",
      "x": 1520,
      "y": 706,
      "width": 0,
      "height": 198,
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
          "id": "adf849c5"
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
          198
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "use_booking_detail",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "booking_api",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "adf849c5",
      "type": "text",
      "x": 1458.12,
      "y": 788.9,
      "width": 123.76,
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
      "seed": 1074,
      "version": 1,
      "versionNonce": 7525,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Reads one booking\n[function call]",
      "originalText": "Reads one booking\n[function call]",
      "rawText": "Reads one booking\n[function call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_dh_api",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_ch_api",
      "type": "arrow",
      "x": 1960,
      "y": 706,
      "width": 0,
      "height": 198,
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
          "id": "a9690bb0"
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
          198
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "use_booking_decision",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "booking_api",
        "mode": "orbit",
        "fixedPoint": [
          0.8728813559322034,
          0.5001
        ]
      }
    },
    {
      "id": "a9690bb0",
      "type": "text",
      "x": 1894.48,
      "y": 780.85,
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
      "seed": 1076,
      "version": 1,
      "versionNonce": 7539,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Approves, cancels,\nretries, rechecks\n[function call]",
      "originalText": "Approves, cancels,\nretries, rechecks\n[function call]",
      "rawText": "Approves, cancels,\nretries, rechecks\n[function call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_ch_api",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_api_mapper",
      "type": "arrow",
      "x": 1520,
      "y": 1026,
      "width": 0,
      "height": 118,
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
          "id": "ce4a7257"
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
          118
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "booking_api",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "booking_mapper",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "ce4a7257",
      "type": "text",
      "x": 1465.4,
      "y": 1068.9,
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
      "seed": 1078,
      "version": 1,
      "versionNonce": 7553,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Converts DTO\n[function call]",
      "originalText": "Converts DTO\n[function call]",
      "rawText": "Converts DTO\n[function call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_api_mapper",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_api_http",
      "type": "arrow",
      "x": 2116,
      "y": 965,
      "width": 318,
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
      "seed": 1079,
      "version": 1,
      "versionNonce": 7560,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "9cacef9e"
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
          318,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "booking_api",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      },
      "endBinding": {
        "elementId": "http_util",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5
        ]
      }
    },
    {
      "id": "9cacef9e",
      "type": "text",
      "x": 2205.84,
      "y": 948.9,
      "width": 138.32,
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
      "seed": 1080,
      "version": 1,
      "versionNonce": 7567,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Sends REST requests\n[function call]",
      "originalText": "Sends REST requests\n[function call]",
      "rawText": "Sends REST requests\n[function call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_api_http",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_http_gw",
      "type": "arrow",
      "x": 2746,
      "y": 965,
      "width": 338,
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
      "seed": 1081,
      "version": 1,
      "versionNonce": 7574,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "1917c678"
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
          338,
          0
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "http_util",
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
          0.5
        ]
      }
    },
    {
      "id": "1917c678",
      "type": "text",
      "x": 2834.92,
      "y": 940.85,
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
      "seed": 1082,
      "version": 1,
      "versionNonce": 7581,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Calls /api/v1/bookings\nwith JWE [REST/HTTPS,\nJSON]",
      "originalText": "Calls /api/v1/bookings\nwith JWE [REST/HTTPS,\nJSON]",
      "rawText": "Calls /api/v1/bookings\nwith JWE [REST/HTTPS,\nJSON]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_http_gw",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_gw_booking",
      "type": "arrow",
      "x": 3245,
      "y": 1046,
      "width": 0,
      "height": 178,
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
      "seed": 1083,
      "version": 1,
      "versionNonce": 7588,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "81cd8f63"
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
          178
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
          0.5,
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
      "id": "81cd8f63",
      "type": "text",
      "x": 3161.28,
      "y": 1118.9,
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
      "seed": 1084,
      "version": 1,
      "versionNonce": 7595,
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
      "containerId": "r_gw_booking",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "notes-frame",
      "type": "rectangle",
      "x": -880,
      "y": -110,
      "width": 640,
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
      "seed": 1085,
      "version": 1,
      "versionNonce": 7602,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "f0286372",
      "type": "text",
      "x": -858,
      "y": -92,
      "width": 514.8000000000001,
      "height": 289.79999999999995,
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
      "text": "Rules shown here (approved, PQ-59)\nB1  UI never calls the service or the gateway.\nB2  Hooks own the behaviour; the service owns REST.\nB3  The backend returns the allowed actions, so the\n     screen does not copy the booking rules.\nB4  An unknown outcome is read again, never sent again.\nB5  Archive hides a booking from the active lists. It\n     is not a cancellation.\nB6  Table behaviour comes from the headless table; the\n     loader, the actions and the row come from here.\nB7  The booking REST API is confirmed by D10.\n\nOther containers are shown as black boxes\n(ARCH-D04). Stacked boxes = running instances.",
      "originalText": "Rules shown here (approved, PQ-59)\nB1  UI never calls the service or the gateway.\nB2  Hooks own the behaviour; the service owns REST.\nB3  The backend returns the allowed actions, so the\n     screen does not copy the booking rules.\nB4  An unknown outcome is read again, never sent again.\nB5  Archive hides a booking from the active lists. It\n     is not a cancellation.\nB6  Table behaviour comes from the headless table; the\n     loader, the actions and the row come from here.\nB7  The booking REST API is confirmed by D10.\n\nOther containers are shown as black boxes\n(ARCH-D04). Stacked boxes = running instances.",
      "rawText": "Rules shown here (approved, PQ-59)\nB1  UI never calls the service or the gateway.\nB2  Hooks own the behaviour; the service owns REST.\nB3  The backend returns the allowed actions, so the\n     screen does not copy the booking rules.\nB4  An unknown outcome is read again, never sent again.\nB5  Archive hides a booking from the active lists. It\n     is not a cancellation.\nB6  Table behaviour comes from the headless table; the\n     loader, the actions and the row come from here.\nB7  The booking REST API is confirmed by D10.\n\nOther containers are shown as black boxes\n(ARCH-D04). Stacked boxes = running instances.",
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
      "x": 3520,
      "y": -110,
      "width": 480,
      "height": 369.2,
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
      "id": "8019907e",
      "type": "text",
      "x": 3542,
      "y": -94,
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
      "seed": 1087,
      "version": 1,
      "versionNonce": 7616,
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
      "x": 3542,
      "y": -50,
      "width": 62,
      "height": 35,
      "angle": 0,
      "strokeColor": "#5D82A8",
      "backgroundColor": "#85BBF0",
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
      "seed": 1088,
      "version": 1,
      "versionNonce": 7623,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "346be28a",
      "type": "text",
      "x": 3620,
      "y": -42,
      "width": 74.88,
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
      "seed": 1089,
      "version": 1,
      "versionNonce": 7630,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Component",
      "originalText": "Component",
      "rawText": "Component",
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
      "x": 3542,
      "y": -2,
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
      "seed": 1090,
      "version": 1,
      "versionNonce": 7637,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "1f1c8daf",
      "type": "text",
      "x": 3620,
      "y": 6,
      "width": 249.60000000000002,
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
      "seed": 1091,
      "version": 1,
      "versionNonce": 7644,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Container, internals not shown",
      "originalText": "Container, internals not shown",
      "rawText": "Container, internals not shown",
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
      "x": 3542,
      "y": 46,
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
      "seed": 1092,
      "version": 1,
      "versionNonce": 7651,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "1da66657",
      "type": "text",
      "x": 3620,
      "y": 54,
      "width": 266.24,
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
      "seed": 1093,
      "version": 1,
      "versionNonce": 7658,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Boundary or group (dashed frame)",
      "originalText": "Boundary or group (dashed frame)",
      "rawText": "Boundary or group (dashed frame)",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "legend-ar0",
      "type": "arrow",
      "x": 3542,
      "y": 106,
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
      "seed": 1094,
      "version": 1,
      "versionNonce": 7665,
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
      "id": "ccdc2cb6",
      "type": "text",
      "x": 3620,
      "y": 97,
      "width": 174.72,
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
      "seed": 1095,
      "version": 1,
      "versionNonce": 7672,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Call, render or props",
      "originalText": "Call, render or props",
      "rawText": "Call, render or props",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "legend-ar1",
      "type": "arrow",
      "x": 3542,
      "y": 144,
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
      "seed": 1096,
      "version": 1,
      "versionNonce": 7679,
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
      "id": "973cda29",
      "type": "text",
      "x": 3620,
      "y": 135,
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
      "seed": 1097,
      "version": 1,
      "versionNonce": 7686,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Callback through a passed template",
      "originalText": "Callback through a passed template",
      "rawText": "Callback through a passed template",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "06aa2b88",
      "type": "text",
      "x": 3542,
      "y": 182,
      "width": 382.72,
      "height": 55.199999999999996,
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
      "text": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nArrow on a group = every component in it.",
      "originalText": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nArrow on a group = every component in it.",
      "rawText": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nArrow on a group = every component in it.",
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