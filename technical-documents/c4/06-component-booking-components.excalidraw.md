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

Provider Portal, Team 17. v2, 2026-11-30 (S2-10, aligned with the other diagrams), not yet reviewed; v1 approved (PQ-59).
Frontend component diagram 1 of 2 (ARCH-D03): the business component. Its headless component is diagram 2. ^afb09a18

Provider Portal [Software System] ^d1297ade

Provider Web App [Frontend subsystem] ^555bc695

Booking Components [Container: React] ^2e81d3f9

Page
[Container: React]
Booking list page and booking detail
page ^34c851e0

UI [Component Group] ^7b3826f3

Booking Row
[Component: React]
Row template: guest,
stay, status and funds
badges ^d930f836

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
Approve, cancel with
reason, retry funds ^a87de068

Hook [Component Group] ^6e314f74

useBookingWorkflow
[Component: React hook]
Filter, page loader,
archive and restore ^fddecdac

useBookingDetail
[Component: React hook]
Loads one booking,
reloads after a decision ^a820a9a3

useBookingDecision
[Component: React hook]
Runs an action, rechecks
an unknown outcome ^1c4f6bd9

Booking API
[Component: TypeScript service]
Lists, reads, approves, cancels, archives and retries funds over REST ^f18cbb28

Booking Mapper
[Component: TypeScript]
DTO to view model and allowed
actions ^d9db3916

Headless Components
[Container: React hooks]
Table behaviour; no service, no
business terms ^b6bea193

Utility
[Container: TypeScript]
Validation, money, dates, branch
time zone ^64f10998

Reusable Components
[Container: React, CSS]
Styled buttons, fields,
tables, dialogs ^1e68a054

State Management
[Container: Redux
Toolkit]
Session, cities, notices; in
memory only ^3e141ca6

HttpUtil
[Container: Axios]
REST helper class: token header,
errors, safe retry ^08f671dc

API Gateway
[Container: Spring Cloud Gateway]
Single REST entry of the backend ^886a3149

Booking Service x 2
[Container: Spring Boot]
Reservations, approval, escrow ^de0fbd1c

Renders list
[props] ^461a27d9

Renders detail
[props] ^7b1b5e18

Supplies as
template
[props] ^792b5d25

Renders
[props] ^4784cf2b

Passes loader,
actions, template
[props] ^b106ff54

Renders rows
through passed
template [callback] ^5f89621a

Uses buttons,
fields, dialogs,
badges [props] ^06f4c5cb

User filters, pages,
archives [hook call] ^5de579f9

Opens a booking
[hook call] ^09014e90

Confirms a
decision
[hook call] ^e4136eb0

Validates and
formats [import] ^b5a4c9fa

Reads session, cities;
posts notices
[selector, dispatch] ^73596e53

Lists, archives,
restores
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

Calls /api/v1/bookings with JWE
[REST/HTTPS, JSON] ^1917c678

Routes /bookings to
healthy instance
[REST/HTTPS] ^81cd8f63

Legend ^8019907e

Component ^346be28a

Container, internals not shown ^1f1c8daf

Boundary or group (dashed frame) ^1da66657

Call, render or props ^ccdc2cb6

Callback through a passed template ^973cda29

Text in [brackets] on an arrow is the channel.
Arrow points from caller to callee.
Arrow on a group = every component in it.
Stacked boxes = number of running instances.
Other containers are shown as black boxes (ARCH-D04). ^06aa2b88

Assets
[Container: Static Files]
Icons, images, fonts ^d12astx1

Loads images,
icons [import] ^d12aslb1

%%
## Drawing
```json
{
	"type": "excalidraw",
	"version": 2,
	"source": "https://github.com/zsviczian/obsidian-excalidraw-plugin/releases/tag/2.29.4",
	"elements": [
		{
			"id": "e14bd7ca",
			"type": "text",
			"x": 0,
			"y": 0,
			"width": 522.759765625,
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
			"seed": 1000,
			"version": 5,
			"versionNonce": 405540095,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "[Component Diagram] Booking Components",
			"originalText": "[Component Diagram] Booking Components",
			"rawText": "[Component Diagram] Booking Components",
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
			"id": "afb09a18",
			"type": "text",
			"x": 0,
			"y": 40,
			"width": 843.88720703125,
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
			"versionNonce": 1512474225,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Provider Portal, Team 17. v2, 2026-11-30 (S2-10, aligned with the other diagrams), not yet reviewed; v1 approved (PQ-59).\nFrontend component diagram 1 of 2 (ARCH-D03): the business component. Its headless component is diagram 2.",
			"originalText": "Provider Portal, Team 17. v2, 2026-11-30 (S2-10, aligned with the other diagrams), not yet reviewed; v1 approved (PQ-59).\nFrontend component diagram 1 of 2 (ARCH-D03): the business component. Its headless component is diagram 2.",
			"rawText": "Provider Portal, Team 17. v2, 2026-11-30 (S2-10, aligned with the other diagrams), not yet reviewed; v1 approved (PQ-59).\nFrontend component diagram 1 of 2 (ARCH-D03): the business component. Its headless component is diagram 2.",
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
			"y": 90,
			"width": 1180,
			"height": 1340,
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
			"versionNonce": 641733919,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"index": "a2",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "d1297ade",
			"type": "text",
			"x": 14,
			"y": 1403.3,
			"width": 265.19378662109375,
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
			"seed": 1003,
			"version": 5,
			"versionNonce": 1833865297,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Provider Portal [Software System]",
			"originalText": "Provider Portal [Software System]",
			"rawText": "Provider Portal [Software System]",
			"fontSize": 18,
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
			"y": 98,
			"width": 1164,
			"height": 1124,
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
			"versionNonce": 1088297279,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"index": "a4",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "555bc695",
			"type": "text",
			"x": 22,
			"y": 1195.3,
			"width": 313.3976745605469,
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
			"seed": 1005,
			"version": 5,
			"versionNonce": 1452957233,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Provider Web App [Frontend subsystem]",
			"originalText": "Provider Web App [Frontend subsystem]",
			"rawText": "Provider Web App [Frontend subsystem]",
			"fontSize": 18,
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
			"id": "booking_components",
			"type": "rectangle",
			"x": 16,
			"y": 322,
			"width": 1148,
			"height": 714,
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
			"version": 5,
			"versionNonce": 1030134111,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"index": "a6",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "2e81d3f9",
			"type": "text",
			"x": 60,
			"y": 1009.3,
			"width": 306.70172119140625,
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
			"seed": 1007,
			"version": 5,
			"versionNonce": 619802641,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Booking Components [Container: React]",
			"originalText": "Booking Components [Container: React]",
			"rawText": "Booking Components [Container: React]",
			"fontSize": 18,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "a7",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "page",
			"type": "rectangle",
			"x": 400,
			"y": 112,
			"width": 320,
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
			"version": 5,
			"versionNonce": 1898583423,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_page_workflow"
				},
				{
					"type": "arrow",
					"id": "r_page_detail"
				}
			],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "a8",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "34c851e0",
			"type": "text",
			"x": 436.8081359863281,
			"y": 125.2,
			"width": 246.38372802734375,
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
			"seed": 1009,
			"version": 5,
			"versionNonce": 508249585,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Page\n[Container: React]\nBooking list page and booking detail\npage",
			"originalText": "Page\n[Container: React]\nBooking list page and booking detail\npage",
			"rawText": "Page\n[Container: React]\nBooking list page and booking detail\npage",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "a9",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "ui_group",
			"type": "rectangle",
			"x": 24,
			"y": 334,
			"width": 1132,
			"height": 180,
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
			"version": 5,
			"versionNonce": 862522783,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_ui_reuse"
				},
				{
					"type": "arrow",
					"id": "r_ui_assets"
				}
			],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "aA",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "7b3826f3",
			"type": "text",
			"x": 38,
			"y": 487.3,
			"width": 174.92384338378906,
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
			"seed": 1011,
			"version": 5,
			"versionNonce": 1571774417,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "UI [Component Group]",
			"originalText": "UI [Component Group]",
			"rawText": "UI [Component Group]",
			"fontSize": 18,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "aB",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "booking_row",
			"type": "rectangle",
			"x": 40,
			"y": 360,
			"width": 212,
			"height": 118,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 525599167,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_workflow_row"
				},
				{
					"type": "arrow",
					"id": "r_headless_row"
				}
			],
			"updated": 1796031438881,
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
			"id": "d930f836",
			"type": "text",
			"x": 69.7520751953125,
			"y": 373,
			"width": 152.495849609375,
			"height": 92,
			"angle": 0,
			"strokeColor": "#ffffff",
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
			"version": 5,
			"versionNonce": 825572785,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Booking Row\n[Component: React]\nRow template: guest,\nstay, status and funds\nbadges",
			"originalText": "Booking Row\n[Component: React]\nRow template: guest,\nstay, status and funds\nbadges",
			"rawText": "Booking Row\n[Component: React]\nRow template: guest,\nstay, status and funds\nbadges",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "aD",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "booking_workflow",
			"type": "rectangle",
			"x": 372,
			"y": 360,
			"width": 212,
			"height": 118,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 369848799,
			"isDeleted": false,
			"boundElements": [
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
				},
				{
					"id": "r_ui_headless",
					"type": "arrow"
				}
			],
			"updated": 1796031438881,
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
			"id": "41a207a6",
			"type": "text",
			"x": 388.92809295654297,
			"y": 382.2,
			"width": 178.14381408691406,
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
				"g-booking_workflow"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1015,
			"version": 5,
			"versionNonce": 939810705,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Booking Workflow\n[Component: React]\nFour lists; newest pending\nfirst; archive action",
			"originalText": "Booking Workflow\n[Component: React]\nFour lists; newest pending\nfirst; archive action",
			"rawText": "Booking Workflow\n[Component: React]\nFour lists; newest pending\nfirst; archive action",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "aF",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "booking_detail",
			"type": "rectangle",
			"x": 650,
			"y": 360,
			"width": 212,
			"height": 118,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 10477055,
			"isDeleted": false,
			"boundElements": [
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
			"updated": 1796031438881,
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
			"id": "4a98adcf",
			"type": "text",
			"x": 678.3360900878906,
			"y": 382.2,
			"width": 155.32781982421875,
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
				"g-booking_detail"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1017,
			"version": 5,
			"versionNonce": 1079264625,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Booking Detail\n[Component: React]\nStay, guests, price and\nfunds status",
			"originalText": "Booking Detail\n[Component: React]\nStay, guests, price and\nfunds status",
			"rawText": "Booking Detail\n[Component: React]\nStay, guests, price and\nfunds status",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "aH",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "decision_panel",
			"type": "rectangle",
			"x": 938,
			"y": 360,
			"width": 212,
			"height": 118,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 1376896543,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_detail_decision"
				},
				{
					"type": "arrow",
					"id": "r_dc_hook"
				}
			],
			"updated": 1796031438881,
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
			"id": "a87de068",
			"type": "text",
			"x": 972.5600738525391,
			"y": 382.2,
			"width": 142.87985229492188,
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
				"g-decision_panel"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1019,
			"version": 5,
			"versionNonce": 1701605201,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Decision Panel\n[Component: React]\nApprove, cancel with\nreason, retry funds",
			"originalText": "Decision Panel\n[Component: React]\nApprove, cancel with\nreason, retry funds",
			"rawText": "Decision Panel\n[Component: React]\nApprove, cancel with\nreason, retry funds",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "aJ",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "hook_group",
			"type": "rectangle",
			"x": 346,
			"y": 600,
			"width": 810,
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
			"seed": 1020,
			"version": 5,
			"versionNonce": 1230088767,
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
			"updated": 1796031438881,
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
			"id": "6e314f74",
			"type": "text",
			"x": 356,
			"y": 741.3,
			"width": 195.51583862304688,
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
			"seed": 1021,
			"version": 5,
			"versionNonce": 1839488305,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Hook [Component Group]",
			"originalText": "Hook [Component Group]",
			"rawText": "Hook [Component Group]",
			"fontSize": 18,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "aL",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "use_booking_workflow",
			"type": "rectangle",
			"x": 372,
			"y": 614,
			"width": 212,
			"height": 118,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 1933576799,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_wf_hook"
				},
				{
					"type": "arrow",
					"id": "r_wh_api"
				}
			],
			"updated": 1796031438881,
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
			"id": "fddecdac",
			"type": "text",
			"x": 391.9841079711914,
			"y": 636.2,
			"width": 172.0317840576172,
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
				"g-use_booking_workflow"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1023,
			"version": 5,
			"versionNonce": 1751355153,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "useBookingWorkflow\n[Component: React hook]\nFilter, page loader,\narchive and restore",
			"originalText": "useBookingWorkflow\n[Component: React hook]\nFilter, page loader,\narchive and restore",
			"rawText": "useBookingWorkflow\n[Component: React hook]\nFilter, page loader,\narchive and restore",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "aN",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "use_booking_detail",
			"type": "rectangle",
			"x": 650,
			"y": 614,
			"width": 212,
			"height": 118,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 1823303295,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_dt_hook"
				},
				{
					"type": "arrow",
					"id": "r_dh_api"
				}
			],
			"updated": 1796031438881,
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
			"id": "a820a9a3",
			"type": "text",
			"x": 669.9841079711914,
			"y": 636.2,
			"width": 172.0317840576172,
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
				"g-use_booking_detail"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1025,
			"version": 5,
			"versionNonce": 203523313,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "useBookingDetail\n[Component: React hook]\nLoads one booking,\nreloads after a decision",
			"originalText": "useBookingDetail\n[Component: React hook]\nLoads one booking,\nreloads after a decision",
			"rawText": "useBookingDetail\n[Component: React hook]\nLoads one booking,\nreloads after a decision",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "aP",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "use_booking_decision",
			"type": "rectangle",
			"x": 938,
			"y": 614,
			"width": 212,
			"height": 118,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 1683635871,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_dc_hook"
				},
				{
					"type": "arrow",
					"id": "r_ch_api"
				}
			],
			"updated": 1796031438881,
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
			"id": "1c4f6bd9",
			"type": "text",
			"x": 957.9841079711914,
			"y": 636.2,
			"width": 172.0317840576172,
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
				"g-use_booking_decision"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1027,
			"version": 5,
			"versionNonce": 1415954129,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "useBookingDecision\n[Component: React hook]\nRuns an action, rechecks\nan unknown outcome",
			"originalText": "useBookingDecision\n[Component: React hook]\nRuns an action, rechecks\nan unknown outcome",
			"rawText": "useBookingDecision\n[Component: React hook]\nRuns an action, rechecks\nan unknown outcome",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "aR",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "booking_api",
			"type": "rectangle",
			"x": 520,
			"y": 850,
			"width": 542,
			"height": 84,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 1559696063,
			"isDeleted": false,
			"boundElements": [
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
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "aS",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "f18cbb28",
			"type": "text",
			"x": 559.2642364501953,
			"y": 864.4,
			"width": 463.4715270996094,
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
				"g-booking_api"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1029,
			"version": 5,
			"versionNonce": 1606925489,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Booking API\n[Component: TypeScript service]\nLists, reads, approves, cancels, archives and retries funds over REST",
			"originalText": "Booking API\n[Component: TypeScript service]\nLists, reads, approves, cancels, archives and retries funds over REST",
			"rawText": "Booking API\n[Component: TypeScript service]\nLists, reads, approves, cancels, archives and retries funds over REST",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "aT",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "booking_mapper",
			"type": "rectangle",
			"x": 90,
			"y": 846,
			"width": 250,
			"height": 92,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 790913759,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_api_mapper"
				}
			],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "aU",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "d9db3916",
			"type": "text",
			"x": 108.59211730957031,
			"y": 855.2,
			"width": 212.81576538085938,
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
				"g-booking_mapper"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1031,
			"version": 5,
			"versionNonce": 233766545,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Booking Mapper\n[Component: TypeScript]\nDTO to view model and allowed\nactions",
			"originalText": "Booking Mapper\n[Component: TypeScript]\nDTO to view model and allowed\nactions",
			"rawText": "Booking Mapper\n[Component: TypeScript]\nDTO to view model and allowed\nactions",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "aV",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "headless_components",
			"type": "rectangle",
			"x": 24,
			"y": 112,
			"width": 292,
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
				"g-headless_components"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 1032,
			"version": 5,
			"versionNonce": 1265807103,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_ui_headless"
				},
				{
					"type": "arrow",
					"id": "r_headless_row"
				}
			],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "aW",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "b6bea193",
			"type": "text",
			"x": 65.67210388183594,
			"y": 125.2,
			"width": 208.65579223632812,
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
				"g-headless_components"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1033,
			"version": 5,
			"versionNonce": 1569916017,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Headless Components\n[Container: React hooks]\nTable behaviour; no service, no\nbusiness terms",
			"originalText": "Headless Components\n[Container: React hooks]\nTable behaviour; no service, no\nbusiness terms",
			"rawText": "Headless Components\n[Container: React hooks]\nTable behaviour; no service, no\nbusiness terms",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "aX",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "utility",
			"type": "rectangle",
			"x": 24,
			"y": 1070,
			"width": 270,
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
			"seed": 1034,
			"version": 5,
			"versionNonce": 1013085983,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_hook_util"
				}
			],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "aY",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "64f10998",
			"type": "text",
			"x": 46.00813293457031,
			"y": 1088.2,
			"width": 225.98373413085938,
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
				"g-utility"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1035,
			"version": 5,
			"versionNonce": 175853137,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Utility\n[Container: TypeScript]\nValidation, money, dates, branch\ntime zone",
			"originalText": "Utility\n[Container: TypeScript]\nValidation, money, dates, branch\ntime zone",
			"rawText": "Utility\n[Container: TypeScript]\nValidation, money, dates, branch\ntime zone",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "aZ",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "reusable_components",
			"type": "rectangle",
			"x": 968,
			"y": 112,
			"width": 196,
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
				"g-reusable_components"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 1036,
			"version": 5,
			"versionNonce": 1751399231,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_ui_reuse"
				}
			],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "aa",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "1e68a054",
			"type": "text",
			"x": 986.3841018676758,
			"y": 125.2,
			"width": 159.23179626464844,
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
				"g-reusable_components"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1037,
			"version": 5,
			"versionNonce": 1803508785,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Reusable Components\n[Container: React, CSS]\nStyled buttons, fields,\ntables, dialogs",
			"originalText": "Reusable Components\n[Container: React, CSS]\nStyled buttons, fields,\ntables, dialogs",
			"rawText": "Reusable Components\n[Container: React, CSS]\nStyled buttons, fields,\ntables, dialogs",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "ab",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "state_management",
			"type": "rectangle",
			"x": 950,
			"y": 1070,
			"width": 214,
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
				"g-state_management"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 1038,
			"version": 5,
			"versionNonce": 332954463,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_hook_state"
				}
			],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "ac",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "3e141ca6",
			"type": "text",
			"x": 970.0560989379883,
			"y": 1079,
			"width": 173.88780212402344,
			"height": 92,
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
			"seed": 1039,
			"version": 5,
			"versionNonce": 277261841,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "State Management\n[Container: Redux\nToolkit]\nSession, cities, notices; in\nmemory only",
			"originalText": "State Management\n[Container: Redux\nToolkit]\nSession, cities, notices; in\nmemory only",
			"rawText": "State Management\n[Container: Redux\nToolkit]\nSession, cities, notices; in\nmemory only",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "ad",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "http_util",
			"type": "rectangle",
			"x": 668,
			"y": 1070,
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
				"g-http_util"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 1040,
			"version": 5,
			"versionNonce": 588232575,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_api_http"
				},
				{
					"type": "arrow",
					"id": "r_http_gw"
				}
			],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "ae",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "08f671dc",
			"type": "text",
			"x": 688.9281387329102,
			"y": 1088.2,
			"width": 218.1437225341797,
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
				"g-http_util"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1041,
			"version": 5,
			"versionNonce": 545833969,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "HttpUtil\n[Container: Axios]\nREST helper class: token header,\nerrors, safe retry",
			"originalText": "HttpUtil\n[Container: Axios]\nREST helper class: token header,\nerrors, safe retry",
			"rawText": "HttpUtil\n[Container: Axios]\nREST helper class: token header,\nerrors, safe retry",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "af",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "api_gateway",
			"type": "rectangle",
			"x": 380,
			"y": 1300,
			"width": 280,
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
			"seed": 1042,
			"version": 5,
			"versionNonce": 474640287,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_http_gw"
				},
				{
					"type": "arrow",
					"id": "r_gw_booking"
				}
			],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "ag",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "886a3149",
			"type": "text",
			"x": 400.7841262817383,
			"y": 1314.4,
			"width": 238.43174743652344,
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
				"g-api_gateway"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1043,
			"version": 5,
			"versionNonce": 2005736913,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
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
			"index": "ah",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "booking_service-back1",
			"type": "rectangle",
			"x": 890,
			"y": 1310,
			"width": 270,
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
				"g-booking_service"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 1044,
			"version": 5,
			"versionNonce": 1773740991,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"index": "ai",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "booking_service",
			"type": "rectangle",
			"x": 880,
			"y": 1300,
			"width": 270,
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
				"g-booking_service"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 1045,
			"version": 5,
			"versionNonce": 78330801,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_gw_booking"
				}
			],
			"updated": 1796031438881,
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
			"id": "de0fbd1c",
			"type": "text",
			"x": 907.3681106567383,
			"y": 1314.4,
			"width": 215.26377868652344,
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
				"g-booking_service"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1046,
			"version": 5,
			"versionNonce": 1534874591,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Booking Service x 2\n[Container: Spring Boot]\nReservations, approval, escrow",
			"originalText": "Booking Service x 2\n[Container: Spring Boot]\nReservations, approval, escrow",
			"rawText": "Booking Service x 2\n[Container: Spring Boot]\nReservations, approval, escrow",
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
			"id": "r_page_workflow",
			"type": "arrow",
			"x": 478,
			"y": 218,
			"width": 0,
			"height": 136,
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
			"version": 5,
			"versionNonce": 1745526161,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					136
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
					0.2437,
					1
				]
			},
			"endBinding": {
				"elementId": "booking_workflow",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"index": "al",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "461a27d9",
			"type": "text",
			"x": 486,
			"y": 244,
			"width": 81.19990539550781,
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
			"version": 5,
			"versionNonce": 1772388351,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Renders list\n[props]",
			"originalText": "Renders list\n[props]",
			"rawText": "Renders list\n[props]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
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
			"id": "r_page_detail",
			"type": "arrow",
			"x": 700,
			"y": 218,
			"width": 0,
			"height": 136,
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
			"version": 5,
			"versionNonce": 1357038449,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					136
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
					0.9375,
					1
				]
			},
			"endBinding": {
				"elementId": "booking_detail",
				"mode": "orbit",
				"fixedPoint": [
					0.2358,
					0
				]
			},
			"index": "an",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "7b1b5e18",
			"type": "text",
			"x": 708,
			"y": 244,
			"width": 99.08787536621094,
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
			"seed": 1050,
			"version": 5,
			"versionNonce": 909256735,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Renders detail\n[props]",
			"originalText": "Renders detail\n[props]",
			"rawText": "Renders detail\n[props]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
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
			"id": "r_workflow_row",
			"type": "arrow",
			"x": 366,
			"y": 419,
			"width": 108,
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
			"version": 5,
			"versionNonce": 461057361,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					-108,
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
					0,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "booking_row",
				"mode": "orbit",
				"fixedPoint": [
					1,
					0.5001
				]
			},
			"index": "ap",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "792b5d25",
			"type": "text",
			"x": 273.43204498291016,
			"y": 358,
			"width": 77.13591003417969,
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
			"seed": 1052,
			"version": 5,
			"versionNonce": 1326828607,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Supplies as\ntemplate\n[props]",
			"originalText": "Supplies as\ntemplate\n[props]",
			"rawText": "Supplies as\ntemplate\n[props]",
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
			"id": "r_detail_decision",
			"type": "arrow",
			"x": 868,
			"y": 419,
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
			"seed": 1053,
			"version": 5,
			"versionNonce": 791370545,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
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
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false,
			"startBinding": {
				"elementId": "booking_detail",
				"mode": "orbit",
				"fixedPoint": [
					1,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "decision_panel",
				"mode": "orbit",
				"fixedPoint": [
					0,
					0.5001
				]
			},
			"index": "ar",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "4784cf2b",
			"type": "text",
			"x": 871.8080291748047,
			"y": 376,
			"width": 56.383941650390625,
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
			"seed": 1054,
			"version": 5,
			"versionNonce": 808447071,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Renders\n[props]",
			"originalText": "Renders\n[props]",
			"rawText": "Renders\n[props]",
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
			"id": "r_ui_headless",
			"type": "arrow",
			"x": 386,
			"y": 354,
			"width": 64,
			"height": 186,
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
			"version": 5,
			"versionNonce": 475712785,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-186
				],
				[
					-64,
					-186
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
					0.066,
					0
				]
			},
			"endBinding": {
				"elementId": "headless_components",
				"mode": "orbit",
				"fixedPoint": [
					1,
					0.56
				]
			},
			"index": "at",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "b106ff54",
			"type": "text",
			"x": 259.13616943359375,
			"y": 236,
			"width": 118.86383056640625,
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
			"seed": 1056,
			"version": 5,
			"versionNonce": 89196671,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Passes loader,\nactions, template\n[props]",
			"originalText": "Passes loader,\nactions, template\n[props]",
			"rawText": "Passes loader,\nactions, template\n[props]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "right",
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
			"id": "r_headless_row",
			"type": "arrow",
			"x": 70,
			"y": 218,
			"width": 0,
			"height": 136,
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
			"version": 5,
			"versionNonce": 2055275249,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					136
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
					0.1575,
					1
				]
			},
			"endBinding": {
				"elementId": "booking_row",
				"mode": "orbit",
				"fixedPoint": [
					0.1415,
					0
				]
			},
			"index": "av",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "5f89621a",
			"type": "text",
			"x": 78,
			"y": 244,
			"width": 132.39979553222656,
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
			"seed": 1058,
			"version": 5,
			"versionNonce": 741974175,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Renders rows\nthrough passed\ntemplate [callback]",
			"originalText": "Renders rows\nthrough passed\ntemplate [callback]",
			"rawText": "Renders rows\nthrough passed\ntemplate [callback]",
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
			"id": "r_ui_reuse",
			"type": "arrow",
			"x": 1100,
			"y": 334,
			"width": 0,
			"height": 116,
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
			"version": 5,
			"versionNonce": 103120081,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-116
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
					0.9505,
					0
				]
			},
			"endBinding": {
				"elementId": "reusable_components",
				"mode": "orbit",
				"fixedPoint": [
					0.6735,
					1
				]
			},
			"index": "ax",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "06f4c5cb",
			"type": "text",
			"x": 988.3041076660156,
			"y": 244,
			"width": 103.69589233398438,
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
			"seed": 1060,
			"version": 5,
			"versionNonce": 1989817535,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Uses buttons,\nfields, dialogs,\nbadges [props]",
			"originalText": "Uses buttons,\nfields, dialogs,\nbadges [props]",
			"rawText": "Uses buttons,\nfields, dialogs,\nbadges [props]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "right",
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
			"id": "r_wf_hook",
			"type": "arrow",
			"x": 478,
			"y": 484,
			"width": 0,
			"height": 124,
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
			"version": 5,
			"versionNonce": 2128591537,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					124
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
					1
				]
			},
			"endBinding": {
				"elementId": "use_booking_workflow",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"index": "az",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "5de579f9",
			"type": "text",
			"x": 486,
			"y": 538,
			"width": 132.11184692382812,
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
			"versionNonce": 739460319,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "User filters, pages,\narchives [hook call]",
			"originalText": "User filters, pages,\narchives [hook call]",
			"rawText": "User filters, pages,\narchives [hook call]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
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
			"id": "r_dt_hook",
			"type": "arrow",
			"x": 756,
			"y": 484,
			"width": 0,
			"height": 124,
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
			"version": 5,
			"versionNonce": 1163345041,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					124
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
					1
				]
			},
			"endBinding": {
				"elementId": "use_booking_detail",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"index": "b01",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "09014e90",
			"type": "text",
			"x": 764,
			"y": 538,
			"width": 112.76788330078125,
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
			"versionNonce": 1278562559,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Opens a booking\n[hook call]",
			"originalText": "Opens a booking\n[hook call]",
			"rawText": "Opens a booking\n[hook call]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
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
			"id": "r_dc_hook",
			"type": "arrow",
			"x": 1044,
			"y": 484,
			"width": 0,
			"height": 124,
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
			"version": 5,
			"versionNonce": 960725617,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					124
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
					0.5001,
					1
				]
			},
			"endBinding": {
				"elementId": "use_booking_decision",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"index": "b03",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "e4136eb0",
			"type": "text",
			"x": 1052,
			"y": 529,
			"width": 73.79194641113281,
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
			"seed": 1066,
			"version": 5,
			"versionNonce": 276879647,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Confirms a\ndecision\n[hook call]",
			"originalText": "Confirms a\ndecision\n[hook call]",
			"rawText": "Confirms a\ndecision\n[hook call]",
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
			"id": "r_hook_util",
			"type": "arrow",
			"x": 340,
			"y": 680,
			"width": 300,
			"height": 384,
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
			"version": 5,
			"versionNonce": 1466698833,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					-300,
					0
				],
				[
					-300,
					384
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
					0,
					0.4762
				]
			},
			"endBinding": {
				"elementId": "utility",
				"mode": "orbit",
				"fixedPoint": [
					0.0593,
					0
				]
			},
			"index": "b05",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "b5a4c9fa",
			"type": "text",
			"x": 60,
			"y": 636,
			"width": 115.72787475585938,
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
			"versionNonce": 778460479,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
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
			"index": "b06",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_hook_state",
			"type": "arrow",
			"x": 1128,
			"y": 774,
			"width": 0,
			"height": 290,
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
			"version": 5,
			"versionNonce": 396909105,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					290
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
					0.9654,
					1
				]
			},
			"endBinding": {
				"elementId": "state_management",
				"mode": "orbit",
				"fixedPoint": [
					0.8318,
					0
				]
			},
			"index": "b07",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "73596e53",
			"type": "text",
			"x": 975.7921600341797,
			"y": 944,
			"width": 144.2078399658203,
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
			"seed": 1070,
			"version": 5,
			"versionNonce": 1497783647,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Reads session, cities;\nposts notices\n[selector, dispatch]",
			"originalText": "Reads session, cities;\nposts notices\n[selector, dispatch]",
			"rawText": "Reads session, cities;\nposts notices\n[selector, dispatch]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "right",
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
			"id": "r_wh_api",
			"type": "arrow",
			"x": 574,
			"y": 738,
			"width": 0,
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
			"seed": 1071,
			"version": 5,
			"versionNonce": 182447121,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					106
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
					0.9528,
					1
				]
			},
			"endBinding": {
				"elementId": "booking_api",
				"mode": "orbit",
				"fixedPoint": [
					0.0996,
					0
				]
			},
			"index": "b09",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "1928aad8",
			"type": "text",
			"x": 582,
			"y": 783,
			"width": 101.47189331054688,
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
			"seed": 1072,
			"version": 5,
			"versionNonce": 74537343,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Lists, archives,\nrestores\n[function call]",
			"originalText": "Lists, archives,\nrestores\n[function call]",
			"rawText": "Lists, archives,\nrestores\n[function call]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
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
			"id": "r_dh_api",
			"type": "arrow",
			"x": 756,
			"y": 738,
			"width": 0,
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
			"seed": 1073,
			"version": 5,
			"versionNonce": 956973553,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					106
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
					0.5001,
					1
				]
			},
			"endBinding": {
				"elementId": "booking_api",
				"mode": "orbit",
				"fixedPoint": [
					0.4354,
					0
				]
			},
			"index": "b0B",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "adf849c5",
			"type": "text",
			"x": 764,
			"y": 792,
			"width": 127.21586608886719,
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
			"versionNonce": 1697108383,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Reads one booking\n[function call]",
			"originalText": "Reads one booking\n[function call]",
			"rawText": "Reads one booking\n[function call]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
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
			"id": "r_ch_api",
			"type": "arrow",
			"x": 960,
			"y": 738,
			"width": 0,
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
			"seed": 1075,
			"version": 5,
			"versionNonce": 1060035537,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					106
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
					0.1038,
					1
				]
			},
			"endBinding": {
				"elementId": "booking_api",
				"mode": "orbit",
				"fixedPoint": [
					0.8118,
					0
				]
			},
			"index": "b0D",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "a9690bb0",
			"type": "text",
			"x": 968,
			"y": 783,
			"width": 128.84786987304688,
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
			"seed": 1076,
			"version": 5,
			"versionNonce": 882525631,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Approves, cancels,\nretries, rechecks\n[function call]",
			"originalText": "Approves, cancels,\nretries, rechecks\n[function call]",
			"rawText": "Approves, cancels,\nretries, rechecks\n[function call]",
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
			"id": "r_api_mapper",
			"type": "arrow",
			"x": 514,
			"y": 892,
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
			"seed": 1077,
			"version": 5,
			"versionNonce": 761608625,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					-168,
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
					0,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "booking_mapper",
				"mode": "orbit",
				"fixedPoint": [
					1,
					0.5001
				]
			},
			"index": "b0F",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "ce4a7257",
			"type": "text",
			"x": 381.86405181884766,
			"y": 848,
			"width": 96.27189636230469,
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
			"versionNonce": 837367263,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Converts DTO\n[function call]",
			"originalText": "Converts DTO\n[function call]",
			"rawText": "Converts DTO\n[function call]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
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
			"id": "r_api_http",
			"type": "arrow",
			"x": 840,
			"y": 940,
			"width": 0,
			"height": 124,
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
			"version": 5,
			"versionNonce": 617929617,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					124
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
					0.5904,
					1
				]
			},
			"endBinding": {
				"elementId": "http_util",
				"mode": "orbit",
				"fixedPoint": [
					0.6615,
					0
				]
			},
			"index": "b0H",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "9cacef9e",
			"type": "text",
			"x": 691.7441558837891,
			"y": 958,
			"width": 140.25584411621094,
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
			"seed": 1080,
			"version": 5,
			"versionNonce": 1680155135,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Sends REST requests\n[function call]",
			"originalText": "Sends REST requests\n[function call]",
			"rawText": "Sends REST requests\n[function call]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "right",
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
			"id": "r_http_gw",
			"type": "arrow",
			"x": 760,
			"y": 1186,
			"width": 240,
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
			"seed": 1081,
			"version": 5,
			"versionNonce": 901071217,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					86
				],
				[
					-240,
					86
				],
				[
					-240,
					108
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
					0.3538,
					1
				]
			},
			"endBinding": {
				"elementId": "api_gateway",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"index": "b0J",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "1917c678",
			"type": "text",
			"x": 521.2642059326172,
			"y": 1229,
			"width": 228.7357940673828,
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
			"versionNonce": 474909215,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Calls /api/v1/bookings with JWE\n[REST/HTTPS, JSON]",
			"originalText": "Calls /api/v1/bookings with JWE\n[REST/HTTPS, JSON]",
			"rawText": "Calls /api/v1/bookings with JWE\n[REST/HTTPS, JSON]",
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
			"id": "r_gw_booking",
			"type": "arrow",
			"x": 666,
			"y": 1342,
			"width": 208,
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
			"seed": 1083,
			"version": 5,
			"versionNonce": 2102258513,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					208,
					0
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
					1,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "booking_service",
				"mode": "orbit",
				"fixedPoint": [
					0,
					0.5001
				]
			},
			"index": "b0L",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "81cd8f63",
			"type": "text",
			"x": 700.8160705566406,
			"y": 1348,
			"width": 138.36785888671875,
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
			"seed": 1084,
			"version": 5,
			"versionNonce": 928378431,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Routes /bookings to\nhealthy instance\n[REST/HTTPS]",
			"originalText": "Routes /bookings to\nhealthy instance\n[REST/HTTPS]",
			"rawText": "Routes /bookings to\nhealthy instance\n[REST/HTTPS]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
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
			"id": "legend-frame",
			"type": "rectangle",
			"x": 300,
			"y": 1442,
			"width": 880,
			"height": 154,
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
			"version": 5,
			"versionNonce": 66476337,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"index": "b0N",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "8019907e",
			"type": "text",
			"x": 316,
			"y": 1448,
			"width": 54.70195007324219,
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
			"seed": 1087,
			"version": 5,
			"versionNonce": 538693215,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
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
			"index": "b0O",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "legend-box0",
			"type": "rectangle",
			"x": 316,
			"y": 1476,
			"width": 46,
			"height": 17,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 1528171281,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"index": "b0P",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "346be28a",
			"type": "text",
			"x": 374,
			"y": 1475,
			"width": 78.17591857910156,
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
			"version": 5,
			"versionNonce": 292596351,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0Q",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "legend-box1",
			"type": "rectangle",
			"x": 316,
			"y": 1499,
			"width": 46,
			"height": 17,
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
			"version": 5,
			"versionNonce": 2065989873,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"index": "b0R",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "1f1c8daf",
			"type": "text",
			"x": 374,
			"y": 1498,
			"width": 210.36778259277344,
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
			"version": 5,
			"versionNonce": 404030111,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0S",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "legend-bnd",
			"type": "rectangle",
			"x": 316,
			"y": 1522,
			"width": 46,
			"height": 17,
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
			"version": 5,
			"versionNonce": 1638480593,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"index": "b0T",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "1da66657",
			"type": "text",
			"x": 374,
			"y": 1521,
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
			"seed": 1093,
			"version": 5,
			"versionNonce": 1421432511,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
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
			"index": "b0U",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "legend-ar0",
			"type": "arrow",
			"x": 316,
			"y": 1553,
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
			"seed": 1094,
			"version": 5,
			"versionNonce": 1866184881,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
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
			"index": "b0V",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "ccdc2cb6",
			"type": "text",
			"x": 374,
			"y": 1544,
			"width": 139.98385620117188,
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
			"version": 5,
			"versionNonce": 2113808095,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0W",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "legend-ar1",
			"type": "arrow",
			"x": 316,
			"y": 1576,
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
			"seed": 1096,
			"version": 5,
			"versionNonce": 92502673,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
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
			"index": "b0X",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "973cda29",
			"type": "text",
			"x": 374,
			"y": 1567,
			"width": 241.3596954345703,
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
			"version": 5,
			"versionNonce": 578024191,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0Y",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "06aa2b88",
			"type": "text",
			"x": 700,
			"y": 1475,
			"width": 385.9836120605469,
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
			"seed": 1098,
			"version": 5,
			"versionNonce": 1698168945,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nArrow on a group = every component in it.\nStacked boxes = number of running instances.\nOther containers are shown as black boxes (ARCH-D04).",
			"originalText": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nArrow on a group = every component in it.\nStacked boxes = number of running instances.\nOther containers are shown as black boxes (ARCH-D04).",
			"rawText": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nArrow on a group = every component in it.\nStacked boxes = number of running instances.\nOther containers are shown as black boxes (ARCH-D04).",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0Z",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "assets",
			"type": "rectangle",
			"x": 758,
			"y": 112,
			"width": 192,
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
				"g-assets-b"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 102184758,
			"version": 3,
			"versionNonce": 714816287,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_ui_assets"
				}
			],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"customData": {
				"legacyTextWrap": true
			},
			"created": null,
			"hasTextLink": false,
			"index": "b0a"
		},
		{
			"id": "d12astx1",
			"type": "text",
			"x": 773.4161071777344,
			"y": 134.4,
			"width": 161.16778564453125,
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
				"g-assets-b"
			],
			"frameId": null,
			"roundness": null,
			"seed": 105059110,
			"version": 3,
			"versionNonce": 1277217361,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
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
			"created": null,
			"labelPosition": null,
			"baseFontSize": null,
			"index": "b0b"
		},
		{
			"id": "r_ui_assets",
			"type": "arrow",
			"x": 840,
			"y": 334,
			"width": 0,
			"height": 116,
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
			"seed": 119928662,
			"version": 4,
			"versionNonce": 451182399,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-116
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
			"created": null,
			"hasTextLink": false,
			"index": "b0c"
		},
		{
			"id": "d12aslb1",
			"type": "text",
			"x": 848,
			"y": 253,
			"width": 96.99189758300781,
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
			"seed": 105059110,
			"version": 3,
			"versionNonce": 1393907761,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031438881,
			"link": null,
			"locked": false,
			"text": "Loads images,\nicons [import]",
			"originalText": "Loads images,\nicons [import]",
			"rawText": "Loads images,\nicons [import]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"created": null,
			"labelPosition": null,
			"baseFontSize": null,
			"index": "b0d"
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
		"scrollX": 440.8229942865596,
		"scrollY": 378.1830091122566,
		"zoom": {
			"value": 0.594913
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