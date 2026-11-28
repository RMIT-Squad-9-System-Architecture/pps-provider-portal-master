---

excalidraw-plugin: parsed
excalidraw-autoexport: svg
tags: [c4, excalidraw, container, frontend, pps]
aliases: [Provider Web App Container Diagram, D09 Frontend Container]

---
==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'. For more info check in plugin settings under 'Saving'


# Excalidraw Data

## Text Elements
[Container Diagram] Provider Web App ^e83ebfce

Provider Portal, Team 17. Updated 2026-11-28 - v1, approved by the team (PQ-58).
Course convention: each React module group is drawn as a container. All of them run in one browser SPA. ^ee09e339

Provider Portal [Software System] ^d80ceac2

Provider Web App [Frontend subsystem] ^e606cf1c

Accommodation Provider
[Person]
Provider account, also used
by the receptionist ^4fa15dbb

Main
[Container: React]
Root component; mounts
store and router ^d5374663

Browser Router
[Container: React Router]
Maps each URL to a
guarded page ^0a295c67

Security
[Container: React]
Page guard, session start,
refresh and logout ^d4342728

Layout
[Container: React]
Navigation, header and
notice area ^3fdfd8fc

State Management
[Container: Redux Toolkit]
Session, provider summary,
cities, notices;
in memory only ^7d1f0088

Page
[Container: React]
One page per screen,
composes components ^5d60f2bb

Assets
[Container: Static Files]
Icons, images, fonts ^4d112d6c

Business Components [Container Group] ^a1e0baca

Auth Components
[Container: React]
Register, activate, log
in, Google sign-in ^52445a14

PMS Components
[Container: React]
Subscription, sharing,
partner ratings ^1718ab31

Profile Components
[Container: React]
Profile, logo, PMS
status ^5ea5973e

Property Components
[Container: React]
Branches, rooms,
images, amenities ^0160c2ae

Discount Components
[Container: React]
Packages and room
policies ^50dfcab1

Booking Components
[Container: React]
Workflow lists, approve,
cancel, archive ^8dda9048

Rating Components
[Container: React]
Rating statistics and
reviews ^b633d36d

Utility
[Container: TypeScript]
Validation, address policy,
money, dates ^35cc3a54

Headless Components
[Container: React hooks]
Shared behaviour; no service,
no business terms ^04fd5b94

Reusable Components
[Container: React, CSS]
Styled buttons, fields,
tables, dialogs ^c91965bf

HttpUtil
[Container: Axios]
REST helper class: token
header, errors, one
safe retry ^c5768c4e

URL Config
[Container: JSON]
Backend URL read at
start-up ^cf299cee

API Gateway
[Container: Spring Cloud
Gateway]
Single REST entry of the
backend ^97aad6bb

Google Identity
[External System: SSO, OIDC]
Provider sign-in page ^25abe19a

PayPal Sandbox
[External System: payment]
Approval page of the PMS fee ^d189003f

Cloudflare R2
[External System: object
storage]
Public room images, logos ^29256640

Uses in browser
[HTTPS] ^68e662e8

Sets up routing
[render] ^c98ed741

Checks page
access [render] ^dc44ff75

Wraps pages
[render] ^dad7693e

Renders matched page
[render] ^99e2c6d1

Loads icons, fonts
[import] ^0476b6f1

Hook reads session
and notices [selector] ^f2f65ab8

Stores session
[dispatch] ^7f84eeb1

Supplies token, sends
refresh and logout
[function call] ^7dd87f41

Renders feature
components [props] ^35ceb11b

Loads images, icons
[import] ^bb75070f

Hooks read and update
shared state [selector,
dispatch] ^d0f3d1a5

Services send REST
requests [function
call] ^4db895cd

Reads backend URL
[import] ^9f06fbd0

Calls /api/v1 with JWE;
refresh cookie on /auth
[REST/HTTPS, JSON] ^10dfd83b

Validates and formats
[import] ^ebc42bd7

Passes loader, actions
and templates [props] ^cf8daa90

Uses styled elements
[props] ^3cb353d6

Uses button and
field behaviour
[hook] ^ca605590

Redirects to sign in
[HTTPS, OIDC] ^6e42e82b

Redirects to approve fee
[HTTPS] ^cb56a5b3

Loads logo [HTTPS] ^75de6167

Loads room images [HTTPS] ^cdf92f56

Rules behind this diagram (approved, PQ-58)
F1  One container per module group, as taught in W3.
F2  Feature packages (UI, hook, service) plus headless.
F3  Vite, React, TypeScript, React Router, Redux
     Toolkit, Axios.
F4  Global state holds shared data only. Page data stays
     in the feature hook.
F5  Access token in memory; one tab refreshes at a time.
F6  HttpUtil turns every error into one typed error.
F7  Headless: action button, form field, table, confirm.
F8  Headless never imports a service or a feature.
F9  Booking list polls every 15 s; no socket.
F10 Backend URL is read at start-up, not built in.

Decided 2026-11-25 (D07 E2)
Access token 15 minutes in memory, refresh token
7 days in an HttpOnly cookie.

The frontend never calls a service, Kafka or a
database. Only redirects and public images leave
the gateway path. ^ca2f73c4

Legend ^632cf1c4

Person ^0b015861

Container (module group or application) ^dd8f09a0

External / other software system ^0873f9cb

Boundary or group (dashed frame) ^2dbfddf3

Call, render or redirect ^2f2837f1

Text in [brackets] on an arrow is the channel.
Arrow points from caller to callee.
Arrow on the group = every package in it.
No stacked boxes: the modules are one SPA,
served as static files by one nginx instance. ^ca14484a

%%
## Drawing
```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin/releases/tag/2.29.4",
  "elements": [
    {
      "id": "e83ebfce",
      "type": "text",
      "x": 450,
      "y": -520,
      "width": 833.0234375,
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
      "version": 2,
      "versionNonce": 1087691664,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "[Container Diagram] Provider Web App",
      "originalText": "[Container Diagram] Provider Web App",
      "rawText": "[Container Diagram] Provider Web App",
      "fontSize": 32,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "a0",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "ee09e339",
      "type": "text",
      "x": 450,
      "y": -472,
      "width": 795.5269775390625,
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
      "version": 2,
      "versionNonce": 136602992,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Provider Portal, Team 17. Updated 2026-11-28 - v1, approved by the team (PQ-58).\nCourse convention: each React module group is drawn as a container. All of them run in one browser SPA.",
      "originalText": "Provider Portal, Team 17. Updated 2026-11-28 - v1, approved by the team (PQ-58).\nCourse convention: each React module group is drawn as a container. All of them run in one browser SPA.",
      "rawText": "Provider Portal, Team 17. Updated 2026-11-28 - v1, approved by the team (PQ-58).\nCourse convention: each React module group is drawn as a container. All of them run in one browser SPA.",
      "fontSize": 18,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "a1",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "pp_boundary",
      "type": "rectangle",
      "x": 400,
      "y": -150,
      "width": 3150,
      "height": 1740,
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
      "version": 2,
      "versionNonce": 1188227472,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "index": "a2",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "d80ceac2",
      "type": "text",
      "x": 418,
      "y": 1550.4,
      "width": 353.59173583984375,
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
      "version": 2,
      "versionNonce": 1935030128,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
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
      "autoResize": true,
      "hasTextLink": false,
      "index": "a3",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "web_boundary",
      "type": "rectangle",
      "x": 450,
      "y": -110,
      "width": 2500,
      "height": 1620,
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
      "version": 2,
      "versionNonce": 1038038928,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "index": "a4",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "e606cf1c",
      "type": "text",
      "x": 468,
      "y": 1472.7,
      "width": 383.0416259765625,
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
      "version": 2,
      "versionNonce": 2088618352,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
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
      "autoResize": true,
      "hasTextLink": false,
      "index": "a5",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "accommodation_provider-head",
      "type": "ellipse",
      "x": 1015,
      "y": -392,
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
      "seed": 1006,
      "version": 2,
      "versionNonce": 1781646736,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "index": "a6",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "accommodation_provider",
      "type": "rectangle",
      "x": 910,
      "y": -330,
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
      "seed": 1007,
      "version": 10,
      "versionNonce": 2025085296,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "4fa15dbb"
        },
        {
          "id": "r_person_main",
          "type": "arrow"
        }
      ],
      "updated": 1795602350358,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "a7",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "4fa15dbb",
      "type": "text",
      "x": 956.1840896606445,
      "y": -311.8,
      "width": 187.63182067871094,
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
      "seed": 1008,
      "version": 3,
      "versionNonce": 1486929264,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602350358,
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
      "autoResize": true,
      "hasTextLink": false,
      "index": "a8",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "main",
      "type": "rectangle",
      "x": 900,
      "y": -60,
      "width": 300,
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
        "g-main"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1009,
      "version": 6,
      "versionNonce": 1584149904,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "d5374663"
        },
        {
          "type": "arrow",
          "id": "r_main_router"
        },
        {
          "id": "r_person_main",
          "type": "arrow"
        }
      ],
      "updated": 1795602350358,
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
      "id": "d5374663",
      "type": "text",
      "x": 965.2000961303711,
      "y": -41.8,
      "width": 169.5998077392578,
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
        "g-main"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1010,
      "version": 3,
      "versionNonce": 579309424,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602350358,
      "link": null,
      "locked": false,
      "text": "Main\n[Container: React]\nRoot component; mounts\nstore and router",
      "originalText": "Main\n[Container: React]\nRoot component; mounts\nstore and router",
      "rawText": "Main\n[Container: React]\nRoot component; mounts\nstore and router",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "main",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aA",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "browser_router",
      "type": "rectangle",
      "x": 900,
      "y": 150,
      "width": 300,
      "height": 290,
      "angle": 0,
      "strokeColor": "#2E6295",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-browser_router"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1011,
      "version": 2,
      "versionNonce": 1871118192,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "0a295c67"
        },
        {
          "type": "arrow",
          "id": "r_main_router"
        },
        {
          "type": "arrow",
          "id": "r_router_sec"
        },
        {
          "type": "arrow",
          "id": "r_router_layout"
        },
        {
          "type": "arrow",
          "id": "r_router_page"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "aB",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "0a295c67",
      "type": "text",
      "x": 962.6321105957031,
      "y": 258.2,
      "width": 174.73577880859375,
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
        "g-browser_router"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1012,
      "version": 2,
      "versionNonce": 1878978448,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Browser Router\n[Container: React Router]\nMaps each URL to a\nguarded page",
      "originalText": "Browser Router\n[Container: React Router]\nMaps each URL to a\nguarded page",
      "rawText": "Browser Router\n[Container: React Router]\nMaps each URL to a\nguarded page",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "browser_router",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aC",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "security",
      "type": "rectangle",
      "x": 1380,
      "y": 150,
      "width": 300,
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
        "g-security"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1013,
      "version": 2,
      "versionNonce": 1196790128,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "d4342728"
        },
        {
          "type": "arrow",
          "id": "r_router_sec"
        },
        {
          "type": "arrow",
          "id": "r_sec_state"
        },
        {
          "type": "arrow",
          "id": "r_sec_http"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "aD",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "d4342728",
      "type": "text",
      "x": 1441.6160888671875,
      "y": 168.2,
      "width": 176.767822265625,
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
        "g-security"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1014,
      "version": 2,
      "versionNonce": 798653840,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Security\n[Container: React]\nPage guard, session start,\nrefresh and logout",
      "originalText": "Security\n[Container: React]\nPage guard, session start,\nrefresh and logout",
      "rawText": "Security\n[Container: React]\nPage guard, session start,\nrefresh and logout",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "security",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aE",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "layout",
      "type": "rectangle",
      "x": 1380,
      "y": 330,
      "width": 300,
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
        "g-layout"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1015,
      "version": 2,
      "versionNonce": 193061744,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "3fdfd8fc"
        },
        {
          "type": "arrow",
          "id": "r_router_layout"
        },
        {
          "type": "arrow",
          "id": "r_layout_assets"
        },
        {
          "type": "arrow",
          "id": "r_layout_state"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "aF",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "3fdfd8fc",
      "type": "text",
      "x": 1450.304084777832,
      "y": 348.2,
      "width": 159.39183044433594,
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
        "g-layout"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1016,
      "version": 2,
      "versionNonce": 1351895952,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Layout\n[Container: React]\nNavigation, header and\nnotice area",
      "originalText": "Layout\n[Container: React]\nNavigation, header and\nnotice area",
      "rawText": "Layout\n[Container: React]\nNavigation, header and\nnotice area",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "layout",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aG",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "state_management",
      "type": "rectangle",
      "x": 1960,
      "y": 290,
      "width": 300,
      "height": 180,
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
      "seed": 1017,
      "version": 2,
      "versionNonce": 1783887216,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "7d1f0088"
        },
        {
          "type": "arrow",
          "id": "r_layout_state"
        },
        {
          "type": "arrow",
          "id": "r_sec_state"
        },
        {
          "type": "arrow",
          "id": "r_biz_state"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "aH",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "7d1f0088",
      "type": "text",
      "x": 2014.2800903320312,
      "y": 334,
      "width": 191.4398193359375,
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
        "g-state_management"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1018,
      "version": 3,
      "versionNonce": 1159012752,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261119,
      "link": null,
      "locked": false,
      "text": "State Management\n[Container: Redux Toolkit]\nSession, provider summary,\ncities, notices;\nin memory only",
      "originalText": "State Management\n[Container: Redux Toolkit]\nSession, provider summary,\ncities, notices;\nin memory only",
      "rawText": "State Management\n[Container: Redux Toolkit]\nSession, provider summary,\ncities, notices;\nin memory only",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "state_management",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aI",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "page",
      "type": "rectangle",
      "x": 900,
      "y": 560,
      "width": 300,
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
        "g-page"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1019,
      "version": 2,
      "versionNonce": 152291184,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "5d60f2bb"
        },
        {
          "type": "arrow",
          "id": "r_router_page"
        },
        {
          "type": "arrow",
          "id": "r_page_biz"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "aJ",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "5d60f2bb",
      "type": "text",
      "x": 973.4720764160156,
      "y": 578.2,
      "width": 153.05584716796875,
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
        "g-page"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1020,
      "version": 2,
      "versionNonce": 411215760,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Page\n[Container: React]\nOne page per screen,\ncomposes components",
      "originalText": "Page\n[Container: React]\nOne page per screen,\ncomposes components",
      "rawText": "Page\n[Container: React]\nOne page per screen,\ncomposes components",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "page",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aK",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "assets",
      "type": "rectangle",
      "x": 1400,
      "y": 530,
      "width": 260,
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
        "g-assets"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1021,
      "version": 2,
      "versionNonce": 604592496,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "4d112d6c"
        },
        {
          "type": "arrow",
          "id": "r_layout_assets"
        },
        {
          "type": "arrow",
          "id": "r_biz_assets"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "aL",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "4d112d6c",
      "type": "text",
      "x": 1449.4161071777344,
      "y": 552.4,
      "width": 161.16778564453125,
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
        "g-assets"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1022,
      "version": 2,
      "versionNonce": 2129081744,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Assets\n[Container: Static Files]\nIcons, images, fonts",
      "originalText": "Assets\n[Container: Static Files]\nIcons, images, fonts",
      "rawText": "Assets\n[Container: Static Files]\nIcons, images, fonts",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "assets",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aM",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "business_components",
      "type": "rectangle",
      "x": 500,
      "y": 800,
      "width": 1874,
      "height": 250,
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
      "seed": 1023,
      "version": 2,
      "versionNonce": 779922288,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "arrow",
          "id": "r_page_biz"
        },
        {
          "type": "arrow",
          "id": "r_biz_assets"
        },
        {
          "type": "arrow",
          "id": "r_biz_state"
        },
        {
          "type": "arrow",
          "id": "r_biz_http"
        },
        {
          "type": "arrow",
          "id": "r_biz_util"
        },
        {
          "type": "arrow",
          "id": "r_biz_headless"
        },
        {
          "type": "arrow",
          "id": "r_biz_reuse"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "aN",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "a1e0baca",
      "type": "text",
      "x": 518,
      "y": 1017.3,
      "width": 311.6336975097656,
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
      "seed": 1024,
      "version": 2,
      "versionNonce": 92930960,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Business Components [Container Group]",
      "originalText": "Business Components [Container Group]",
      "rawText": "Business Components [Container Group]",
      "fontSize": 18,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aO",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "auth_components",
      "type": "rectangle",
      "x": 520,
      "y": 830,
      "width": 250,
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
        "g-auth_components"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1025,
      "version": 2,
      "versionNonce": 1924513136,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "52445a14"
        },
        {
          "type": "arrow",
          "id": "r_auth_google"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "aP",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "52445a14",
      "type": "text",
      "x": 570.3920974731445,
      "y": 868.2,
      "width": 149.21580505371094,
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
        "g-auth_components"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1026,
      "version": 2,
      "versionNonce": 178459024,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Auth Components\n[Container: React]\nRegister, activate, log\nin, Google sign-in",
      "originalText": "Auth Components\n[Container: React]\nRegister, activate, log\nin, Google sign-in",
      "rawText": "Auth Components\n[Container: React]\nRegister, activate, log\nin, Google sign-in",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "auth_components",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aQ",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "pms_components",
      "type": "rectangle",
      "x": 784,
      "y": 830,
      "width": 250,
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
        "g-pms_components"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1027,
      "version": 2,
      "versionNonce": 838635376,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "1718ab31"
        },
        {
          "type": "arrow",
          "id": "r_pms_paypal"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "aR",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "1718ab31",
      "type": "text",
      "x": 833.8000717163086,
      "y": 868.2,
      "width": 150.3998565673828,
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
        "g-pms_components"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1028,
      "version": 2,
      "versionNonce": 1701470096,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "PMS Components\n[Container: React]\nSubscription, sharing,\npartner ratings",
      "originalText": "PMS Components\n[Container: React]\nSubscription, sharing,\npartner ratings",
      "rawText": "PMS Components\n[Container: React]\nSubscription, sharing,\npartner ratings",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "pms_components",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aS",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "profile_components",
      "type": "rectangle",
      "x": 1048,
      "y": 830,
      "width": 250,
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
        "g-profile_components"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1029,
      "version": 2,
      "versionNonce": 1150886256,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "5ea5973e"
        },
        {
          "type": "arrow",
          "id": "r_profile_r2"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "aT",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "5ea5973e",
      "type": "text",
      "x": 1105.7280654907227,
      "y": 868.2,
      "width": 134.5438690185547,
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
        "g-profile_components"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1030,
      "version": 2,
      "versionNonce": 1175973264,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Profile Components\n[Container: React]\nProfile, logo, PMS\nstatus",
      "originalText": "Profile Components\n[Container: React]\nProfile, logo, PMS\nstatus",
      "rawText": "Profile Components\n[Container: React]\nProfile, logo, PMS\nstatus",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "profile_components",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aU",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "property_components",
      "type": "rectangle",
      "x": 1312,
      "y": 830,
      "width": 250,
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
        "g-property_components"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1031,
      "version": 2,
      "versionNonce": 970158960,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "0160c2ae"
        },
        {
          "type": "arrow",
          "id": "r_property_r2"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "aV",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "0160c2ae",
      "type": "text",
      "x": 1362.2400741577148,
      "y": 868.2,
      "width": 149.5198516845703,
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
        "g-property_components"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1032,
      "version": 2,
      "versionNonce": 367246224,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Property Components\n[Container: React]\nBranches, rooms,\nimages, amenities",
      "originalText": "Property Components\n[Container: React]\nBranches, rooms,\nimages, amenities",
      "rawText": "Property Components\n[Container: React]\nBranches, rooms,\nimages, amenities",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "property_components",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aW",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "discount_components",
      "type": "rectangle",
      "x": 1576,
      "y": 830,
      "width": 250,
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
        "g-discount_components"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1033,
      "version": 2,
      "versionNonce": 2012448112,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "50dfcab1"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "aX",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "50dfcab1",
      "type": "text",
      "x": 1626.8960723876953,
      "y": 868.2,
      "width": 148.20785522460938,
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
        "g-discount_components"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1034,
      "version": 2,
      "versionNonce": 1459997072,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Discount Components\n[Container: React]\nPackages and room\npolicies",
      "originalText": "Discount Components\n[Container: React]\nPackages and room\npolicies",
      "rawText": "Discount Components\n[Container: React]\nPackages and room\npolicies",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "discount_components",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aY",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "booking_components",
      "type": "rectangle",
      "x": 1840,
      "y": 830,
      "width": 250,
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
        "g-booking_components"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1035,
      "version": 2,
      "versionNonce": 1547786096,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "8dda9048"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "aZ",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "8dda9048",
      "type": "text",
      "x": 1879.824089050293,
      "y": 868.2,
      "width": 170.35182189941406,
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
        "g-booking_components"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1036,
      "version": 2,
      "versionNonce": 79042448,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Booking Components\n[Container: React]\nWorkflow lists, approve,\ncancel, archive",
      "originalText": "Booking Components\n[Container: React]\nWorkflow lists, approve,\ncancel, archive",
      "rawText": "Booking Components\n[Container: React]\nWorkflow lists, approve,\ncancel, archive",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "booking_components",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aa",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "rating_components",
      "type": "rectangle",
      "x": 2104,
      "y": 830,
      "width": 250,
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
        "g-rating_components"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1037,
      "version": 2,
      "versionNonce": 1527048560,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "b633d36d"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "ab",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "b633d36d",
      "type": "text",
      "x": 2158.880081176758,
      "y": 868.2,
      "width": 140.23983764648438,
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
        "g-rating_components"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1038,
      "version": 2,
      "versionNonce": 1932305808,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Rating Components\n[Container: React]\nRating statistics and\nreviews",
      "originalText": "Rating Components\n[Container: React]\nRating statistics and\nreviews",
      "rawText": "Rating Components\n[Container: React]\nRating statistics and\nreviews",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "rating_components",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "ac",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "utility",
      "type": "rectangle",
      "x": 1360,
      "y": 1330,
      "width": 260,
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
        "g-utility"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1039,
      "version": 2,
      "versionNonce": 528890736,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "35cc3a54"
        },
        {
          "type": "arrow",
          "id": "r_biz_util"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "ad",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "35cc3a54",
      "type": "text",
      "x": 1398.288101196289,
      "y": 1348.2,
      "width": 183.42379760742188,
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
      "seed": 1040,
      "version": 2,
      "versionNonce": 799110032,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Utility\n[Container: TypeScript]\nValidation, address policy,\nmoney, dates",
      "originalText": "Utility\n[Container: TypeScript]\nValidation, address policy,\nmoney, dates",
      "rawText": "Utility\n[Container: TypeScript]\nValidation, address policy,\nmoney, dates",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "utility",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "ae",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "headless_components",
      "type": "rectangle",
      "x": 1700,
      "y": 1330,
      "width": 320,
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
        "g-headless_components"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1041,
      "version": 2,
      "versionNonce": 739069296,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "04fd5b94"
        },
        {
          "type": "arrow",
          "id": "r_biz_headless"
        },
        {
          "type": "arrow",
          "id": "r_reuse_headless"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "af",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "04fd5b94",
      "type": "text",
      "x": 1759.8961029052734,
      "y": 1348.2,
      "width": 200.20779418945312,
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
      "seed": 1042,
      "version": 2,
      "versionNonce": 1615626640,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Headless Components\n[Container: React hooks]\nShared behaviour; no service,\nno business terms",
      "originalText": "Headless Components\n[Container: React hooks]\nShared behaviour; no service,\nno business terms",
      "rawText": "Headless Components\n[Container: React hooks]\nShared behaviour; no service,\nno business terms",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "headless_components",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "ag",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "reusable_components",
      "type": "rectangle",
      "x": 2230,
      "y": 1330,
      "width": 300,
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
      "seed": 1043,
      "version": 2,
      "versionNonce": 2044862320,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "c91965bf"
        },
        {
          "type": "arrow",
          "id": "r_biz_reuse"
        },
        {
          "type": "arrow",
          "id": "r_reuse_headless"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "ah",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "c91965bf",
      "type": "text",
      "x": 2300.384101867676,
      "y": 1348.2,
      "width": 159.23179626464844,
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
      "seed": 1044,
      "version": 2,
      "versionNonce": 610652048,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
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
      "autoResize": true,
      "hasTextLink": false,
      "index": "ai",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "http_util",
      "type": "rectangle",
      "x": 2630,
      "y": 830,
      "width": 280,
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
        "g-http_util"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1045,
      "version": 2,
      "versionNonce": 424456560,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "c5768c4e"
        },
        {
          "type": "arrow",
          "id": "r_sec_http"
        },
        {
          "type": "arrow",
          "id": "r_biz_http"
        },
        {
          "type": "arrow",
          "id": "r_http_url"
        },
        {
          "type": "arrow",
          "id": "r_http_gw"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "aj",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "c5768c4e",
      "type": "text",
      "x": 2688.4801025390625,
      "y": 859,
      "width": 163.039794921875,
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
        "g-http_util"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1046,
      "version": 2,
      "versionNonce": 1948605840,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "HttpUtil\n[Container: Axios]\nREST helper class: token\nheader, errors, one\nsafe retry",
      "originalText": "HttpUtil\n[Container: Axios]\nREST helper class: token\nheader, errors, one\nsafe retry",
      "rawText": "HttpUtil\n[Container: Axios]\nREST helper class: token\nheader, errors, one\nsafe retry",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "http_util",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "ak",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "url_config",
      "type": "rectangle",
      "x": 2630,
      "y": 1180,
      "width": 280,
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
        "g-url_config"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1047,
      "version": 2,
      "versionNonce": 1368720240,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "cf299cee"
        },
        {
          "type": "arrow",
          "id": "r_http_url"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "al",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "cf299cee",
      "type": "text",
      "x": 2700.328079223633,
      "y": 1198.2,
      "width": 139.34384155273438,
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
        "g-url_config"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1048,
      "version": 2,
      "versionNonce": 12790672,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "URL Config\n[Container: JSON]\nBackend URL read at\nstart-up",
      "originalText": "URL Config\n[Container: JSON]\nBackend URL read at\nstart-up",
      "rawText": "URL Config\n[Container: JSON]\nBackend URL read at\nstart-up",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "url_config",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "am",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "api_gateway",
      "type": "rectangle",
      "x": 3220,
      "y": 830,
      "width": 290,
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
      "seed": 1049,
      "version": 2,
      "versionNonce": 1090721136,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "97aad6bb"
        },
        {
          "type": "arrow",
          "id": "r_http_gw"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "an",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "97aad6bb",
      "type": "text",
      "x": 3280.752082824707,
      "y": 859,
      "width": 168.49583435058594,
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
      "seed": 1050,
      "version": 2,
      "versionNonce": 343357840,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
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
      "autoResize": true,
      "hasTextLink": false,
      "index": "ao",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "google_identity",
      "type": "rectangle",
      "x": -30,
      "y": 845,
      "width": 280,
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
        "g-google_identity"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1051,
      "version": 2,
      "versionNonce": 2094983024,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "25abe19a"
        },
        {
          "type": "arrow",
          "id": "r_auth_google"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "ap",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "25abe19a",
      "type": "text",
      "x": 7.792137145996094,
      "y": 877.4,
      "width": 204.4157257080078,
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
        "g-google_identity"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1052,
      "version": 3,
      "versionNonce": 1755116432,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261123,
      "link": null,
      "locked": false,
      "text": "Google Identity\n[External System: SSO, OIDC]\nProvider sign-in page",
      "originalText": "Google Identity\n[External System: SSO, OIDC]\nProvider sign-in page",
      "rawText": "Google Identity\n[External System: SSO, OIDC]\nProvider sign-in page",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "google_identity",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aq",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "payment_gateway",
      "type": "rectangle",
      "x": -30,
      "y": 1030,
      "width": 280,
      "height": 110,
      "angle": 0,
      "strokeColor": "#6B6B6B",
      "backgroundColor": "#999999",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [
        "g-payment_gateway"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1053,
      "version": 2,
      "versionNonce": 829454704,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "d189003f"
        },
        {
          "type": "arrow",
          "id": "r_pms_paypal"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "ar",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "d189003f",
      "type": "text",
      "x": 9.432106018066406,
      "y": 1057.4,
      "width": 201.1357879638672,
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
        "g-payment_gateway"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1054,
      "version": 3,
      "versionNonce": 1842872720,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261123,
      "link": null,
      "locked": false,
      "text": "PayPal Sandbox\n[External System: payment]\nApproval page of the PMS fee",
      "originalText": "PayPal Sandbox\n[External System: payment]\nApproval page of the PMS fee",
      "rawText": "PayPal Sandbox\n[External System: payment]\nApproval page of the PMS fee",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "payment_gateway",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "as",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "object_storage",
      "type": "rectangle",
      "x": -30,
      "y": 1200,
      "width": 280,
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
        "g-object_storage"
      ],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 1055,
      "version": 2,
      "versionNonce": 1107282800,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "29256640"
        },
        {
          "type": "arrow",
          "id": "r_profile_r2"
        },
        {
          "type": "arrow",
          "id": "r_property_r2"
        }
      ],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "customData": {
        "legacyTextWrap": true
      },
      "index": "at",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "29256640",
      "type": "text",
      "x": 22.19208526611328,
      "y": 1223.2,
      "width": 175.61582946777344,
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
        "g-object_storage"
      ],
      "frameId": null,
      "roundness": null,
      "seed": 1056,
      "version": 2,
      "versionNonce": 927523728,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Cloudflare R2\n[External System: object\nstorage]\nPublic room images, logos",
      "originalText": "Cloudflare R2\n[External System: object\nstorage]\nPublic room images, logos",
      "rawText": "Cloudflare R2\n[External System: object\nstorage]\nPublic room images, logos",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "object_storage",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "au",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_person_main",
      "type": "arrow",
      "x": 1050.0613259545976,
      "y": -214,
      "width": 0.46322254692495335,
      "height": 148,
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
      "version": 279,
      "versionNonce": 902278000,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "68e662e8"
        }
      ],
      "updated": 1795602350358,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0.46322254692495335,
          83.39851971539025
        ],
        [
          0.010702781870577383,
          148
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
        "elementId": "main",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "av",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "68e662e8",
      "type": "text",
      "x": 1003.4356202788663,
      "y": -146.70148028460974,
      "width": 94.1778564453125,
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
      "version": 5,
      "versionNonce": 1808015728,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602350359,
      "link": null,
      "locked": false,
      "text": "Uses in browser\n[HTTPS]",
      "originalText": "Uses in browser\n[HTTPS]",
      "rawText": "Uses in browser\n[HTTPS]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_person_main",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "aw",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_main_router",
      "type": "arrow",
      "x": 1050.03,
      "y": 56,
      "width": 2.2737367544323206e-13,
      "height": 88,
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
      "version": 3,
      "versionNonce": 1510715792,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "c98ed741"
        }
      ],
      "updated": 1795602261117,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          -2.2737367544323206e-13,
          88
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "main",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "browser_router",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "ax",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "c98ed741",
      "type": "text",
      "x": 1004.7030639648436,
      "y": 83.9,
      "width": 90.5938720703125,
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
      "version": 2,
      "versionNonce": 485572496,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Sets up routing\n[render]",
      "originalText": "Sets up routing\n[render]",
      "rawText": "Sets up routing\n[render]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_main_router",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "ay",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_router_sec",
      "type": "arrow",
      "x": 1206,
      "y": 205.0035743125,
      "width": 168,
      "height": 0.0038499999999714873,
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
      "version": 3,
      "versionNonce": 2126446480,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "dc44ff75"
        }
      ],
      "updated": 1795602261117,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          168,
          0.0038499999999714873
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "browser_router",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.1896551724137931
        ]
      },
      "endBinding": {
        "elementId": "security",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "az",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "dc44ff75",
      "type": "text",
      "x": 1243.8770751953125,
      "y": 188.9,
      "width": 92.245849609375,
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
      "version": 2,
      "versionNonce": 700632464,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Checks page\naccess [render]",
      "originalText": "Checks page\naccess [render]",
      "rawText": "Checks page\naccess [render]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_router_sec",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b00",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_router_layout",
      "type": "arrow",
      "x": 1206,
      "y": 385.00357431249995,
      "width": 168,
      "height": 0.0038500000000567525,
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
      "version": 3,
      "versionNonce": 198741392,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "dad7693e"
        }
      ],
      "updated": 1795602261118,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          168,
          0.0038500000000567525
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "browser_router",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.8103448275862069
        ]
      },
      "endBinding": {
        "elementId": "layout",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b01",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "dad7693e",
      "type": "text",
      "x": 1250.9190521240234,
      "y": 368.9,
      "width": 78.16189575195312,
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
      "version": 2,
      "versionNonce": 20093840,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Wraps pages\n[render]",
      "originalText": "Wraps pages\n[render]",
      "rawText": "Wraps pages\n[render]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_router_layout",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b02",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_router_page",
      "type": "arrow",
      "x": 1050.03,
      "y": 446,
      "width": 0,
      "height": 108,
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
      "version": 3,
      "versionNonce": 445668240,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "99e2c6d1"
        }
      ],
      "updated": 1795602261118,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          108
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "browser_router",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "page",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b03",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "99e2c6d1",
      "type": "text",
      "x": 982.6390991210938,
      "y": 483.9,
      "width": 134.7218017578125,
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
      "version": 2,
      "versionNonce": 897100176,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Renders matched page\n[render]",
      "originalText": "Renders matched page\n[render]",
      "rawText": "Renders matched page\n[render]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_router_page",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b04",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_layout_assets",
      "type": "arrow",
      "x": 1530.0287489371742,
      "y": 446.00000000000006,
      "width": 0.0016000082052869402,
      "height": 77.99999999999983,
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
      "version": 3,
      "versionNonce": 60638608,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "0476b6f1"
        }
      ],
      "updated": 1795602261118,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          -0.0016000082052869402,
          77.99999999999983
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "layout",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "assets",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b05",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "0476b6f1",
      "type": "text",
      "x": 1476.772087097168,
      "y": 468.9,
      "width": 106.45582580566406,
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
      "version": 2,
      "versionNonce": 1372387216,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Loads icons, fonts\n[import]",
      "originalText": "Loads icons, fonts\n[import]",
      "rawText": "Loads icons, fonts\n[import]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_layout_assets",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b06",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_layout_state",
      "type": "arrow",
      "x": 1686.0000000000002,
      "y": 385.00804194827583,
      "width": 267.99999999999955,
      "height": 0.005082758620687855,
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
      "version": 3,
      "versionNonce": 687739792,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "f2f65ab8"
        }
      ],
      "updated": 1795602261119,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          267.99999999999955,
          -0.005082758620687855
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "layout",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "state_management",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5277777777777778
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b07",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "f2f65ab8",
      "type": "text",
      "x": 1755.3271026611328,
      "y": 368.9,
      "width": 129.34579467773438,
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
      "seed": 1070,
      "version": 2,
      "versionNonce": 979862928,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Hook reads session\nand notices [selector]",
      "originalText": "Hook reads session\nand notices [selector]",
      "rawText": "Hook reads session\nand notices [selector]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_layout_state",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b08",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_sec_state",
      "type": "arrow",
      "x": 1685.9999999999998,
      "y": 230,
      "width": 424.01079870415583,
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
      "seed": 1071,
      "version": 3,
      "versionNonce": 1562274192,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "7f84eeb1"
        }
      ],
      "updated": 1795602261118,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          174.00000000000023,
          0
        ],
        [
          424.0000000000002,
          0
        ],
        [
          424.01079870415583,
          54
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "security",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.7272727272727273
        ]
      },
      "endBinding": {
        "elementId": "state_management",
        "mode": "orbit",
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
      "id": "7f84eeb1",
      "type": "text",
      "x": 1942.2650756835938,
      "y": 213.9,
      "width": 85.4698486328125,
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
      "version": 2,
      "versionNonce": 209736592,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Stores session\n[dispatch]",
      "originalText": "Stores session\n[dispatch]",
      "rawText": "Stores session\n[dispatch]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_sec_state",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0A",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_sec_http",
      "type": "arrow",
      "x": 1686,
      "y": 179.99999999999997,
      "width": 1084.0226627295506,
      "height": 644,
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
      "version": 3,
      "versionNonce": 2126165904,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "7dd87f41"
        }
      ],
      "updated": 1795602261118,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          1084,
          2.842170943040401e-14
        ],
        [
          1084,
          300
        ],
        [
          1084.0226627295506,
          644
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "security",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.2727272727272727
        ]
      },
      "endBinding": {
        "elementId": "http_util",
        "mode": "orbit",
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
      "id": "7dd87f41",
      "type": "text",
      "x": 2705.089111328125,
      "y": 305.85,
      "width": 129.82177734375,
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
      "version": 2,
      "versionNonce": 2119131536,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Supplies token, sends\nrefresh and logout\n[function call]",
      "originalText": "Supplies token, sends\nrefresh and logout\n[function call]",
      "rawText": "Supplies token, sends\nrefresh and logout\n[function call]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_sec_http",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0C",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_page_biz",
      "type": "arrow",
      "x": 1050.0240981052466,
      "y": 675.9999999999999,
      "width": 0.011418839148745974,
      "height": 118.00000000000023,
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
      "version": 3,
      "versionNonce": 2001075600,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "35ceb11b"
        }
      ],
      "updated": 1795602261120,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          -0.011418839148745974,
          118.00000000000023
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
          0.5001,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "business_components",
        "mode": "orbit",
        "fixedPoint": [
          0.2934898612593383,
          0.5001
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
      "id": "35ceb11b",
      "type": "text",
      "x": 989.6180801391602,
      "y": 718.9,
      "width": 120.76383972167969,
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
      "seed": 1076,
      "version": 2,
      "versionNonce": 1057795984,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Renders feature\ncomponents [props]",
      "originalText": "Renders feature\ncomponents [props]",
      "rawText": "Renders feature\ncomponents [props]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_page_biz",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0E",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_biz_assets",
      "type": "arrow",
      "x": 1530.0098739185253,
      "y": 793.9999999999999,
      "width": 0.011906728693247715,
      "height": 157.9999999999999,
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
      "version": 3,
      "versionNonce": 382716816,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "bb75070f"
        }
      ],
      "updated": 1795602261120,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0.011906728693247715,
          -157.9999999999999
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "business_components",
        "mode": "orbit",
        "fixedPoint": [
          0.5496264674493063,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "assets",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b0F",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "bb75070f",
      "type": "text",
      "x": 1471.1860885620117,
      "y": 698.9,
      "width": 117.62782287597656,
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
      "version": 2,
      "versionNonce": 1458584976,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Loads images, icons\n[import]",
      "originalText": "Loads images, icons\n[import]",
      "rawText": "Loads images, icons\n[import]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_biz_assets",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0G",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_biz_state",
      "type": "arrow",
      "x": 2110.007212292686,
      "y": 794,
      "width": 0.017504362329418655,
      "height": 318,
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
      "version": 3,
      "versionNonce": 656043920,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "d0f3d1a5"
        }
      ],
      "updated": 1795602261120,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0.017504362329418655,
          -318
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "business_components",
        "mode": "orbit",
        "fixedPoint": [
          0.8591248665955176,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "state_management",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b0H",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "d0f3d1a5",
      "type": "text",
      "x": 2041.2111053466797,
      "y": 610.85,
      "width": 137.57778930664062,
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
      "version": 2,
      "versionNonce": 120720272,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Hooks read and update\nshared state [selector,\ndispatch]",
      "originalText": "Hooks read and update\nshared state [selector,\ndispatch]",
      "rawText": "Hooks read and update\nshared state [selector,\ndispatch]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_biz_state",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0I",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_biz_http",
      "type": "arrow",
      "x": 2379.9999999999995,
      "y": 905.0106105628835,
      "width": 244.00000000000045,
      "height": 0.0027460147897500065,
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
      "version": 3,
      "versionNonce": 642861456,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "4db895cd"
        }
      ],
      "updated": 1795602261122,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          244.00000000000045,
          0.0027460147897500065
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "business_components",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.42
        ]
      },
      "endBinding": {
        "elementId": "http_util",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b0J",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "4db895cd",
      "type": "text",
      "x": 2445.2230911254883,
      "y": 880.85,
      "width": 113.55381774902344,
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
      "version": 2,
      "versionNonce": 705304976,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Services send REST\nrequests [function\ncall]",
      "originalText": "Services send REST\nrequests [function\ncall]",
      "rawText": "Services send REST\nrequests [function\ncall]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_biz_http",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0K",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_http_url",
      "type": "arrow",
      "x": 2770.028,
      "y": 986,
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
      "seed": 1083,
      "version": 3,
      "versionNonce": 1586599824,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "9f06fbd0"
        }
      ],
      "updated": 1795602261122,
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
        "elementId": "http_util",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "url_config",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b0L",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "9f06fbd0",
      "type": "text",
      "x": 2712.5580825805664,
      "y": 1063.9,
      "width": 114.88383483886719,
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
      "version": 2,
      "versionNonce": 313550736,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Reads backend URL\n[import]",
      "originalText": "Reads backend URL\n[import]",
      "rawText": "Reads backend URL\n[import]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_http_url",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0M",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_http_gw",
      "type": "arrow",
      "x": 2916,
      "y": 905.0150000000001,
      "width": 297.99999999999955,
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
      "seed": 1085,
      "version": 3,
      "versionNonce": 93857168,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "10dfd83b"
        }
      ],
      "updated": 1795602261123,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          297.99999999999955,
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
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "api_gateway",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b0N",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "10dfd83b",
      "type": "text",
      "x": 2994.0690994262695,
      "y": 880.85,
      "width": 141.86180114746094,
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
      "seed": 1086,
      "version": 2,
      "versionNonce": 1834808720,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Calls /api/v1 with JWE;\nrefresh cookie on /auth\n[REST/HTTPS, JSON]",
      "originalText": "Calls /api/v1 with JWE;\nrefresh cookie on /auth\n[REST/HTTPS, JSON]",
      "rawText": "Calls /api/v1 with JWE;\nrefresh cookie on /auth\n[REST/HTTPS, JSON]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_http_gw",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0O",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_biz_util",
      "type": "arrow",
      "x": 1509.9999999999998,
      "y": 1056,
      "width": 2.2737367544323206e-13,
      "height": 267.9999999999998,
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
      "seed": 1087,
      "version": 3,
      "versionNonce": 2075038096,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "ebc42bd7"
        }
      ],
      "updated": 1795602261121,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          2.2737367544323206e-13,
          267.9999999999998
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "business_components",
        "mode": "orbit",
        "fixedPoint": [
          0.5389541088580576,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "utility",
        "mode": "orbit",
        "fixedPoint": [
          0.5769230769230769,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b0P",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "ebc42bd7",
      "type": "text",
      "x": 1443.7450942993164,
      "y": 1173.9,
      "width": 132.5098114013672,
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
      "seed": 1088,
      "version": 2,
      "versionNonce": 524796816,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Validates and formats\n[import]",
      "originalText": "Validates and formats\n[import]",
      "rawText": "Validates and formats\n[import]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_biz_util",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0Q",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_biz_headless",
      "type": "arrow",
      "x": 1860.0091115816567,
      "y": 1056,
      "width": 0.018644045688233746,
      "height": 268.0000000000002,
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
      "seed": 1089,
      "version": 3,
      "versionNonce": 688250768,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "cf8daa90"
        }
      ],
      "updated": 1795602261121,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0.018644045688233746,
          268.0000000000002
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "business_components",
        "mode": "orbit",
        "fixedPoint": [
          0.7257203842049093,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "headless_components",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b0R",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "cf8daa90",
      "type": "text",
      "x": 1793.2340927124023,
      "y": 1173.9,
      "width": 133.5318145751953,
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
      "version": 2,
      "versionNonce": 648597904,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Passes loader, actions\nand templates [props]",
      "originalText": "Passes loader, actions\nand templates [props]",
      "rawText": "Passes loader, actions\nand templates [props]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_biz_headless",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0S",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_biz_reuse",
      "type": "arrow",
      "x": 2300,
      "y": 1056,
      "width": 0,
      "height": 268.0000000000002,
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
      "seed": 1091,
      "version": 3,
      "versionNonce": 1218395024,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "3cb353d6"
        }
      ],
      "updated": 1795602261122,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          0,
          268.0000000000002
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "business_components",
        "mode": "orbit",
        "fixedPoint": [
          0.96051227321238,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "reusable_components",
        "mode": "orbit",
        "fixedPoint": [
          0.23333333333333334,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b0T",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "3cb353d6",
      "type": "text",
      "x": 2237.315101623535,
      "y": 1173.9,
      "width": 125.36979675292969,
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
      "seed": 1092,
      "version": 2,
      "versionNonce": 2058887056,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Uses styled elements\n[props]",
      "originalText": "Uses styled elements\n[props]",
      "rawText": "Uses styled elements\n[props]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_biz_reuse",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0U",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_reuse_headless",
      "type": "arrow",
      "x": 2224,
      "y": 1385.011,
      "width": 198,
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
      "seed": 1093,
      "version": 3,
      "versionNonce": 172191120,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "ca605590"
        }
      ],
      "updated": 1795602261121,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          -198,
          0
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
          0.5001,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "headless_components",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b0V",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "ca605590",
      "type": "text",
      "x": 2076.7910690307617,
      "y": 1360.85,
      "width": 96.41786193847656,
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
      "seed": 1094,
      "version": 2,
      "versionNonce": 1806544272,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Uses button and\nfield behaviour\n[hook]",
      "originalText": "Uses button and\nfield behaviour\n[hook]",
      "rawText": "Uses button and\nfield behaviour\n[hook]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_reuse_headless",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0W",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_auth_google",
      "type": "arrow",
      "x": 513.9999999999999,
      "y": 905.0142652762538,
      "width": 257.9999999999999,
      "height": 0.0014467370845068217,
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
      "seed": 1095,
      "version": 3,
      "versionNonce": 2146425232,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "6e42e82b"
        }
      ],
      "updated": 1795602261120,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          -257.9999999999999,
          -0.0014467370845068217
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "auth_components",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "google_identity",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b0X",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "6e42e82b",
      "type": "text",
      "x": 328.3210983276367,
      "y": 888.9,
      "width": 113.35780334472656,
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
      "seed": 1096,
      "version": 2,
      "versionNonce": 46234512,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Redirects to sign in\n[HTTPS, OIDC]",
      "originalText": "Redirects to sign in\n[HTTPS, OIDC]",
      "rawText": "Redirects to sign in\n[HTTPS, OIDC]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_auth_google",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0Y",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_pms_paypal",
      "type": "arrow",
      "x": 909.013751145929,
      "y": 986.0000000000001,
      "width": 653.013751145929,
      "height": 99.0068825454133,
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
      "seed": 1097,
      "version": 3,
      "versionNonce": 635316112,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "cb56a5b3"
        }
      ],
      "updated": 1795602261121,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          -0.013751145928949882,
          98.99999999999989
        ],
        [
          -409.01375114592895,
          98.99999999999989
        ],
        [
          -653.013751145929,
          99.0068825454133
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "pms_components",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "payment_gateway",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b0Z",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "cb56a5b3",
      "type": "text",
      "x": 632.0641250610352,
      "y": 1068.9,
      "width": 144.8717498779297,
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
      "seed": 1098,
      "version": 2,
      "versionNonce": 1647020432,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Redirects to approve fee\n[HTTPS]",
      "originalText": "Redirects to approve fee\n[HTTPS]",
      "rawText": "Redirects to approve fee\n[HTTPS]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_pms_paypal",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0a",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_profile_r2",
      "type": "arrow",
      "x": 1173.0188644938405,
      "y": 986,
      "width": 917.0188644938405,
      "height": 249,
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
      "seed": 1099,
      "version": 3,
      "versionNonce": 1423095184,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "75de6167"
        }
      ],
      "updated": 1795602261121,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          -0.018864493840510477,
          249
        ],
        [
          -613.0188644938405,
          249
        ],
        [
          -917.0188644938405,
          248.99999999999977
        ]
      ],
      "lastCommittedPoint": null,
      "startArrowhead": null,
      "endArrowhead": "arrow",
      "elbowed": false,
      "startBinding": {
        "elementId": "profile_components",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "object_storage",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.2916666666666667
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b0b",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "75de6167",
      "type": "text",
      "x": 809.1770553588867,
      "y": 1226.95,
      "width": 114.64588928222656,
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
      "seed": 1100,
      "version": 2,
      "versionNonce": 623105936,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Loads logo [HTTPS]",
      "originalText": "Loads logo [HTTPS]",
      "rawText": "Loads logo [HTTPS]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_profile_r2",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0c",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "r_property_r2",
      "type": "arrow",
      "x": 1420.0000000000002,
      "y": 986,
      "width": 1164.0000000000002,
      "height": 299.0000000000002,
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
      "seed": 1101,
      "version": 3,
      "versionNonce": 302351248,
      "isDeleted": false,
      "boundElements": [
        {
          "type": "text",
          "id": "cdf92f56"
        }
      ],
      "updated": 1795602261121,
      "link": null,
      "locked": false,
      "points": [
        [
          0,
          0
        ],
        [
          -2.2737367544323206e-13,
          299
        ],
        [
          -860.0000000000002,
          299
        ],
        [
          -1164.0000000000002,
          299.0000000000002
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
          0.432,
          0.5001
        ]
      },
      "endBinding": {
        "elementId": "object_storage",
        "mode": "orbit",
        "fixedPoint": [
          0.5001,
          0.7083333333333334
        ]
      },
      "customData": {
        "legacyTextWrap": true
      },
      "index": "b0d",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "cdf92f56",
      "type": "text",
      "x": 907.3790893554688,
      "y": 1276.95,
      "width": 165.2418212890625,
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
      "seed": 1102,
      "version": 2,
      "versionNonce": 1071801744,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Loads room images [HTTPS]",
      "originalText": "Loads room images [HTTPS]",
      "rawText": "Loads room images [HTTPS]",
      "fontSize": 14,
      "fontFamily": 7,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "r_property_r2",
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0e",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "notes-frame",
      "type": "rectangle",
      "x": -560,
      "y": -150,
      "width": 700,
      "height": 620,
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
      "seed": 1103,
      "version": 2,
      "versionNonce": 1913420656,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "index": "b0f",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "ca2f73c4",
      "type": "text",
      "x": -538,
      "y": -132,
      "width": 423.2334289550781,
      "height": 434.7,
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
      "version": 2,
      "versionNonce": 1604268944,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Rules behind this diagram (approved, PQ-58)\nF1  One container per module group, as taught in W3.\nF2  Feature packages (UI, hook, service) plus headless.\nF3  Vite, React, TypeScript, React Router, Redux\n     Toolkit, Axios.\nF4  Global state holds shared data only. Page data stays\n     in the feature hook.\nF5  Access token in memory; one tab refreshes at a time.\nF6  HttpUtil turns every error into one typed error.\nF7  Headless: action button, form field, table, confirm.\nF8  Headless never imports a service or a feature.\nF9  Booking list polls every 15 s; no socket.\nF10 Backend URL is read at start-up, not built in.\n\nDecided 2026-11-25 (D07 E2)\nAccess token 15 minutes in memory, refresh token\n7 days in an HttpOnly cookie.\n\nThe frontend never calls a service, Kafka or a\ndatabase. Only redirects and public images leave\nthe gateway path.",
      "originalText": "Rules behind this diagram (approved, PQ-58)\nF1  One container per module group, as taught in W3.\nF2  Feature packages (UI, hook, service) plus headless.\nF3  Vite, React, TypeScript, React Router, Redux\n     Toolkit, Axios.\nF4  Global state holds shared data only. Page data stays\n     in the feature hook.\nF5  Access token in memory; one tab refreshes at a time.\nF6  HttpUtil turns every error into one typed error.\nF7  Headless: action button, form field, table, confirm.\nF8  Headless never imports a service or a feature.\nF9  Booking list polls every 15 s; no socket.\nF10 Backend URL is read at start-up, not built in.\n\nDecided 2026-11-25 (D07 E2)\nAccess token 15 minutes in memory, refresh token\n7 days in an HttpOnly cookie.\n\nThe frontend never calls a service, Kafka or a\ndatabase. Only redirects and public images leave\nthe gateway path.",
      "rawText": "Rules behind this diagram (approved, PQ-58)\nF1  One container per module group, as taught in W3.\nF2  Feature packages (UI, hook, service) plus headless.\nF3  Vite, React, TypeScript, React Router, Redux\n     Toolkit, Axios.\nF4  Global state holds shared data only. Page data stays\n     in the feature hook.\nF5  Access token in memory; one tab refreshes at a time.\nF6  HttpUtil turns every error into one typed error.\nF7  Headless: action button, form field, table, confirm.\nF8  Headless never imports a service or a feature.\nF9  Booking list polls every 15 s; no socket.\nF10 Backend URL is read at start-up, not built in.\n\nDecided 2026-11-25 (D07 E2)\nAccess token 15 minutes in memory, refresh token\n7 days in an HttpOnly cookie.\n\nThe frontend never calls a service, Kafka or a\ndatabase. Only redirects and public images leave\nthe gateway path.",
      "fontSize": 18,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0g",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "legend-frame",
      "type": "rectangle",
      "x": 3620,
      "y": 820,
      "width": 520,
      "height": 416,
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
      "seed": 1117,
      "version": 2,
      "versionNonce": 1405848944,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "index": "b0h",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "632cf1c4",
      "type": "text",
      "x": 3642,
      "y": 836,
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
      "seed": 1105,
      "version": 2,
      "versionNonce": 1251099024,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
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
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0i",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "legend-box0",
      "type": "rectangle",
      "x": 3642,
      "y": 880,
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
      "seed": 1106,
      "version": 2,
      "versionNonce": 265838448,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "index": "b0j",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "0b015861",
      "type": "text",
      "x": 3720,
      "y": 888,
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
      "seed": 1107,
      "version": 2,
      "versionNonce": 1072926608,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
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
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0k",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "legend-box1",
      "type": "rectangle",
      "x": 3642,
      "y": 928,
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
      "seed": 1108,
      "version": 2,
      "versionNonce": 377155952,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "index": "b0l",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "dd8f09a0",
      "type": "text",
      "x": 3720,
      "y": 936,
      "width": 275.82373046875,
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
      "seed": 1109,
      "version": 2,
      "versionNonce": 1476074896,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Container (module group or application)",
      "originalText": "Container (module group or application)",
      "rawText": "Container (module group or application)",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0m",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "legend-box2",
      "type": "rectangle",
      "x": 3642,
      "y": 976,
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
      "seed": 1110,
      "version": 2,
      "versionNonce": 251347824,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "index": "b0n",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "0873f9cb",
      "type": "text",
      "x": 3720,
      "y": 984,
      "width": 226.1597442626953,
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
      "seed": 1111,
      "version": 2,
      "versionNonce": 1675684752,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "External / other software system",
      "originalText": "External / other software system",
      "rawText": "External / other software system",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0o",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "legend-bnd",
      "type": "rectangle",
      "x": 3642,
      "y": 1024,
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
      "seed": 1112,
      "version": 2,
      "versionNonce": 2007061872,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "index": "b0p",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "2dbfddf3",
      "type": "text",
      "x": 3720,
      "y": 1032,
      "width": 238.39979553222656,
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
      "seed": 1113,
      "version": 2,
      "versionNonce": 1306327440,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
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
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0q",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "legend-ar0",
      "type": "arrow",
      "x": 3642,
      "y": 1084,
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
      "seed": 1114,
      "version": 2,
      "versionNonce": 1169500016,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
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
      "elbowed": false,
      "index": "b0r",
      "created": null,
      "hasTextLink": false
    },
    {
      "id": "2f2837f1",
      "type": "text",
      "x": 3720,
      "y": 1075,
      "width": 154.78382873535156,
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
      "seed": 1115,
      "version": 2,
      "versionNonce": 2032617360,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Call, render or redirect",
      "originalText": "Call, render or redirect",
      "rawText": "Call, render or redirect",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0s",
      "created": null,
      "labelPosition": null,
      "baseFontSize": null
    },
    {
      "id": "ca14484a",
      "type": "text",
      "x": 3642,
      "y": 1122,
      "width": 303.32763671875,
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
      "seed": 1116,
      "version": 2,
      "versionNonce": 92191088,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1795602261034,
      "link": null,
      "locked": false,
      "text": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nArrow on the group = every package in it.\nNo stacked boxes: the modules are one SPA,\nserved as static files by one nginx instance.",
      "originalText": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nArrow on the group = every package in it.\nNo stacked boxes: the modules are one SPA,\nserved as static files by one nginx instance.",
      "rawText": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nArrow on the group = every package in it.\nNo stacked boxes: the modules are one SPA,\nserved as static files by one nginx instance.",
      "fontSize": 16,
      "fontFamily": 7,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.15,
      "autoResize": true,
      "hasTextLink": false,
      "index": "b0t",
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
    "currentItemFontFamily": 7,
    "currentItemFontSize": 20,
    "currentItemTextAlign": "left",
    "currentItemStartArrowhead": null,
    "currentItemEndArrowhead": "arrow",
    "currentItemArrowType": "round",
    "currentItemFrameRole": null,
    "scrollX": 741.0971365815426,
    "scrollY": 513.3139982946113,
    "zoom": {
      "value": 0.719739
    },
    "currentItemRoundness": "round",
    "gridSize": 20,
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
      "type": "hand",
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