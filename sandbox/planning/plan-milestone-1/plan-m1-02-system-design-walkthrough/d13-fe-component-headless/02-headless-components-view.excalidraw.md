---

excalidraw-plugin: parsed
excalidraw-autoexport: svg
tags: [c4, excalidraw, component, frontend, headless-component, pps]
aliases: [D13 Headless Components View]

---
==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'. For more info check in plugin settings under 'Saving'


# Excalidraw Data

## Text Elements
[Headless Components View] Provider Web App - D13 working draft ^4e8cac62

Provider Portal, Team 17. Updated 2026-11-28 - v0.1, approved by the team (PQ-59).
Input for the official frontend component diagram 2 of 2 (S2-08). Headless component of Booking Components (D12). ^f2839699

Provider Web App [Frontend subsystem] ^ea8ee854

Headless Components [Container: React hooks] ^abf78030

Booking Components
[Container: React]
Booking list: rows with status badges ^65e24ebd

Property Components
[Container: React]
Room list: cards with images ^3780846e

Reusable Components
[Container: React, CSS]
Styled Button, Label and TextField, Dialog ^441b07e2

Headless Table
[Component: React]
No markup of its own; gives rows, states and props to the template it receives ^7bcc778d

Headless Action Button
[Component: React]
Passes state to the button
it renders ^5bb199d0

Headless Confirm
[Component: React]
Passes open state and
handlers to a dialog ^6cd62e88

Headless Form Field
[Component: React]
Passes label, value and
error to a field ^5f18eb08

useHeadlessTable
[Component: React hook]
Combines loading, selection and refresh; keyboard and aria attributes ^ef6b4569

useActionButton
[Component: React hook]
Blocks a second click while
pending; error state ^f097181a

useConfirm
[Component: React hook]
Open, close, focus, waits for
the answer ^97768f0c

useFormField
[Component: React hook]
Value, touched, error, links
label to field ^6b33935e

usePagedLoader
[Component: React hook]
Keyset pages, cancel,
ignores late answers ^ab9f2bae

useSelection
[Component: React hook]
Selected row IDs, kept
across refresh ^670c37f0

usePolling
[Component: React hook]
Repeats while the tab
is visible ^614319c9

loadBookings,
row actions,
BookingRow [props] ^0c63fef3

Calls loader, action
and row template
[callback] ^18fda5b6

loadRooms,
row actions,
RoomCard [props] ^803f144f

Calls loader, action
and card template
[callback] ^7b68d54c

Button gives action
and look [props] ^6b809359

Dialog gives texts
and look [props] ^9dec224a

TextField gives rule
and look [props] ^00da9106

Uses state and handlers
[hook call] ^a4b36d13

Uses state and handlers
[hook call] ^3f8a4b03

Uses state and handlers
[hook call] ^8c7ddb43

Uses state and handlers
[hook call] ^d080c6f9

Loads pages
[hook call] ^37a8567f

Tracks selection
[hook call] ^d6cf9135

Schedules refresh
[hook call] ^ca7d7e7a

Rules shown here (approved, PQ-59)
H1  Headless owns behaviour and state, not markup.
H2  No import of a service, the store, HttpUtil or a
     feature package.
H3  Data arrives through a load function; results leave
     through callbacks and templates.
H4  Names and types carry no business term.
H5  A late answer never replaces a newer one.
H6  A refresh keeps the selection by row ID.
H7  Keyboard and aria attributes live in the hook, so
     every look gets them.

FE-U01 evidence
Common elements: Button, Label with TextField.
Business components: booking list, room list. ^3a2a0d6c

Legend ^0dcf3530

Component ^ed0259b0

Container, internals not shown ^05ccf859

Boundary or group (dashed frame) ^0684d996

Props or hook call ^33505b48

Callback to the caller's function ^9ee06631

Text in [brackets] on an arrow is the channel.
There is no arrow to HttpUtil, State Management
or the gateway on purpose (H2). ^fd8ef1cd

%%
## Drawing
```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
  "elements": [
    {
      "id": "4e8cac62",
      "type": "text",
      "x": 360,
      "y": -330,
      "width": 1048.32,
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
      "text": "[Headless Components View] Provider Web App - D13 working draft",
      "originalText": "[Headless Components View] Provider Web App - D13 working draft",
      "rawText": "[Headless Components View] Provider Web App - D13 working draft",
      "fontSize": 32,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "f2839699",
      "type": "text",
      "x": 360,
      "y": -282,
      "width": 1057.68,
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
      "text": "Provider Portal, Team 17. Updated 2026-11-28 - v0.1, approved by the team (PQ-59).\nInput for the official frontend component diagram 2 of 2 (S2-08). Headless component of Booking Components (D12).",
      "originalText": "Provider Portal, Team 17. Updated 2026-11-28 - v0.1, approved by the team (PQ-59).\nInput for the official frontend component diagram 2 of 2 (S2-08). Headless component of Booking Components (D12).",
      "rawText": "Provider Portal, Team 17. Updated 2026-11-28 - v0.1, approved by the team (PQ-59).\nInput for the official frontend component diagram 2 of 2 (S2-08). Headless component of Booking Components (D12).",
      "fontSize": 18,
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
      "x": 360,
      "y": -130,
      "width": 2260,
      "height": 1420,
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
      "id": "ea8ee854",
      "type": "text",
      "x": 378,
      "y": 1252.7,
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
      "seed": 1003,
      "version": 1,
      "versionNonce": 7028,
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
      "id": "headless_components",
      "type": "rectangle",
      "x": 410,
      "y": 250,
      "width": 2160,
      "height": 970,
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
      "id": "abf78030",
      "type": "text",
      "x": 428,
      "y": 1182.7,
      "width": 503.36,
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
      "text": "Headless Components [Container: React hooks]",
      "originalText": "Headless Components [Container: React hooks]",
      "rawText": "Headless Components [Container: React hooks]",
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
      "y": -80,
      "width": 380,
      "height": 110,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_components"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1006,
      "version": 1,
      "versionNonce": 7049,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "65e24ebd"
        },
        {
          "type": "arrow",
          "id": "r_bk_tbl"
        },
        {
          "type": "arrow",
          "id": "r_tbl_bk"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "65e24ebd",
      "type": "text",
      "x": 476.08,
      "y": -52.599999999999994,
      "width": 307.84000000000003,
      "height": 55.199999999999996,
      "angle": 0,
      "strokeColor": "#ffffff",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-booking_components"
      ],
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
      "text": "Booking Components\n[Container: React]\nBooking list: rows with status badges",
      "originalText": "Booking Components\n[Container: React]\nBooking list: rows with status badges",
      "rawText": "Booking Components\n[Container: React]\nBooking list: rows with status badges",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "booking_components",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "property_components",
      "type": "rectangle",
      "x": 860,
      "y": -80,
      "width": 380,
      "height": 110,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-property_components"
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
          "id": "3780846e"
        },
        {
          "type": "arrow",
          "id": "r_pr_tbl"
        },
        {
          "type": "arrow",
          "id": "r_tbl_pr"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "3780846e",
      "type": "text",
      "x": 933.52,
      "y": -52.599999999999994,
      "width": 232.96,
      "height": 55.199999999999996,
      "angle": 0,
      "strokeColor": "#ffffff",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 1,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-property_components"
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
      "text": "Property Components\n[Container: React]\nRoom list: cards with images",
      "originalText": "Property Components\n[Container: React]\nRoom list: cards with images",
      "rawText": "Property Components\n[Container: React]\nRoom list: cards with images",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "property_components",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "reusable_components",
      "type": "rectangle",
      "x": 1400,
      "y": -80,
      "width": 1130,
      "height": 110,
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
      "seed": 1010,
      "version": 1,
      "versionNonce": 7077,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "441b07e2"
        },
        {
          "type": "arrow",
          "id": "r_re_ab"
        },
        {
          "type": "arrow",
          "id": "r_re_cf"
        },
        {
          "type": "arrow",
          "id": "r_re_ff"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "441b07e2",
      "type": "text",
      "x": 1790.28,
      "y": -52.599999999999994,
      "width": 349.44,
      "height": 55.199999999999996,
      "angle": 0,
      "strokeColor": "#ffffff",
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
      "seed": 1011,
      "version": 1,
      "versionNonce": 7084,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Reusable Components\n[Container: React, CSS]\nStyled Button, Label and TextField, Dialog",
      "originalText": "Reusable Components\n[Container: React, CSS]\nStyled Button, Label and TextField, Dialog",
      "rawText": "Reusable Components\n[Container: React, CSS]\nStyled Button, Label and TextField, Dialog",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "reusable_components",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "headless_table",
      "type": "rectangle",
      "x": 440,
      "y": 290,
      "width": 800,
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
        "g-headless_table"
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
          "id": "7bcc778d"
        },
        {
          "type": "arrow",
          "id": "r_bk_tbl"
        },
        {
          "type": "arrow",
          "id": "r_tbl_bk"
        },
        {
          "type": "arrow",
          "id": "r_pr_tbl"
        },
        {
          "type": "arrow",
          "id": "r_tbl_pr"
        },
        {
          "type": "arrow",
          "id": "r_t_h"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "7bcc778d",
      "type": "text",
      "x": 515.52,
      "y": 327.4,
      "width": 648.96,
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
        "g-headless_table"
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
      "text": "Headless Table\n[Component: React]\nNo markup of its own; gives rows, states and props to the template it receives",
      "originalText": "Headless Table\n[Component: React]\nNo markup of its own; gives rows, states and props to the template it receives",
      "rawText": "Headless Table\n[Component: React]\nNo markup of its own; gives rows, states and props to the template it receives",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "headless_table",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "headless_action_button",
      "type": "rectangle",
      "x": 1400,
      "y": 290,
      "width": 310,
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
        "g-headless_action_button"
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
          "id": "5bb199d0"
        },
        {
          "type": "arrow",
          "id": "r_re_ab"
        },
        {
          "type": "arrow",
          "id": "r_ab_h"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "5bb199d0",
      "type": "text",
      "x": 1446.84,
      "y": 318.2,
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
        "g-headless_action_button"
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
      "text": "Headless Action Button\n[Component: React]\nPasses state to the button\nit renders",
      "originalText": "Headless Action Button\n[Component: React]\nPasses state to the button\nit renders",
      "rawText": "Headless Action Button\n[Component: React]\nPasses state to the button\nit renders",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "headless_action_button",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "headless_confirm",
      "type": "rectangle",
      "x": 1810,
      "y": 290,
      "width": 310,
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
        "g-headless_confirm"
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
          "id": "6cd62e88"
        },
        {
          "type": "arrow",
          "id": "r_re_cf"
        },
        {
          "type": "arrow",
          "id": "r_cf_h"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "6cd62e88",
      "type": "text",
      "x": 1877.64,
      "y": 318.2,
      "width": 174.72,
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
        "g-headless_confirm"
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
      "text": "Headless Confirm\n[Component: React]\nPasses open state and\nhandlers to a dialog",
      "originalText": "Headless Confirm\n[Component: React]\nPasses open state and\nhandlers to a dialog",
      "rawText": "Headless Confirm\n[Component: React]\nPasses open state and\nhandlers to a dialog",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "headless_confirm",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "headless_form_field",
      "type": "rectangle",
      "x": 2220,
      "y": 290,
      "width": 310,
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
        "g-headless_form_field"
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
          "id": "5f18eb08"
        },
        {
          "type": "arrow",
          "id": "r_re_ff"
        },
        {
          "type": "arrow",
          "id": "r_ff_h"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "5f18eb08",
      "type": "text",
      "x": 2279.32,
      "y": 318.2,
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
        "g-headless_form_field"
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
      "text": "Headless Form Field\n[Component: React]\nPasses label, value and\nerror to a field",
      "originalText": "Headless Form Field\n[Component: React]\nPasses label, value and\nerror to a field",
      "rawText": "Headless Form Field\n[Component: React]\nPasses label, value and\nerror to a field",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "headless_form_field",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "use_headless_table",
      "type": "rectangle",
      "x": 440,
      "y": 600,
      "width": 800,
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
        "g-use_headless_table"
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
          "id": "ef6b4569"
        },
        {
          "type": "arrow",
          "id": "r_t_h"
        },
        {
          "type": "arrow",
          "id": "r_h_load"
        },
        {
          "type": "arrow",
          "id": "r_h_sel"
        },
        {
          "type": "arrow",
          "id": "r_h_poll"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "ef6b4569",
      "type": "text",
      "x": 552.96,
      "y": 637.4,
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
        "g-use_headless_table"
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
      "text": "useHeadlessTable\n[Component: React hook]\nCombines loading, selection and refresh; keyboard and aria attributes",
      "originalText": "useHeadlessTable\n[Component: React hook]\nCombines loading, selection and refresh; keyboard and aria attributes",
      "rawText": "useHeadlessTable\n[Component: React hook]\nCombines loading, selection and refresh; keyboard and aria attributes",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "use_headless_table",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "use_action_button",
      "type": "rectangle",
      "x": 1400,
      "y": 600,
      "width": 310,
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
        "g-use_action_button"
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
          "id": "f097181a"
        },
        {
          "type": "arrow",
          "id": "r_ab_h"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "f097181a",
      "type": "text",
      "x": 1442.68,
      "y": 628.2,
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
        "g-use_action_button"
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
      "text": "useActionButton\n[Component: React hook]\nBlocks a second click while\npending; error state",
      "originalText": "useActionButton\n[Component: React hook]\nBlocks a second click while\npending; error state",
      "rawText": "useActionButton\n[Component: React hook]\nBlocks a second click while\npending; error state",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "use_action_button",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "use_confirm",
      "type": "rectangle",
      "x": 1810,
      "y": 600,
      "width": 310,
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
        "g-use_confirm"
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
          "id": "97768f0c"
        },
        {
          "type": "arrow",
          "id": "r_cf_h"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "97768f0c",
      "type": "text",
      "x": 1844.36,
      "y": 628.2,
      "width": 241.28,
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
        "g-use_confirm"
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
      "text": "useConfirm\n[Component: React hook]\nOpen, close, focus, waits for\nthe answer",
      "originalText": "useConfirm\n[Component: React hook]\nOpen, close, focus, waits for\nthe answer",
      "rawText": "useConfirm\n[Component: React hook]\nOpen, close, focus, waits for\nthe answer",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "use_confirm",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "use_form_field",
      "type": "rectangle",
      "x": 2220,
      "y": 600,
      "width": 310,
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
        "g-use_form_field"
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
          "id": "6b33935e"
        },
        {
          "type": "arrow",
          "id": "r_ff_h"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "6b33935e",
      "type": "text",
      "x": 2258.52,
      "y": 628.2,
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
        "g-use_form_field"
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
      "text": "useFormField\n[Component: React hook]\nValue, touched, error, links\nlabel to field",
      "originalText": "useFormField\n[Component: React hook]\nValue, touched, error, links\nlabel to field",
      "rawText": "useFormField\n[Component: React hook]\nValue, touched, error, links\nlabel to field",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "use_form_field",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "use_paged_loader",
      "type": "rectangle",
      "x": 440,
      "y": 930,
      "width": 250,
      "height": 150,
      "angle": 0,
      "strokeColor": "#5D82A8",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-use_paged_loader"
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
          "id": "ab9f2bae"
        },
        {
          "type": "arrow",
          "id": "r_h_load"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "ab9f2bae",
      "type": "text",
      "x": 469.32,
      "y": 968.2,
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
        "g-use_paged_loader"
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
      "text": "usePagedLoader\n[Component: React hook]\nKeyset pages, cancel,\nignores late answers",
      "originalText": "usePagedLoader\n[Component: React hook]\nKeyset pages, cancel,\nignores late answers",
      "rawText": "usePagedLoader\n[Component: React hook]\nKeyset pages, cancel,\nignores late answers",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "use_paged_loader",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "use_selection",
      "type": "rectangle",
      "x": 715,
      "y": 930,
      "width": 250,
      "height": 150,
      "angle": 0,
      "strokeColor": "#5D82A8",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-use_selection"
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
          "id": "670c37f0"
        },
        {
          "type": "arrow",
          "id": "r_h_sel"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "670c37f0",
      "type": "text",
      "x": 744.3199999999999,
      "y": 968.2,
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
        "g-use_selection"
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
      "text": "useSelection\n[Component: React hook]\nSelected row IDs, kept\nacross refresh",
      "originalText": "useSelection\n[Component: React hook]\nSelected row IDs, kept\nacross refresh",
      "rawText": "useSelection\n[Component: React hook]\nSelected row IDs, kept\nacross refresh",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "use_selection",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "use_polling",
      "type": "rectangle",
      "x": 990,
      "y": 930,
      "width": 250,
      "height": 150,
      "angle": 0,
      "strokeColor": "#5D82A8",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-use_polling"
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
          "id": "614319c9"
        },
        {
          "type": "arrow",
          "id": "r_h_poll"
        }
      ],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "614319c9",
      "type": "text",
      "x": 1019.3199999999999,
      "y": 968.2,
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
        "g-use_polling"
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
      "text": "usePolling\n[Component: React hook]\nRepeats while the tab\nis visible",
      "originalText": "usePolling\n[Component: React hook]\nRepeats while the tab\nis visible",
      "rawText": "usePolling\n[Component: React hook]\nRepeats while the tab\nis visible",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "use_polling",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_bk_tbl",
      "type": "arrow",
      "x": 510,
      "y": 36,
      "width": 0,
      "height": 248,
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
      "seed": 1034,
      "version": 1,
      "versionNonce": 7245,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "0c63fef3"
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
          248
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "booking_components",
        "mode": "orbit",
        "fixedPoint": [
          0.18421052631578946,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "headless_table",
        "mode": "orbit",
        "fixedPoint": [
          0.0875,
          0.5001
        ]
      }
    },
    {
      "id": "0c63fef3",
      "type": "text",
      "x": 444.48,
      "y": 135.85,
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
      "seed": 1035,
      "version": 1,
      "versionNonce": 7252,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "loadBookings,\nrow actions,\nBookingRow [props]",
      "originalText": "loadBookings,\nrow actions,\nBookingRow [props]",
      "rawText": "loadBookings,\nrow actions,\nBookingRow [props]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_bk_tbl",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_tbl_bk",
      "type": "arrow",
      "x": 740,
      "y": 284,
      "width": 0,
      "height": 248,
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
      "seed": 1036,
      "version": 1,
      "versionNonce": 7259,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "18fda5b6"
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
          -248
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "headless_table",
        "mode": "orbit",
        "fixedPoint": [
          0.375,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "booking_components",
        "mode": "orbit",
        "fixedPoint": [
          0.7894736842105263,
          0.5001
        ]
      }
    },
    {
      "id": "18fda5b6",
      "type": "text",
      "x": 667.2,
      "y": 135.85,
      "width": 145.6,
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
      "seed": 1037,
      "version": 1,
      "versionNonce": 7266,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Calls loader, action\nand row template\n[callback]",
      "originalText": "Calls loader, action\nand row template\n[callback]",
      "rawText": "Calls loader, action\nand row template\n[callback]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_tbl_bk",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_pr_tbl",
      "type": "arrow",
      "x": 930,
      "y": 36,
      "width": 0,
      "height": 248,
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
      "seed": 1038,
      "version": 1,
      "versionNonce": 7273,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "803f144f"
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
          248
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "property_components",
        "mode": "orbit",
        "fixedPoint": [
          0.18421052631578946,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "headless_table",
        "mode": "orbit",
        "fixedPoint": [
          0.6125,
          0.5001
        ]
      }
    },
    {
      "id": "803f144f",
      "type": "text",
      "x": 871.76,
      "y": 135.85,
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
      "seed": 1039,
      "version": 1,
      "versionNonce": 7280,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "loadRooms,\nrow actions,\nRoomCard [props]",
      "originalText": "loadRooms,\nrow actions,\nRoomCard [props]",
      "rawText": "loadRooms,\nrow actions,\nRoomCard [props]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_pr_tbl",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_tbl_pr",
      "type": "arrow",
      "x": 1165,
      "y": 284,
      "width": 0,
      "height": 248,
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
      "seed": 1040,
      "version": 1,
      "versionNonce": 7287,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "7b68d54c"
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
          -248
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "headless_table",
        "mode": "orbit",
        "fixedPoint": [
          0.90625,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "property_components",
        "mode": "orbit",
        "fixedPoint": [
          0.8026315789473685,
          0.5001
        ]
      }
    },
    {
      "id": "7b68d54c",
      "type": "text",
      "x": 1092.2,
      "y": 135.85,
      "width": 145.6,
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
      "seed": 1041,
      "version": 1,
      "versionNonce": 7294,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Calls loader, action\nand card template\n[callback]",
      "originalText": "Calls loader, action\nand card template\n[callback]",
      "rawText": "Calls loader, action\nand card template\n[callback]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_tbl_pr",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_re_ab",
      "type": "arrow",
      "x": 1555,
      "y": 36,
      "width": 0,
      "height": 248,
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
      "seed": 1042,
      "version": 1,
      "versionNonce": 7301,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "6b809359"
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
          248
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "reusable_components",
        "mode": "orbit",
        "fixedPoint": [
          0.13716814159292035,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "headless_action_button",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "6b809359",
      "type": "text",
      "x": 1485.84,
      "y": 143.9,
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
      "seed": 1043,
      "version": 1,
      "versionNonce": 7308,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Button gives action\nand look [props]",
      "originalText": "Button gives action\nand look [props]",
      "rawText": "Button gives action\nand look [props]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_re_ab",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_re_cf",
      "type": "arrow",
      "x": 1965,
      "y": 36,
      "width": 0,
      "height": 248,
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
      "seed": 1044,
      "version": 1,
      "versionNonce": 7315,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "9dec224a"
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
          248
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "reusable_components",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "headless_confirm",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "9dec224a",
      "type": "text",
      "x": 1899.48,
      "y": 143.9,
      "width": 131.04,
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
      "seed": 1045,
      "version": 1,
      "versionNonce": 7322,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Dialog gives texts\nand look [props]",
      "originalText": "Dialog gives texts\nand look [props]",
      "rawText": "Dialog gives texts\nand look [props]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_re_cf",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_re_ff",
      "type": "arrow",
      "x": 2375,
      "y": 36,
      "width": 0,
      "height": 248,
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
      "seed": 1046,
      "version": 1,
      "versionNonce": 7329,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "00da9106"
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
          248
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "reusable_components",
        "mode": "orbit",
        "fixedPoint": [
          0.8628318584070797,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "headless_form_field",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "00da9106",
      "type": "text",
      "x": 2302.2,
      "y": 143.9,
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
      "seed": 1047,
      "version": 1,
      "versionNonce": 7336,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "TextField gives rule\nand look [props]",
      "originalText": "TextField gives rule\nand look [props]",
      "rawText": "TextField gives rule\nand look [props]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_re_ff",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_t_h",
      "type": "arrow",
      "x": 840,
      "y": 426,
      "width": 0,
      "height": 168,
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
      "seed": 1048,
      "version": 1,
      "versionNonce": 7343,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "a4b36d13"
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
          168
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "headless_table",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "use_headless_table",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "a4b36d13",
      "type": "text",
      "x": 756.28,
      "y": 493.9,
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
      "seed": 1049,
      "version": 1,
      "versionNonce": 7350,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Uses state and handlers\n[hook call]",
      "originalText": "Uses state and handlers\n[hook call]",
      "rawText": "Uses state and handlers\n[hook call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_t_h",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_ab_h",
      "type": "arrow",
      "x": 1555,
      "y": 426,
      "width": 0,
      "height": 168,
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
      "seed": 1050,
      "version": 1,
      "versionNonce": 7357,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "3f8a4b03"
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
          168
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "headless_action_button",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "use_action_button",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "3f8a4b03",
      "type": "text",
      "x": 1471.28,
      "y": 493.9,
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
      "seed": 1051,
      "version": 1,
      "versionNonce": 7364,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Uses state and handlers\n[hook call]",
      "originalText": "Uses state and handlers\n[hook call]",
      "rawText": "Uses state and handlers\n[hook call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_ab_h",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_cf_h",
      "type": "arrow",
      "x": 1965,
      "y": 426,
      "width": 0,
      "height": 168,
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
      "seed": 1052,
      "version": 1,
      "versionNonce": 7371,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "8c7ddb43"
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
          168
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "headless_confirm",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "use_confirm",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "8c7ddb43",
      "type": "text",
      "x": 1881.28,
      "y": 493.9,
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
      "seed": 1053,
      "version": 1,
      "versionNonce": 7378,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Uses state and handlers\n[hook call]",
      "originalText": "Uses state and handlers\n[hook call]",
      "rawText": "Uses state and handlers\n[hook call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_cf_h",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_ff_h",
      "type": "arrow",
      "x": 2375,
      "y": 426,
      "width": 0,
      "height": 168,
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
      "seed": 1054,
      "version": 1,
      "versionNonce": 7385,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "d080c6f9"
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
          168
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "headless_form_field",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "use_form_field",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "d080c6f9",
      "type": "text",
      "x": 2291.28,
      "y": 493.9,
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
      "seed": 1055,
      "version": 1,
      "versionNonce": 7392,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Uses state and handlers\n[hook call]",
      "originalText": "Uses state and handlers\n[hook call]",
      "rawText": "Uses state and handlers\n[hook call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_ff_h",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_h_load",
      "type": "arrow",
      "x": 565,
      "y": 736,
      "width": 0,
      "height": 188,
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
      "seed": 1056,
      "version": 1,
      "versionNonce": 7399,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "37a8567f"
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
          188
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "use_headless_table",
        "mode": "orbit",
        "fixedPoint": [
          0.15625,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "use_paged_loader",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "37a8567f",
      "type": "text",
      "x": 524.96,
      "y": 813.9,
      "width": 80.08,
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
      "seed": 1057,
      "version": 1,
      "versionNonce": 7406,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Loads pages\n[hook call]",
      "originalText": "Loads pages\n[hook call]",
      "rawText": "Loads pages\n[hook call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_h_load",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_h_sel",
      "type": "arrow",
      "x": 840,
      "y": 736,
      "width": 0,
      "height": 188,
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
      "seed": 1058,
      "version": 1,
      "versionNonce": 7413,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "d6cf9135"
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
          188
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "use_headless_table",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "use_selection",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "d6cf9135",
      "type": "text",
      "x": 781.76,
      "y": 813.9,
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
      "seed": 1059,
      "version": 1,
      "versionNonce": 7420,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Tracks selection\n[hook call]",
      "originalText": "Tracks selection\n[hook call]",
      "rawText": "Tracks selection\n[hook call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_h_sel",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "r_h_poll",
      "type": "arrow",
      "x": 1115,
      "y": 736,
      "width": 0,
      "height": 188,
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
      "seed": 1060,
      "version": 1,
      "versionNonce": 7427,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "ca7d7e7a"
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
          188
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "use_headless_table",
        "mode": "orbit",
        "fixedPoint": [
          0.84375,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "use_polling",
        "mode": "orbit",
        "fixedPoint": [
          0.5,
          0.5001
        ]
      }
    },
    {
      "id": "ca7d7e7a",
      "type": "text",
      "x": 1053.12,
      "y": 813.9,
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
      "seed": 1061,
      "version": 1,
      "versionNonce": 7434,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Schedules refresh\n[hook call]",
      "originalText": "Schedules refresh\n[hook call]",
      "rawText": "Schedules refresh\n[hook call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_h_poll",
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "notes-frame",
      "type": "rectangle",
      "x": -340,
      "y": -130,
      "width": 640,
      "height": 600,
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
      "seed": 1062,
      "version": 1,
      "versionNonce": 7441,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "3a2a0d6c",
      "type": "text",
      "x": -318,
      "y": -112,
      "width": 514.8000000000001,
      "height": 310.5,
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
      "seed": 1063,
      "version": 1,
      "versionNonce": 7448,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Rules shown here (approved, PQ-59)\nH1  Headless owns behaviour and state, not markup.\nH2  No import of a service, the store, HttpUtil or a\n     feature package.\nH3  Data arrives through a load function; results leave\n     through callbacks and templates.\nH4  Names and types carry no business term.\nH5  A late answer never replaces a newer one.\nH6  A refresh keeps the selection by row ID.\nH7  Keyboard and aria attributes live in the hook, so\n     every look gets them.\n\nFE-U01 evidence\nCommon elements: Button, Label with TextField.\nBusiness components: booking list, room list.",
      "originalText": "Rules shown here (approved, PQ-59)\nH1  Headless owns behaviour and state, not markup.\nH2  No import of a service, the store, HttpUtil or a\n     feature package.\nH3  Data arrives through a load function; results leave\n     through callbacks and templates.\nH4  Names and types carry no business term.\nH5  A late answer never replaces a newer one.\nH6  A refresh keeps the selection by row ID.\nH7  Keyboard and aria attributes live in the hook, so\n     every look gets them.\n\nFE-U01 evidence\nCommon elements: Button, Label with TextField.\nBusiness components: booking list, room list.",
      "rawText": "Rules shown here (approved, PQ-59)\nH1  Headless owns behaviour and state, not markup.\nH2  No import of a service, the store, HttpUtil or a\n     feature package.\nH3  Data arrives through a load function; results leave\n     through callbacks and templates.\nH4  Names and types carry no business term.\nH5  A late answer never replaces a newer one.\nH6  A refresh keeps the selection by row ID.\nH7  Keyboard and aria attributes live in the hook, so\n     every look gets them.\n\nFE-U01 evidence\nCommon elements: Button, Label with TextField.\nBusiness components: booking list, room list.",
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
      "x": 2700,
      "y": -130,
      "width": 490,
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
      "seed": 1076,
      "version": 1,
      "versionNonce": 7539,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "0dcf3530",
      "type": "text",
      "x": 2722,
      "y": -114,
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
      "seed": 1064,
      "version": 1,
      "versionNonce": 7455,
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
      "x": 2722,
      "y": -70,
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
      "seed": 1065,
      "version": 1,
      "versionNonce": 7462,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "ed0259b0",
      "type": "text",
      "x": 2800,
      "y": -62,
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
      "seed": 1066,
      "version": 1,
      "versionNonce": 7469,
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
      "x": 2722,
      "y": -22,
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
      "seed": 1067,
      "version": 1,
      "versionNonce": 7476,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "05ccf859",
      "type": "text",
      "x": 2800,
      "y": -14,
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
      "seed": 1068,
      "version": 1,
      "versionNonce": 7483,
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
      "x": 2722,
      "y": 26,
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
      "seed": 1069,
      "version": 1,
      "versionNonce": 7490,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "0684d996",
      "type": "text",
      "x": 2800,
      "y": 34,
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
      "seed": 1070,
      "version": 1,
      "versionNonce": 7497,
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
      "x": 2722,
      "y": 86,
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
      "seed": 1071,
      "version": 1,
      "versionNonce": 7504,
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
      "id": "33505b48",
      "type": "text",
      "x": 2800,
      "y": 77,
      "width": 149.76,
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
      "seed": 1072,
      "version": 1,
      "versionNonce": 7511,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Props or hook call",
      "originalText": "Props or hook call",
      "rawText": "Props or hook call",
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
      "x": 2722,
      "y": 124,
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
      "seed": 1073,
      "version": 1,
      "versionNonce": 7518,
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
      "id": "9ee06631",
      "type": "text",
      "x": 2800,
      "y": 115,
      "width": 274.56,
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
      "seed": 1074,
      "version": 1,
      "versionNonce": 7525,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Callback to the caller's function",
      "originalText": "Callback to the caller's function",
      "rawText": "Callback to the caller's function",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true
    },
    {
      "id": "fd8ef1cd",
      "type": "text",
      "x": 2722,
      "y": 162,
      "width": 391.04,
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
      "seed": 1075,
      "version": 1,
      "versionNonce": 7532,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795600000000,
      "link": null,
      "locked": false,
      "text": "Text in [brackets] on an arrow is the channel.\nThere is no arrow to HttpUtil, State Management\nor the gateway on purpose (H2).",
      "originalText": "Text in [brackets] on an arrow is the channel.\nThere is no arrow to HttpUtil, State Management\nor the gateway on purpose (H2).",
      "rawText": "Text in [brackets] on an arrow is the channel.\nThere is no arrow to HttpUtil, State Management\nor the gateway on purpose (H2).",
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