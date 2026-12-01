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

Provider Portal, Team 17. v2.1, 2026-12-01 (adds Locale Messages for i18n), not yet reviewed; v1 approved (PQ-58).
Course convention: each React module group is drawn as a container. All of them run in one browser SPA. ^ee09e339

Provider Portal [Software System] ^d80ceac2

Provider Web App [Frontend subsystem] ^e606cf1c

Accommodation Provider
[Person]
Provider account, also
used by the receptionist ^4fa15dbb

Main
[Container: React]
Root component; mounts
store and router ^d5374663

Browser Router
[Container: React Router]
Reads the language from
the URL; maps each URL to a
guarded page ^0a295c67

Security
[Container: React]
Page guard, session
start, refresh and logout ^d4342728

Layout
[Container: React]
Navigation, header and
notice area ^3fdfd8fc

State Management
[Container: Redux
Toolkit]
Session, provider
summary, cities,
notices; in memory
only ^7d1f0088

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
Register,
activate, log in,
Google sign-in ^52445a14

PMS Components
[Container: React]
Subscription,
sharing, partner
ratings ^1718ab31

Profile
Components
[Container: React]
Profile, logo, PMS
status ^5ea5973e

Property
Components
[Container: React]
Branches, rooms,
images, amenities ^0160c2ae

Discount
Components
[Container: React]
Packages and
room policies ^50dfcab1

Booking
Components
[Container: React]
Workflow lists,
approve, cancel,
archive ^8dda9048

Rating
Components
[Container: React]
Rating statistics
and reviews ^b633d36d

Utility
[Container:
TypeScript]
Validation, address
policy, money, dates ^35cc3a54

Headless
Components
[Container: React
hooks]
Shared behaviour; no
service, no business
terms ^04fd5b94

Reusable
Components
[Container:
React, CSS]
Styled buttons,
fields, tables,
dialogs ^c91965bf

HttpUtil
[Container: Axios]
REST helper class:
token header, errors,
one safe retry ^c5768c4e

URL Config
[Container: JSON]
Backend URL read
at start-up ^cf299cee

API Gateway
[Container: Spring Cloud Gateway]
Single REST entry of the backend ^97aad6bb

Google Identity
[External System:
OIDC provider]
Provider sign-in
page ^25abe19a

PayPal Sandbox
[External System:
Payment gateway]
Approval page of
the PMS fee ^d189003f

Cloudflare R2
[External System: S3 object storage]
Public room images, logos ^29256640

Uses in browser
[HTTPS] ^68e662e8

Sets up routing
[render] ^c98ed741

Checks page
access [render] ^dc44ff75

Wraps pages
[render] ^dad7693e

Renders matched
page [render] ^99e2c6d1

Loads icons, fonts
[import] ^0476b6f1

Hook reads
session and
notices [selector] ^f2f65ab8

Stores session
[dispatch] ^7f84eeb1

Supplies token, sends
refresh, logout [function call] ^7dd87f41

Renders
feature
components
[props] ^35ceb11b

Loads images,
icons [import] ^bb75070f

Hooks read, update
shared state [selector,
dispatch] ^d0f3d1a5

Services send REST
requests [function call] ^4db895cd

Reads
backend URL
[import] ^9f06fbd0

Calls /api/v1 with
JWE, cookie
[REST/HTTPS, JSON] ^10dfd83b

Validates and
formats [import] ^ebc42bd7

Passes loader, actions
and templates [props] ^cf8daa90

Uses styled
elements [props] ^3cb353d6

Uses button,
field, dialog
behaviour
[props] ^ca605590

Redirects to sign in
[HTTPS, OIDC] ^6e42e82b

Redirects to
approve fee
[HTTPS] ^cb56a5b3

Loads logo
[HTTPS] ^75de6167

Loads room
images [HTTPS] ^cdf92f56

Legend ^632cf1c4

Person ^0b015861

Container (module group or application) ^dd8f09a0

External / other software system ^0873f9cb

Boundary or group (dashed frame) ^2dbfddf3

Call, render or redirect ^2f2837f1

Text in [brackets] on an arrow is the channel.
Arrow points from caller to callee.
Arrow on the group = every package in it.
Stacked boxes = number of running instances.
None here: one SPA, served as static files by one nginx. ^ca14484a

Locale Messages
[Container:
TypeScript]
Labels in en, vi, th ^1a18c0de

Reads labels [import] ^1a18c1ab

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
   "x": 0,
   "y": 0,
   "width": 479.0,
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
   "version": 5,
   "versionNonce": 1087715421,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "[Container Diagram] Provider Web App",
   "originalText": "[Container Diagram] Provider Web App",
   "rawText": "[Container Diagram] Provider Web App",
   "fontSize": 28,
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
   "x": 0,
   "y": 40,
   "width": 850.0,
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
   "version": 5,
   "versionNonce": 136626749,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Provider Portal, Team 17. v2.1, 2026-12-01 (adds Locale Messages for i18n), not yet reviewed; v1 approved (PQ-58).\nCourse convention: each React module group is drawn as a container. All of them run in one browser SPA.",
   "originalText": "Provider Portal, Team 17. v2.1, 2026-12-01 (adds Locale Messages for i18n), not yet reviewed; v1 approved (PQ-58).\nCourse convention: each React module group is drawn as a container. All of them run in one browser SPA.",
   "rawText": "Provider Portal, Team 17. v2.1, 2026-12-01 (adds Locale Messages for i18n), not yet reviewed; v1 approved (PQ-58).\nCourse convention: each React module group is drawn as a container. All of them run in one browser SPA.",
   "fontSize": 16,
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
   "x": 0,
   "y": 206,
   "width": 1180,
   "height": 1080,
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
   "version": 5,
   "versionNonce": 1188251229,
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
   "x": 28,
   "y": 1261.6,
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
   "version": 5,
   "versionNonce": 1935053885,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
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
   "x": 8,
   "y": 358,
   "width": 1164,
   "height": 896,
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
   "version": 5,
   "versionNonce": 1038062685,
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
   "x": 36,
   "y": 1229.6,
   "width": 300.0,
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
   "seed": 1005,
   "version": 5,
   "versionNonce": 2088642109,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Provider Web App [Frontend subsystem]",
   "originalText": "Provider Web App [Frontend subsystem]",
   "rawText": "Provider Web App [Frontend subsystem]",
   "fontSize": 16,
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
   "x": 127,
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
   "seed": 1006,
   "version": 5,
   "versionNonce": 1781670493,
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
   "x": 40,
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
   "seed": 1007,
   "version": 13,
   "versionNonce": 2025109053,
   "isDeleted": false,
   "boundElements": [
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
   "x": 51.5,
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
   "seed": 1008,
   "version": 6,
   "versionNonce": 1486953021,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602350358,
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
   "x": 30,
   "y": 382,
   "width": 230,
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
    "g-main"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1009,
   "version": 9,
   "versionNonce": 1584173661,
   "isDeleted": false,
   "boundElements": [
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
   "x": 52.5,
   "y": 388.2,
   "width": 185.0,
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
    "g-main"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1010,
   "version": 6,
   "versionNonce": 579333181,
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
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 30,
   "y": 514,
   "width": 230,
   "height": 178,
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
   "version": 5,
   "versionNonce": 1871141949,
   "isDeleted": false,
   "boundElements": [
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
   "x": 41.5,
   "y": 557.0,
   "width": 207.0,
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
    "g-browser_router"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1012,
   "version": 5,
   "versionNonce": 1879002205,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Browser Router\n[Container: React Router]\nReads the language from\nthe URL; maps each URL to a\nguarded page",
   "originalText": "Browser Router\n[Container: React Router]\nReads the language from\nthe URL; maps each URL to a\nguarded page",
   "rawText": "Browser Router\n[Container: React Router]\nReads the language from\nthe URL; maps each URL to a\nguarded page",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 396,
   "y": 514,
   "width": 204,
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
    "g-security"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1013,
   "version": 5,
   "versionNonce": 1196813885,
   "isDeleted": false,
   "boundElements": [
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
   "x": 404.0,
   "y": 519.2,
   "width": 188.0,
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
    "g-security"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1014,
   "version": 5,
   "versionNonce": 798677597,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Security\n[Container: React]\nPage guard, session\nstart, refresh and logout",
   "originalText": "Security\n[Container: React]\nPage guard, session\nstart, refresh and logout",
   "rawText": "Security\n[Container: React]\nPage guard, session\nstart, refresh and logout",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 396,
   "y": 608,
   "width": 204,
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
    "g-layout"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1015,
   "version": 5,
   "versionNonce": 193085501,
   "isDeleted": false,
   "boundElements": [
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
   "x": 410.5,
   "y": 613.2,
   "width": 175.0,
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
    "g-layout"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1016,
   "version": 5,
   "versionNonce": 1351919709,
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
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 780,
   "y": 514,
   "width": 170,
   "height": 178,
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
   "version": 5,
   "versionNonce": 1783910973,
   "isDeleted": false,
   "boundElements": [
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
   "x": 792.5,
   "y": 538.6,
   "width": 145.0,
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
    "g-state_management"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1018,
   "version": 6,
   "versionNonce": 1159036509,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261119,
   "link": null,
   "locked": false,
   "text": "State Management\n[Container: Redux\nToolkit]\nSession, provider\nsummary, cities,\nnotices; in memory\nonly",
   "originalText": "State Management\n[Container: Redux\nToolkit]\nSession, provider\nsummary, cities,\nnotices; in memory\nonly",
   "rawText": "State Management\n[Container: Redux\nToolkit]\nSession, provider\nsummary, cities,\nnotices; in memory\nonly",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 30,
   "y": 740,
   "width": 230,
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
    "g-page"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1019,
   "version": 5,
   "versionNonce": 152314941,
   "isDeleted": false,
   "boundElements": [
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
   "x": 61.5,
   "y": 745.2,
   "width": 167.0,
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
    "g-page"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1020,
   "version": 5,
   "versionNonce": 411239517,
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
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 396,
   "y": 740,
   "width": 204,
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
    "g-assets"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1021,
   "version": 5,
   "versionNonce": 604616253,
   "isDeleted": false,
   "boundElements": [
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
   "x": 408.5,
   "y": 754.4,
   "width": 179.0,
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
    "g-assets"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1022,
   "version": 5,
   "versionNonce": 2129105501,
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
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 36,
   "y": 1050,
   "width": 1124,
   "height": 168,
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
   "version": 5,
   "versionNonce": 779946045,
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
    },
    {
     "type": "arrow",
     "id": "r_biz_locale"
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
   "x": 40,
   "y": 1193.6,
   "width": 300.0,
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
   "seed": 1024,
   "version": 5,
   "versionNonce": 92954717,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Business Components [Container Group]",
   "originalText": "Business Components [Container Group]",
   "rawText": "Business Components [Container Group]",
   "fontSize": 16,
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
   "x": 362,
   "y": 1060,
   "width": 151,
   "height": 124,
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
   "version": 5,
   "versionNonce": 1924536893,
   "isDeleted": false,
   "boundElements": [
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
   "x": 368.5,
   "y": 1076.0,
   "width": 138.0,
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
    "g-auth_components"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1026,
   "version": 5,
   "versionNonce": 178482781,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Auth Components\n[Container: React]\nRegister,\nactivate, log in,\nGoogle sign-in",
   "originalText": "Auth Components\n[Container: React]\nRegister,\nactivate, log in,\nGoogle sign-in",
   "rawText": "Auth Components\n[Container: React]\nRegister,\nactivate, log in,\nGoogle sign-in",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 522,
   "y": 1060,
   "width": 151,
   "height": 124,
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
   "version": 5,
   "versionNonce": 838659133,
   "isDeleted": false,
   "boundElements": [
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
   "x": 528.5,
   "y": 1076.0,
   "width": 138.0,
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
    "g-pms_components"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1028,
   "version": 5,
   "versionNonce": 1701493853,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "PMS Components\n[Container: React]\nSubscription,\nsharing, partner\nratings",
   "originalText": "PMS Components\n[Container: React]\nSubscription,\nsharing, partner\nratings",
   "rawText": "PMS Components\n[Container: React]\nSubscription,\nsharing, partner\nratings",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 682,
   "y": 1060,
   "width": 151,
   "height": 124,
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
   "version": 5,
   "versionNonce": 1150910013,
   "isDeleted": false,
   "boundElements": [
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
   "x": 688.5,
   "y": 1076.0,
   "width": 138.0,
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
    "g-profile_components"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1030,
   "version": 5,
   "versionNonce": 1175997021,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Profile\nComponents\n[Container: React]\nProfile, logo, PMS\nstatus",
   "originalText": "Profile\nComponents\n[Container: React]\nProfile, logo, PMS\nstatus",
   "rawText": "Profile\nComponents\n[Container: React]\nProfile, logo, PMS\nstatus",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 842,
   "y": 1060,
   "width": 151,
   "height": 124,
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
   "version": 5,
   "versionNonce": 970182717,
   "isDeleted": false,
   "boundElements": [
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
   "x": 848.5,
   "y": 1076.0,
   "width": 138.0,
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
    "g-property_components"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1032,
   "version": 5,
   "versionNonce": 367269981,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Property\nComponents\n[Container: React]\nBranches, rooms,\nimages, amenities",
   "originalText": "Property\nComponents\n[Container: React]\nBranches, rooms,\nimages, amenities",
   "rawText": "Property\nComponents\n[Container: React]\nBranches, rooms,\nimages, amenities",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 42,
   "y": 1060,
   "width": 151,
   "height": 124,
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
   "version": 5,
   "versionNonce": 2012471869,
   "isDeleted": false,
   "boundElements": null,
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
   "x": 48.5,
   "y": 1076.0,
   "width": 138.0,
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
    "g-discount_components"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1034,
   "version": 5,
   "versionNonce": 1460020829,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Discount\nComponents\n[Container: React]\nPackages and\nroom policies",
   "originalText": "Discount\nComponents\n[Container: React]\nPackages and\nroom policies",
   "rawText": "Discount\nComponents\n[Container: React]\nPackages and\nroom policies",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 202,
   "y": 1060,
   "width": 151,
   "height": 124,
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
   "version": 5,
   "versionNonce": 1547809853,
   "isDeleted": false,
   "boundElements": null,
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
   "x": 208.5,
   "y": 1066.8,
   "width": 138.0,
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
    "g-booking_components"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1036,
   "version": 5,
   "versionNonce": 79066205,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Booking\nComponents\n[Container: React]\nWorkflow lists,\napprove, cancel,\narchive",
   "originalText": "Booking\nComponents\n[Container: React]\nWorkflow lists,\napprove, cancel,\narchive",
   "rawText": "Booking\nComponents\n[Container: React]\nWorkflow lists,\napprove, cancel,\narchive",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 1002,
   "y": 1060,
   "width": 151,
   "height": 124,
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
   "version": 5,
   "versionNonce": 1527072317,
   "isDeleted": false,
   "boundElements": null,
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
   "x": 1008.5,
   "y": 1076.0,
   "width": 138.0,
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
    "g-rating_components"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1038,
   "version": 5,
   "versionNonce": 1932329565,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Rating\nComponents\n[Container: React]\nRating statistics\nand reviews",
   "originalText": "Rating\nComponents\n[Container: React]\nRating statistics\nand reviews",
   "rawText": "Rating\nComponents\n[Container: React]\nRating statistics\nand reviews",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 890,
   "y": 864,
   "width": 180,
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
    "g-utility"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1039,
   "version": 5,
   "versionNonce": 528914493,
   "isDeleted": false,
   "boundElements": [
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
   "x": 902.5,
   "y": 870.0,
   "width": 155.0,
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
    "g-utility"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1040,
   "version": 5,
   "versionNonce": 799133789,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Utility\n[Container:\nTypeScript]\nValidation, address\npolicy, money, dates",
   "originalText": "Utility\n[Container:\nTypeScript]\nValidation, address\npolicy, money, dates",
   "rawText": "Utility\n[Container:\nTypeScript]\nValidation, address\npolicy, money, dates",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 310,
   "y": 864,
   "width": 176,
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
   "seed": 1041,
   "version": 5,
   "versionNonce": 739093053,
   "isDeleted": false,
   "boundElements": [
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
   "x": 320.0,
   "y": 869.6,
   "width": 156.0,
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
    "g-headless_components"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1042,
   "version": 5,
   "versionNonce": 1615650397,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Headless\nComponents\n[Container: React\nhooks]\nShared behaviour; no\nservice, no business\nterms",
   "originalText": "Headless\nComponents\n[Container: React\nhooks]\nShared behaviour; no\nservice, no business\nterms",
   "rawText": "Headless\nComponents\n[Container: React\nhooks]\nShared behaviour; no\nservice, no business\nterms",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 622,
   "y": 864,
   "width": 142,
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
   "seed": 1043,
   "version": 5,
   "versionNonce": 2044886077,
   "isDeleted": false,
   "boundElements": [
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
   "x": 634.0,
   "y": 869.6,
   "width": 118.0,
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
    "g-reusable_components"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1044,
   "version": 5,
   "versionNonce": 610675805,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Reusable\nComponents\n[Container:\nReact, CSS]\nStyled buttons,\nfields, tables,\ndialogs",
   "originalText": "Reusable\nComponents\n[Container:\nReact, CSS]\nStyled buttons,\nfields, tables,\ndialogs",
   "rawText": "Reusable\nComponents\n[Container:\nReact, CSS]\nStyled buttons,\nfields, tables,\ndialogs",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 946,
   "y": 372,
   "width": 176,
   "height": 120,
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
   "version": 5,
   "versionNonce": 424480317,
   "isDeleted": false,
   "boundElements": [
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
   "x": 954.5,
   "y": 386.0,
   "width": 159.0,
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
    "g-http_util"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1046,
   "version": 5,
   "versionNonce": 1948629597,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "HttpUtil\n[Container: Axios]\nREST helper class:\ntoken header, errors,\none safe retry",
   "originalText": "HttpUtil\n[Container: Axios]\nREST helper class:\ntoken header, errors,\none safe retry",
   "rawText": "HttpUtil\n[Container: Axios]\nREST helper class:\ntoken header, errors,\none safe retry",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 959,
   "y": 556,
   "width": 150,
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
    "g-url_config"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1047,
   "version": 5,
   "versionNonce": 1368743997,
   "isDeleted": false,
   "boundElements": [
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
   "x": 967.0,
   "y": 569.2,
   "width": 134.0,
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
    "g-url_config"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1048,
   "version": 5,
   "versionNonce": 12814429,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "URL Config\n[Container: JSON]\nBackend URL read\nat start-up",
   "originalText": "URL Config\n[Container: JSON]\nBackend URL read\nat start-up",
   "rawText": "URL Config\n[Container: JSON]\nBackend URL read\nat start-up",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 888,
   "y": 214,
   "width": 280,
   "height": 78,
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
   "version": 5,
   "versionNonce": 1090744893,
   "isDeleted": false,
   "boundElements": [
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
   "x": 898.0,
   "y": 225.4,
   "width": 260.0,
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
   "seed": 1050,
   "version": 5,
   "versionNonce": 343381597,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "API Gateway\n[Container: Spring Cloud Gateway]\nSingle REST entry of the backend",
   "originalText": "API Gateway\n[Container: Spring Cloud Gateway]\nSingle REST entry of the backend",
   "rawText": "API Gateway\n[Container: Spring Cloud Gateway]\nSingle REST entry of the backend",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 360,
   "y": 1354,
   "width": 152,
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
    "g-google_identity"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1051,
   "version": 5,
   "versionNonce": 2095006781,
   "isDeleted": false,
   "boundElements": [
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
   "x": 369.5,
   "y": 1360.0,
   "width": 133.0,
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
    "g-google_identity"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1052,
   "version": 6,
   "versionNonce": 1755140189,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261123,
   "link": null,
   "locked": false,
   "text": "Google Identity\n[External System:\nOIDC provider]\nProvider sign-in\npage",
   "originalText": "Google Identity\n[External System:\nOIDC provider]\nProvider sign-in\npage",
   "rawText": "Google Identity\n[External System:\nOIDC provider]\nProvider sign-in\npage",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 521,
   "y": 1354,
   "width": 152,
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
    "g-payment_gateway"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1053,
   "version": 5,
   "versionNonce": 829478461,
   "isDeleted": false,
   "boundElements": [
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
   "x": 526.0,
   "y": 1360.0,
   "width": 142.0,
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
    "g-payment_gateway"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1054,
   "version": 6,
   "versionNonce": 1842896477,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261123,
   "link": null,
   "locked": false,
   "text": "PayPal Sandbox\n[External System:\nPayment gateway]\nApproval page of\nthe PMS fee",
   "originalText": "PayPal Sandbox\n[External System:\nPayment gateway]\nApproval page of\nthe PMS fee",
   "rawText": "PayPal Sandbox\n[External System:\nPayment gateway]\nApproval page of\nthe PMS fee",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 687,
   "y": 1354,
   "width": 301,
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
    "g-object_storage"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1055,
   "version": 5,
   "versionNonce": 1107306557,
   "isDeleted": false,
   "boundElements": [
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
   "x": 701.0,
   "y": 1378.4,
   "width": 273.0,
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
    "g-object_storage"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1056,
   "version": 5,
   "versionNonce": 927547485,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Cloudflare R2\n[External System: S3 object storage]\nPublic room images, logos",
   "originalText": "Cloudflare R2\n[External System: S3 object storage]\nPublic room images, logos",
   "rawText": "Cloudflare R2\n[External System: S3 object storage]\nPublic room images, logos",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 145,
   "y": 200,
   "width": 0,
   "height": 176,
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
   "version": 282,
   "versionNonce": 902301757,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602350358,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0,
     176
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
   "x": 153,
   "y": 262,
   "width": 116.0,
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
   "version": 8,
   "versionNonce": 1808039485,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602350359,
   "link": null,
   "locked": false,
   "text": "Uses in browser\n[HTTPS]",
   "originalText": "Uses in browser\n[HTTPS]",
   "rawText": "Uses in browser\n[HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 145,
   "y": 474,
   "width": 0,
   "height": 34,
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
   "version": 6,
   "versionNonce": 1510739549,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261117,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0,
     34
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
     1
    ]
   },
   "endBinding": {
    "elementId": "browser_router",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     0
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
   "x": 153,
   "y": 473,
   "width": 116.0,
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
   "version": 5,
   "versionNonce": 485596253,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Sets up routing\n[render]",
   "originalText": "Sets up routing\n[render]",
   "rawText": "Sets up routing\n[render]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 266,
   "y": 556,
   "width": 124,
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
   "seed": 1061,
   "version": 6,
   "versionNonce": 2126470237,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261117,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     124,
     0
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
     1,
     0.236
    ]
   },
   "endBinding": {
    "elementId": "security",
    "mode": "orbit",
    "fixedPoint": [
     0,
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
   "x": 270.0,
   "y": 513,
   "width": 116.0,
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
   "seed": 1062,
   "version": 5,
   "versionNonce": 700656221,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Checks page\naccess [render]",
   "originalText": "Checks page\naccess [render]",
   "rawText": "Checks page\naccess [render]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 266,
   "y": 650,
   "width": 124,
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
   "version": 6,
   "versionNonce": 198765149,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261118,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     124,
     0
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
     1,
     0.764
    ]
   },
   "endBinding": {
    "elementId": "layout",
    "mode": "orbit",
    "fixedPoint": [
     0,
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
   "x": 278.5,
   "y": 607,
   "width": 99.0,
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
   "seed": 1064,
   "version": 5,
   "versionNonce": 20117597,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Wraps pages\n[render]",
   "originalText": "Wraps pages\n[render]",
   "rawText": "Wraps pages\n[render]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 145,
   "y": 698,
   "width": 0,
   "height": 36,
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
   "version": 6,
   "versionNonce": 445691997,
   "isDeleted": false,
   "boundElements": null,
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
     36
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
     1
    ]
   },
   "endBinding": {
    "elementId": "page",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     0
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
   "x": 153,
   "y": 698,
   "width": 130.0,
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
   "seed": 1066,
   "version": 5,
   "versionNonce": 897123933,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Renders matched\npage [render]",
   "originalText": "Renders matched\npage [render]",
   "rawText": "Renders matched\npage [render]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 498,
   "y": 698,
   "width": 0,
   "height": 36,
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
   "version": 6,
   "versionNonce": 60662365,
   "isDeleted": false,
   "boundElements": null,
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
     36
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
     1
    ]
   },
   "endBinding": {
    "elementId": "assets",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     0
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
   "x": 506,
   "y": 698,
   "width": 133.0,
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
   "seed": 1068,
   "version": 5,
   "versionNonce": 1372410973,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Loads icons, fonts\n[import]",
   "originalText": "Loads icons, fonts\n[import]",
   "rawText": "Loads icons, fonts\n[import]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 606,
   "y": 650,
   "width": 168,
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
   "version": 6,
   "versionNonce": 687763549,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261119,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     168,
     0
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
     1,
     0.5001
    ]
   },
   "endBinding": {
    "elementId": "state_management",
    "mode": "orbit",
    "fixedPoint": [
     0,
     0.764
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
   "x": 623.5,
   "y": 588,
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
   "seed": 1070,
   "version": 5,
   "versionNonce": 979886685,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Hook reads\nsession and\nnotices [selector]",
   "originalText": "Hook reads\nsession and\nnotices [selector]",
   "rawText": "Hook reads\nsession and\nnotices [selector]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 606,
   "y": 556,
   "width": 168,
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
   "version": 6,
   "versionNonce": 1562297949,
   "isDeleted": false,
   "boundElements": null,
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
     0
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
     1,
     0.5001
    ]
   },
   "endBinding": {
    "elementId": "state_management",
    "mode": "orbit",
    "fixedPoint": [
     0,
     0.236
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
   "x": 636.0,
   "y": 513,
   "width": 108.0,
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
   "seed": 1072,
   "version": 5,
   "versionNonce": 209760349,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Stores session\n[dispatch]",
   "originalText": "Stores session\n[dispatch]",
   "rawText": "Stores session\n[dispatch]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 498,
   "y": 508,
   "width": 442,
   "height": 76,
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
   "version": 6,
   "versionNonce": 2126189661,
   "isDeleted": false,
   "boundElements": null,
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
     -76
    ],
    [
     442,
     -76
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
     0
    ]
   },
   "endBinding": {
    "elementId": "http_util",
    "mode": "orbit",
    "fixedPoint": [
     0,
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
   "x": 611.0,
   "y": 388,
   "width": 222.0,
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
   "seed": 1074,
   "version": 5,
   "versionNonce": 2119155293,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Supplies token, sends\nrefresh, logout [function call]",
   "originalText": "Supplies token, sends\nrefresh, logout [function call]",
   "rawText": "Supplies token, sends\nrefresh, logout [function call]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 145,
   "y": 830,
   "width": 0,
   "height": 214,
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
   "version": 6,
   "versionNonce": 2001099357,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261120,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0,
     214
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
     1
    ]
   },
   "endBinding": {
    "elementId": "business_components",
    "mode": "orbit",
    "fixedPoint": [
     0.097,
     0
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
   "x": 153,
   "y": 900,
   "width": 90.0,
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
   "seed": 1076,
   "version": 5,
   "versionNonce": 1057819741,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Renders\nfeature\ncomponents\n[props]",
   "originalText": "Renders\nfeature\ncomponents\n[props]",
   "rawText": "Renders\nfeature\ncomponents\n[props]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 290,
   "y": 1044,
   "width": 100,
   "height": 262,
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
   "version": 6,
   "versionNonce": 382740573,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261120,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0,
     -262
    ],
    [
     100,
     -262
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
     0.226,
     0
    ]
   },
   "endBinding": {
    "elementId": "assets",
    "mode": "orbit",
    "fixedPoint": [
     0,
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
   "x": 176.0,
   "y": 832,
   "width": 106.0,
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
   "version": 5,
   "versionNonce": 1458608733,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Loads images,\nicons [import]",
   "originalText": "Loads images,\nicons [import]",
   "rawText": "Loads images,\nicons [import]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 865,
   "y": 1044,
   "width": 0,
   "height": 346,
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
   "version": 6,
   "versionNonce": 656067677,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261120,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0,
     -346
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
     0.7375,
     0
    ]
   },
   "endBinding": {
    "elementId": "state_management",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     1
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
   "x": 873,
   "y": 704,
   "width": 175.0,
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
   "version": 5,
   "versionNonce": 120744029,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Hooks read, update\nshared state [selector,\ndispatch]",
   "originalText": "Hooks read, update\nshared state [selector,\ndispatch]",
   "rawText": "Hooks read, update\nshared state [selector,\ndispatch]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 1154,
   "y": 1044,
   "width": 26,
   "height": 612,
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
   "version": 6,
   "versionNonce": 642885213,
   "isDeleted": false,
   "boundElements": null,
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
     -612
    ],
    [
     -26,
     -612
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
     0.9947,
     0
    ]
   },
   "endBinding": {
    "elementId": "http_util",
    "mode": "orbit",
    "fixedPoint": [
     1,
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
   "x": 969.0,
   "y": 790,
   "width": 177.0,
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
   "seed": 1082,
   "version": 5,
   "versionNonce": 705328733,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Services send REST\nrequests [function call]",
   "originalText": "Services send REST\nrequests [function call]",
   "rawText": "Services send REST\nrequests [function call]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 1034,
   "y": 498,
   "width": 0,
   "height": 52,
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
   "version": 6,
   "versionNonce": 1586623581,
   "isDeleted": false,
   "boundElements": null,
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
     52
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
     1
    ]
   },
   "endBinding": {
    "elementId": "url_config",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     0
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
   "x": 1042,
   "y": 496.5,
   "width": 94.0,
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
   "seed": 1084,
   "version": 5,
   "versionNonce": 313574493,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Reads\nbackend URL\n[import]",
   "originalText": "Reads\nbackend URL\n[import]",
   "rawText": "Reads\nbackend URL\n[import]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 1034,
   "y": 366,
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
   "seed": 1085,
   "version": 6,
   "versionNonce": 93880925,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261123,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0,
     -68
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
     0
    ]
   },
   "endBinding": {
    "elementId": "api_gateway",
    "mode": "orbit",
    "fixedPoint": [
     0.5214,
     1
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
   "x": 872.0,
   "y": 297,
   "width": 154.0,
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
   "seed": 1086,
   "version": 5,
   "versionNonce": 1834832477,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Calls /api/v1 with\nJWE, cookie\n[REST/HTTPS, JSON]",
   "originalText": "Calls /api/v1 with\nJWE, cookie\n[REST/HTTPS, JSON]",
   "rawText": "Calls /api/v1 with\nJWE, cookie\n[REST/HTTPS, JSON]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 980,
   "y": 1044,
   "width": 0,
   "height": 70,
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
   "version": 6,
   "versionNonce": 2075061853,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261121,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0,
     -70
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
     0.8399,
     0
    ]
   },
   "endBinding": {
    "elementId": "utility",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     1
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
   "x": 988,
   "y": 990,
   "width": 129.0,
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
   "seed": 1088,
   "version": 5,
   "versionNonce": 524820573,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Validates and\nformats [import]",
   "originalText": "Validates and\nformats [import]",
   "rawText": "Validates and\nformats [import]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 398,
   "y": 1044,
   "width": 0,
   "height": 34,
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
   "version": 6,
   "versionNonce": 688274525,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261121,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0,
     -34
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
     0.3221,
     0
    ]
   },
   "endBinding": {
    "elementId": "headless_components",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     1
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
   "x": 406,
   "y": 1008.5,
   "width": 170.0,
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
   "version": 5,
   "versionNonce": 648621661,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Passes loader, actions\nand templates [props]",
   "originalText": "Passes loader, actions\nand templates [props]",
   "rawText": "Passes loader, actions\nand templates [props]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 693,
   "y": 1044,
   "width": 0,
   "height": 34,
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
   "version": 6,
   "versionNonce": 1218418781,
   "isDeleted": false,
   "boundElements": null,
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
     -34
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
     0.5845,
     0
    ]
   },
   "endBinding": {
    "elementId": "reusable_components",
    "mode": "orbit",
    "fixedPoint": [
     0.5001,
     1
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
   "x": 701,
   "y": 1008.5,
   "width": 128.0,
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
   "seed": 1092,
   "version": 5,
   "versionNonce": 2058910813,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Uses styled\nelements [props]",
   "originalText": "Uses styled\nelements [props]",
   "rawText": "Uses styled\nelements [props]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 616,
   "y": 934,
   "width": 124,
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
   "version": 6,
   "versionNonce": 172214877,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261121,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -124,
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
     0,
     0.5001
    ]
   },
   "endBinding": {
    "elementId": "headless_components",
    "mode": "orbit",
    "fixedPoint": [
     1,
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
   "x": 506.0,
   "y": 852,
   "width": 96.0,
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
   "seed": 1094,
   "version": 5,
   "versionNonce": 1806568029,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Uses button,\nfield, dialog\nbehaviour\n[props]",
   "originalText": "Uses button,\nfield, dialog\nbehaviour\n[props]",
   "rawText": "Uses button,\nfield, dialog\nbehaviour\n[props]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 437.5,
   "y": 1190,
   "width": 0.0,
   "height": 158,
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
   "version": 6,
   "versionNonce": 2146448989,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261120,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     0.0,
     158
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
     1
    ]
   },
   "endBinding": {
    "elementId": "google_identity",
    "mode": "orbit",
    "fixedPoint": [
     0.5099,
     0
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
   "x": 286.0,
   "y": 1292,
   "width": 143.0,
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
   "seed": 1096,
   "version": 5,
   "versionNonce": 46258269,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Redirects to sign in\n[HTTPS, OIDC]",
   "originalText": "Redirects to sign in\n[HTTPS, OIDC]",
   "rawText": "Redirects to sign in\n[HTTPS, OIDC]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 597.5,
   "y": 1190,
   "width": 0.0,
   "height": 158,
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
   "version": 6,
   "versionNonce": 635339869,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261121,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     0.0,
     158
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
     1
    ]
   },
   "endBinding": {
    "elementId": "payment_gateway",
    "mode": "orbit",
    "fixedPoint": [
     0.5033,
     0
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
   "x": 606,
   "y": 1292,
   "width": 94.0,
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
   "seed": 1098,
   "version": 5,
   "versionNonce": 1647044189,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Redirects to\napprove fee\n[HTTPS]",
   "originalText": "Redirects to\napprove fee\n[HTTPS]",
   "rawText": "Redirects to\napprove fee\n[HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 757.5,
   "y": 1190,
   "width": 0.0,
   "height": 158,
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
   "version": 6,
   "versionNonce": 1423118941,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261121,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     0.0,
     158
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
     1
    ]
   },
   "endBinding": {
    "elementId": "object_storage",
    "mode": "orbit",
    "fixedPoint": [
     0.2342,
     0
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
   "x": 766,
   "y": 1292,
   "width": 79.0,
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
   "seed": 1100,
   "version": 5,
   "versionNonce": 623129693,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Loads logo\n[HTTPS]",
   "originalText": "Loads logo\n[HTTPS]",
   "rawText": "Loads logo\n[HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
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
   "x": 917.5,
   "y": 1190,
   "width": 0.0,
   "height": 158,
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
   "version": 6,
   "versionNonce": 302375005,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261121,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     0.0,
     158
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
     0.5001,
     1
    ]
   },
   "endBinding": {
    "elementId": "object_storage",
    "mode": "orbit",
    "fixedPoint": [
     0.7658,
     0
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
   "x": 926,
   "y": 1292,
   "width": 118.0,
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
   "seed": 1102,
   "version": 5,
   "versionNonce": 1071825501,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Loads room\nimages [HTTPS]",
   "originalText": "Loads room\nimages [HTTPS]",
   "rawText": "Loads room\nimages [HTTPS]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "hasTextLink": false,
   "index": "b0e",
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "legend-frame",
   "type": "rectangle",
   "x": 30,
   "y": 1466,
   "width": 1150,
   "height": 100,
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
   "version": 5,
   "versionNonce": 1405872701,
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
   "x": 44,
   "y": 1470,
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
   "seed": 1105,
   "version": 5,
   "versionNonce": 1251122781,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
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
   "x": 446,
   "y": 1498,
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
   "seed": 1106,
   "version": 5,
   "versionNonce": 265862205,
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
   "x": 502,
   "y": 1496,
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
   "seed": 1107,
   "version": 5,
   "versionNonce": 1072950365,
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
   "x": 44,
   "y": 1498,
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
   "seed": 1108,
   "version": 5,
   "versionNonce": 377179709,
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
   "x": 100,
   "y": 1496,
   "width": 306.0,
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
   "version": 5,
   "versionNonce": 1476098653,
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
   "x": 44,
   "y": 1520,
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
   "seed": 1110,
   "version": 5,
   "versionNonce": 251371581,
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
   "x": 100,
   "y": 1518,
   "width": 251.0,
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
   "version": 5,
   "versionNonce": 1675708509,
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
   "x": 44,
   "y": 1542,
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
   "seed": 1112,
   "version": 5,
   "versionNonce": 2007085629,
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
   "x": 100,
   "y": 1540,
   "width": 262.0,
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
   "version": 5,
   "versionNonce": 1306351197,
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
   "x": 446,
   "y": 1527,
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
   "seed": 1114,
   "version": 5,
   "versionNonce": 1169523773,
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
     46,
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
   "x": 502,
   "y": 1518,
   "width": 173.0,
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
   "version": 5,
   "versionNonce": 2032641117,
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
   "x": 734,
   "y": 1470,
   "width": 400.0,
   "height": 92.0,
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
   "version": 5,
   "versionNonce": 92214845,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nArrow on the group = every package in it.\nStacked boxes = number of running instances.\nNone here: one SPA, served as static files by one nginx.",
   "originalText": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nArrow on the group = every package in it.\nStacked boxes = number of running instances.\nNone here: one SPA, served as static files by one nginx.",
   "rawText": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nArrow on the group = every package in it.\nStacked boxes = number of running instances.\nNone here: one SPA, served as static files by one nginx.",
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
  },
  {
   "id": "locale_messages",
   "type": "rectangle",
   "x": 620,
   "y": 742,
   "width": 180,
   "height": 88,
   "angle": 0,
   "strokeColor": "#2E6295",
   "backgroundColor": "#438DD5",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "g-utility-b"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 113702454,
   "version": 2,
   "versionNonce": 528890736,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "arrow",
     "id": "r_biz_locale"
    }
   ],
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "customData": {
    "legacyTextWrap": true
   },
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "1a18c0de",
   "type": "text",
   "x": 645.5,
   "y": 749.2,
   "width": 129.0,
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
    "g-utility-b"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 51778323,
   "version": 2,
   "versionNonce": 799110032,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Locale Messages\n[Container:\nTypeScript]\nLabels in en, vi, th",
   "originalText": "Locale Messages\n[Container:\nTypeScript]\nLabels in en, vi, th",
   "rawText": "Locale Messages\n[Container:\nTypeScript]\nLabels in en, vi, th",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "hasTextLink": false,
   "created": null,
   "labelPosition": null,
   "baseFontSize": null
  },
  {
   "id": "r_biz_locale",
   "type": "arrow",
   "x": 847,
   "y": 1044,
   "width": 41,
   "height": 258,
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
   "seed": 119928358,
   "version": 3,
   "versionNonce": 2075038096,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261121,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0,
     -258
    ],
    [
     -41,
     -258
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
    "elementId": "locale_messages",
    "mode": "orbit",
    "fixedPoint": [
     0.5769230769230769,
     0.5001
    ]
   },
   "customData": {
    "legacyTextWrap": true
   },
   "created": null,
   "hasTextLink": false
  },
  {
   "id": "1a18c1ab",
   "type": "text",
   "x": 676.0,
   "y": 836,
   "width": 163.0,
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
   "seed": 51778323,
   "version": 2,
   "versionNonce": 524796816,
   "isDeleted": false,
   "boundElements": null,
   "updated": 1795602261034,
   "link": null,
   "locked": false,
   "text": "Reads labels [import]",
   "originalText": "Reads labels [import]",
   "rawText": "Reads labels [import]",
   "fontSize": 16,
   "fontFamily": 7,
   "textAlign": "right",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.15,
   "autoResize": true,
   "hasTextLink": false,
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