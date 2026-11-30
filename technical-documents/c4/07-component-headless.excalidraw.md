---
excalidraw-plugin: parsed
excalidraw-autoexport: svg
tags: [c4, excalidraw, component, frontend, headless-component, pps]
aliases: [Headless Components Component Diagram]
---

# ✏️ C4 L3 — Headless Components

> [!abstract] Tóm tắt
> Frontend component diagram 2/2 (ARCH-D03): headless component của Booking Components, vẽ từ D13.

**Điều hướng:** ⬆ [[technical-documents/c4/00-index|C4 Architecture]] · [[technical-documents/c4/07-component-headless|Đặc tả C4 07]]

## 🔗 Liên kết kiến thức

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/01-headless-components-walkthrough|D13 Walkthrough]]

%%
# Excalidraw Data

## Text Elements
[Component Diagram] Headless Components ^4e8cac62

Provider Portal, Team 17. v1, 2026-11-30, drawn from D13 (content approved 2026-11-28, PQ-59); this diagram is not yet reviewed.
Frontend component diagram 2 of 2 (ARCH-D03): the headless component of Booking Components (diagram 1). ^f2839699

Provider Web App [Frontend subsystem] ^ea8ee854

Headless Components [Container: React hooks] ^abf78030

Booking Components
[Container: React]
Booking list: rows with status
badges ^65e24ebd

Property Components
[Container: React]
Room list: cards with images ^3780846e

Reusable Components
[Container: React, CSS]
Styled Button, Label and TextField, Dialog ^441b07e2

Headless Table
[Component: React]
No markup; gives rows, states and props to its template ^7bcc778d

Headless Action
Button
[Component: React]
Passes state to the
button it renders ^5bb199d0

Headless Confirm
[Component: React]
Passes open state
and handlers to a
dialog ^6cd62e88

Headless Form Field
[Component: React]
Passes label, value
and error to a field ^5f18eb08

useHeadlessTable
[Component: React hook]
Combines loading, selection and refresh; keyboard and aria attributes ^ef6b4569

useActionButton
[Component: React
hook]
Blocks a second click
while pending; error
state ^f097181a

useConfirm
[Component: React
hook]
Open, close, focus,
waits for the answer ^97768f0c

useFormField
[Component: React
hook]
Value, touched,
error, links label to
field ^6b33935e

usePagedLoader
[Component: React
hook]
Keyset pages, cancel,
ignores late answers ^ab9f2bae

useSelection
[Component: React
hook]
Selected row IDs,
kept across refresh ^670c37f0

usePolling
[Component: React
hook]
Repeats while the tab
is visible ^614319c9

Passes
loadBookings,
row actions,
BookingRow
[props] ^0c63fef3

Calls loader,
action, row
template
[callback] ^18fda5b6

Passes
loadRooms,
row actions,
RoomCard
[props] ^803f144f

Calls loader,
action, card
template
[callback] ^7b68d54c

Button gives
action and
look [props] ^6b809359

Dialog gives
texts and
look [props] ^9dec224a

TextField
gives rule
and look
[props] ^00da9106

Uses state and handlers
[hook call] ^a4b36d13

Uses state
and handlers
[hook call] ^3f8a4b03

Uses state
and handlers
[hook call] ^8c7ddb43

Uses state
and handlers
[hook call] ^d080c6f9

Loads pages
[hook call] ^37a8567f

Tracks selection
[hook call] ^d6cf9135

Schedules refresh
[hook call] ^ca7d7e7a

Legend ^0dcf3530

Component ^ed0259b0

Container, internals not shown ^05ccf859

Boundary or group (dashed frame) ^0684d996

Props or hook call ^33505b48

Callback to the caller's function ^9ee06631

Text in [brackets] on an arrow is the channel.
Arrow points from caller to callee.
Stacked boxes = number of running instances (none here).
Other containers are shown as black boxes (ARCH-D04).
There is no arrow to HttpUtil, State Management
or the gateway on purpose (H2). ^fd8ef1cd

Provider Portal [Software System] ^c7pplabl

UI [Component Group] ^c7uilabl

Hook [Component Group] ^c7hklabl

Uses styled elements [props] ^c7bkrelb

Uses styled
elements
[props] ^c7prrelb

## Drawing
```json
{
	"type": "excalidraw",
	"version": 2,
	"source": "https://github.com/zsviczian/obsidian-excalidraw-plugin/releases/tag/2.29.4",
	"elements": [
		{
			"id": "4e8cac62",
			"type": "text",
			"x": 0,
			"y": 0,
			"width": 533.3717041015625,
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
			"versionNonce": 844382857,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "[Component Diagram] Headless Components",
			"originalText": "[Component Diagram] Headless Components",
			"rawText": "[Component Diagram] Headless Components",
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
			"id": "f2839699",
			"type": "text",
			"x": 0,
			"y": 40,
			"width": 903.4231567382812,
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
			"versionNonce": 965984465,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Provider Portal, Team 17. v1, 2026-11-30, drawn from D13 (content approved 2026-11-28, PQ-59); this diagram is not yet reviewed.\nFrontend component diagram 2 of 2 (ARCH-D03): the headless component of Booking Components (diagram 1).",
			"originalText": "Provider Portal, Team 17. v1, 2026-11-30, drawn from D13 (content approved 2026-11-28, PQ-59); this diagram is not yet reviewed.\nFrontend component diagram 2 of 2 (ARCH-D03): the headless component of Booking Components (diagram 1).",
			"rawText": "Provider Portal, Team 17. v1, 2026-11-30, drawn from D13 (content approved 2026-11-28, PQ-59); this diagram is not yet reviewed.\nFrontend component diagram 2 of 2 (ARCH-D03): the headless component of Booking Components (diagram 1).",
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
			"id": "web_boundary",
			"type": "rectangle",
			"x": 8,
			"y": 98,
			"width": 1164,
			"height": 996,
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
			"versionNonce": 1724394249,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"index": "a2",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "ea8ee854",
			"type": "text",
			"x": 22,
			"y": 1067.3,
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
			"seed": 1003,
			"version": 5,
			"versionNonce": 621846609,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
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
			"index": "a3",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "headless_components",
			"type": "rectangle",
			"x": 14,
			"y": 396,
			"width": 1152,
			"height": 662,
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
			"versionNonce": 631964553,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"index": "a4",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "abf78030",
			"type": "text",
			"x": 28,
			"y": 1031.3,
			"width": 361.6916809082031,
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
			"versionNonce": 1556451281,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Headless Components [Container: React hooks]",
			"originalText": "Headless Components [Container: React hooks]",
			"rawText": "Headless Components [Container: React hooks]",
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
			"x": 32,
			"y": 174,
			"width": 268,
			"height": 106,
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
			"version": 5,
			"versionNonce": 597609481,
			"isDeleted": false,
			"boundElements": [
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
					"id": "r_bk_reuse"
				}
			],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "a6",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "65e24ebd",
			"type": "text",
			"x": 65.32009887695312,
			"y": 190.2,
			"width": 201.35980224609375,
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
				"g-booking_components"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1007,
			"version": 6,
			"versionNonce": 1857690961,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189579,
			"link": null,
			"locked": false,
			"text": "Booking Components\n[Container: React]\nBooking list: rows with status\nbadges",
			"originalText": "Booking Components\n[Container: React]\nBooking list: rows with status\nbadges",
			"rawText": "Booking Components\n[Container: React]\nBooking list: rows with status\nbadges",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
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
			"id": "property_components",
			"type": "rectangle",
			"x": 330,
			"y": 174,
			"width": 230,
			"height": 106,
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
			"version": 5,
			"versionNonce": 822445193,
			"isDeleted": false,
			"boundElements": [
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
					"id": "r_pr_reuse"
				}
			],
			"updated": 1795963189343,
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
			"id": "3780846e",
			"type": "text",
			"x": 348.4241027832031,
			"y": 199.4,
			"width": 193.15179443359375,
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
			"version": 5,
			"versionNonce": 722443985,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Property Components\n[Container: React]\nRoom list: cards with images",
			"originalText": "Property Components\n[Container: React]\nRoom list: cards with images",
			"rawText": "Property Components\n[Container: React]\nRoom list: cards with images",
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
			"id": "reusable_components",
			"type": "rectangle",
			"x": 696,
			"y": 174,
			"width": 452,
			"height": 106,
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
			"version": 5,
			"versionNonce": 1107373321,
			"isDeleted": false,
			"boundElements": [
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
				},
				{
					"type": "arrow",
					"id": "r_bk_reuse"
				},
				{
					"type": "arrow",
					"id": "r_pr_reuse"
				}
			],
			"updated": 1795963189343,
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
			"id": "441b07e2",
			"type": "text",
			"x": 779.8961791992188,
			"y": 199.4,
			"width": 284.2076416015625,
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
			"version": 5,
			"versionNonce": 2002828881,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Reusable Components\n[Container: React, CSS]\nStyled Button, Label and TextField, Dialog",
			"originalText": "Reusable Components\n[Container: React, CSS]\nStyled Button, Label and TextField, Dialog",
			"rawText": "Reusable Components\n[Container: React, CSS]\nStyled Button, Label and TextField, Dialog",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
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
			"id": "headless_table",
			"type": "rectangle",
			"x": 32,
			"y": 424,
			"width": 568,
			"height": 130,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 1987298697,
			"isDeleted": false,
			"boundElements": [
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
			"updated": 1795963189343,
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
			"id": "7bcc778d",
			"type": "text",
			"x": 126.59222412109375,
			"y": 461.4,
			"width": 378.8155517578125,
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
				"g-headless_table"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1013,
			"version": 5,
			"versionNonce": 1801579985,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Headless Table\n[Component: React]\nNo markup; gives rows, states and props to its template",
			"originalText": "Headless Table\n[Component: React]\nNo markup; gives rows, states and props to its template",
			"rawText": "Headless Table\n[Component: React]\nNo markup; gives rows, states and props to its template",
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
			"id": "headless_action_button",
			"type": "rectangle",
			"x": 616,
			"y": 424,
			"width": 176,
			"height": 130,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 570379785,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_re_ab"
				},
				{
					"type": "arrow",
					"id": "r_ab_h"
				}
			],
			"updated": 1795963189343,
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
			"id": "5bb199d0",
			"type": "text",
			"x": 635.9520874023438,
			"y": 443,
			"width": 136.0958251953125,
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
				"g-headless_action_button"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1015,
			"version": 5,
			"versionNonce": 915483985,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Headless Action\nButton\n[Component: React]\nPasses state to the\nbutton it renders",
			"originalText": "Headless Action\nButton\n[Component: React]\nPasses state to the\nbutton it renders",
			"rawText": "Headless Action\nButton\n[Component: React]\nPasses state to the\nbutton it renders",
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
			"id": "headless_confirm",
			"type": "rectangle",
			"x": 804,
			"y": 424,
			"width": 170,
			"height": 130,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 1409664649,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_re_cf"
				},
				{
					"type": "arrow",
					"id": "r_cf_h"
				}
			],
			"updated": 1795963189343,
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
			"id": "6cd62e88",
			"type": "text",
			"x": 820.9520874023438,
			"y": 443,
			"width": 136.0958251953125,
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
				"g-headless_confirm"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1017,
			"version": 5,
			"versionNonce": 1756134609,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Headless Confirm\n[Component: React]\nPasses open state\nand handlers to a\ndialog",
			"originalText": "Headless Confirm\n[Component: React]\nPasses open state\nand handlers to a\ndialog",
			"rawText": "Headless Confirm\n[Component: React]\nPasses open state\nand handlers to a\ndialog",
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
			"id": "headless_form_field",
			"type": "rectangle",
			"x": 986,
			"y": 424,
			"width": 162,
			"height": 130,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 1604923145,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_re_ff"
				},
				{
					"type": "arrow",
					"id": "r_ff_h"
				}
			],
			"updated": 1795963189343,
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
			"id": "5f18eb08",
			"type": "text",
			"x": 998.9520874023438,
			"y": 452.2,
			"width": 136.0958251953125,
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
				"g-headless_form_field"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1019,
			"version": 5,
			"versionNonce": 1773263953,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Headless Form Field\n[Component: React]\nPasses label, value\nand error to a field",
			"originalText": "Headless Form Field\n[Component: React]\nPasses label, value\nand error to a field",
			"rawText": "Headless Form Field\n[Component: React]\nPasses label, value\nand error to a field",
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
			"id": "use_headless_table",
			"type": "rectangle",
			"x": 32,
			"y": 670,
			"width": 568,
			"height": 130,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 1674282889,
			"isDeleted": false,
			"boundElements": [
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
			"updated": 1795963189343,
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
			"id": "ef6b4569",
			"type": "text",
			"x": 78.82424926757812,
			"y": 707.4,
			"width": 474.35150146484375,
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
				"g-use_headless_table"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1021,
			"version": 5,
			"versionNonce": 1910459345,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "useHeadlessTable\n[Component: React hook]\nCombines loading, selection and refresh; keyboard and aria attributes",
			"originalText": "useHeadlessTable\n[Component: React hook]\nCombines loading, selection and refresh; keyboard and aria attributes",
			"rawText": "useHeadlessTable\n[Component: React hook]\nCombines loading, selection and refresh; keyboard and aria attributes",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "center",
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
			"id": "use_action_button",
			"type": "rectangle",
			"x": 616,
			"y": 670,
			"width": 176,
			"height": 130,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 1393479689,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_ab_h"
				}
			],
			"updated": 1795963189343,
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
			"id": "f097181a",
			"type": "text",
			"x": 633.9360733032227,
			"y": 679.8,
			"width": 140.1278533935547,
			"height": 110.39999999999999,
			"angle": 0,
			"strokeColor": "#ffffff",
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
			"version": 5,
			"versionNonce": 28494673,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "useActionButton\n[Component: React\nhook]\nBlocks a second click\nwhile pending; error\nstate",
			"originalText": "useActionButton\n[Component: React\nhook]\nBlocks a second click\nwhile pending; error\nstate",
			"rawText": "useActionButton\n[Component: React\nhook]\nBlocks a second click\nwhile pending; error\nstate",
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
			"id": "use_confirm",
			"type": "rectangle",
			"x": 804,
			"y": 670,
			"width": 170,
			"height": 130,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 2077558921,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_cf_h"
				}
			],
			"updated": 1795963189343,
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
			"id": "97768f0c",
			"type": "text",
			"x": 819.4800643920898,
			"y": 689,
			"width": 139.0398712158203,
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
				"g-use_confirm"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1025,
			"version": 5,
			"versionNonce": 1508530897,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "useConfirm\n[Component: React\nhook]\nOpen, close, focus,\nwaits for the answer",
			"originalText": "useConfirm\n[Component: React\nhook]\nOpen, close, focus,\nwaits for the answer",
			"rawText": "useConfirm\n[Component: React\nhook]\nOpen, close, focus,\nwaits for the answer",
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
			"id": "use_form_field",
			"type": "rectangle",
			"x": 986,
			"y": 670,
			"width": 162,
			"height": 130,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 272642313,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_ff_h"
				}
			],
			"updated": 1795963189343,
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
			"id": "6b33935e",
			"type": "text",
			"x": 1002.0320816040039,
			"y": 679.8,
			"width": 129.9358367919922,
			"height": 110.39999999999999,
			"angle": 0,
			"strokeColor": "#ffffff",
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
			"version": 5,
			"versionNonce": 1938029137,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "useFormField\n[Component: React\nhook]\nValue, touched,\nerror, links label to\nfield",
			"originalText": "useFormField\n[Component: React\nhook]\nValue, touched,\nerror, links label to\nfield",
			"rawText": "useFormField\n[Component: React\nhook]\nValue, touched,\nerror, links label to\nfield",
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
			"id": "use_paged_loader",
			"type": "rectangle",
			"x": 32,
			"y": 882,
			"width": 180,
			"height": 108,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 775047561,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_h_load"
				}
			],
			"updated": 1795963189343,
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
			"id": "ab9f2bae",
			"type": "text",
			"x": 48.95208740234375,
			"y": 890,
			"width": 146.0958251953125,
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
				"g-use_paged_loader"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1029,
			"version": 6,
			"versionNonce": 1111774673,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189593,
			"link": null,
			"locked": false,
			"text": "usePagedLoader\n[Component: React\nhook]\nKeyset pages, cancel,\nignores late answers",
			"originalText": "usePagedLoader\n[Component: React\nhook]\nKeyset pages, cancel,\nignores late answers",
			"rawText": "usePagedLoader\n[Component: React\nhook]\nKeyset pages, cancel,\nignores late answers",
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
			"id": "use_selection",
			"type": "rectangle",
			"x": 226,
			"y": 882,
			"width": 180,
			"height": 108,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 1733120521,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_h_sel"
				}
			],
			"updated": 1795963189343,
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
			"id": "670c37f0",
			"type": "text",
			"x": 250.95206451416016,
			"y": 890,
			"width": 130.0958709716797,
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
				"g-use_selection"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1031,
			"version": 5,
			"versionNonce": 940927313,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "useSelection\n[Component: React\nhook]\nSelected row IDs,\nkept across refresh",
			"originalText": "useSelection\n[Component: React\nhook]\nSelected row IDs,\nkept across refresh",
			"rawText": "useSelection\n[Component: React\nhook]\nSelected row IDs,\nkept across refresh",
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
			"id": "use_polling",
			"type": "rectangle",
			"x": 420,
			"y": 882,
			"width": 180,
			"height": 108,
			"angle": 0,
			"strokeColor": "#154360",
			"backgroundColor": "#1F618D",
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
			"version": 5,
			"versionNonce": 1223903881,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_h_poll"
				}
			],
			"updated": 1795963189343,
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
			"id": "614319c9",
			"type": "text",
			"x": 437.52010345458984,
			"y": 890,
			"width": 144.9597930908203,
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
				"g-use_polling"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1033,
			"version": 5,
			"versionNonce": 642332881,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "usePolling\n[Component: React\nhook]\nRepeats while the tab\nis visible",
			"originalText": "usePolling\n[Component: React\nhook]\nRepeats while the tab\nis visible",
			"rawText": "usePolling\n[Component: React\nhook]\nRepeats while the tab\nis visible",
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
			"id": "r_bk_tbl",
			"type": "arrow",
			"x": 72,
			"y": 286,
			"width": 0,
			"height": 132,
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
			"version": 6,
			"versionNonce": 238513361,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189579,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					132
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
					0.1493,
					1
				]
			},
			"endBinding": {
				"elementId": "headless_table",
				"mode": "orbit",
				"fixedPoint": [
					0.0704,
					0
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
			"id": "0c63fef3",
			"type": "text",
			"x": 80,
			"y": 292,
			"width": 97.80790710449219,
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
			"seed": 1035,
			"version": 5,
			"versionNonce": 1280776273,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Passes\nloadBookings,\nrow actions,\nBookingRow\n[props]",
			"originalText": "Passes\nloadBookings,\nrow actions,\nBookingRow\n[props]",
			"rawText": "Passes\nloadBookings,\nrow actions,\nBookingRow\n[props]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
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
			"id": "r_tbl_bk",
			"type": "arrow",
			"x": 204,
			"y": 418,
			"width": 0,
			"height": 132,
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
			"version": 6,
			"versionNonce": 6212689,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189580,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-132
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
					0.3028,
					0
				]
			},
			"endBinding": {
				"elementId": "booking_components",
				"mode": "orbit",
				"fixedPoint": [
					0.6418,
					1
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
			"id": "18fda5b6",
			"type": "text",
			"x": 212,
			"y": 292,
			"width": 85.02389526367188,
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
			"seed": 1037,
			"version": 5,
			"versionNonce": 1149044689,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Calls loader,\naction, row\ntemplate\n[callback]",
			"originalText": "Calls loader,\naction, row\ntemplate\n[callback]",
			"rawText": "Calls loader,\naction, row\ntemplate\n[callback]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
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
			"id": "r_pr_tbl",
			"type": "arrow",
			"x": 364,
			"y": 286,
			"width": 0,
			"height": 132,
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
			"version": 6,
			"versionNonce": 91110353,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189580,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					132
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
					0.1478,
					1
				]
			},
			"endBinding": {
				"elementId": "headless_table",
				"mode": "orbit",
				"fixedPoint": [
					0.5845,
					0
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
			"id": "803f144f",
			"type": "text",
			"x": 372,
			"y": 292,
			"width": 83.99992370605469,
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
			"seed": 1039,
			"version": 5,
			"versionNonce": 825821009,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Passes\nloadRooms,\nrow actions,\nRoomCard\n[props]",
			"originalText": "Passes\nloadRooms,\nrow actions,\nRoomCard\n[props]",
			"rawText": "Passes\nloadRooms,\nrow actions,\nRoomCard\n[props]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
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
			"id": "r_tbl_pr",
			"type": "arrow",
			"x": 496,
			"y": 418,
			"width": 0,
			"height": 132,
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
			"version": 6,
			"versionNonce": 635681617,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189581,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-132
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
					0.8169,
					0
				]
			},
			"endBinding": {
				"elementId": "property_components",
				"mode": "orbit",
				"fixedPoint": [
					0.7217,
					1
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
			"id": "7b68d54c",
			"type": "text",
			"x": 504,
			"y": 292,
			"width": 85.02389526367188,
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
			"seed": 1041,
			"version": 5,
			"versionNonce": 893982417,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Calls loader,\naction, card\ntemplate\n[callback]",
			"originalText": "Calls loader,\naction, card\ntemplate\n[callback]",
			"rawText": "Calls loader,\naction, card\ntemplate\n[callback]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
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
			"id": "r_re_ab",
			"type": "arrow",
			"x": 740,
			"y": 286,
			"width": 0,
			"height": 132,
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
			"version": 6,
			"versionNonce": 712854225,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189582,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					132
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
					0.0973,
					1
				]
			},
			"endBinding": {
				"elementId": "headless_action_button",
				"mode": "orbit",
				"fixedPoint": [
					0.7045,
					0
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
			"id": "6b809359",
			"type": "text",
			"x": 748,
			"y": 301,
			"width": 85.95191955566406,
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
			"seed": 1043,
			"version": 5,
			"versionNonce": 1806382673,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Button gives\naction and\nlook [props]",
			"originalText": "Button gives\naction and\nlook [props]",
			"rawText": "Button gives\naction and\nlook [props]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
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
			"id": "r_re_cf",
			"type": "arrow",
			"x": 888,
			"y": 286,
			"width": 0,
			"height": 132,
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
			"version": 6,
			"versionNonce": 339274321,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189582,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					132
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
					0.4248,
					1
				]
			},
			"endBinding": {
				"elementId": "headless_confirm",
				"mode": "orbit",
				"fixedPoint": [
					0.4941,
					0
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
			"id": "9dec224a",
			"type": "text",
			"x": 896,
			"y": 301,
			"width": 84.09590148925781,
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
			"seed": 1045,
			"version": 5,
			"versionNonce": 1604150737,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Dialog gives\ntexts and\nlook [props]",
			"originalText": "Dialog gives\ntexts and\nlook [props]",
			"rawText": "Dialog gives\ntexts and\nlook [props]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "aj",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_re_ff",
			"type": "arrow",
			"x": 1050,
			"y": 286,
			"width": 0,
			"height": 132,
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
			"version": 6,
			"versionNonce": 341088721,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189583,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					132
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
					0.7832,
					1
				]
			},
			"endBinding": {
				"elementId": "headless_form_field",
				"mode": "orbit",
				"fixedPoint": [
					0.3951,
					0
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
			"id": "00da9106",
			"type": "text",
			"x": 1058,
			"y": 292,
			"width": 66.1119384765625,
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
			"seed": 1047,
			"version": 5,
			"versionNonce": 77440337,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "TextField\ngives rule\nand look\n[props]",
			"originalText": "TextField\ngives rule\nand look\n[props]",
			"rawText": "TextField\ngives rule\nand look\n[props]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "al",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_t_h",
			"type": "arrow",
			"x": 316,
			"y": 560,
			"width": 0,
			"height": 104,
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
			"version": 6,
			"versionNonce": 72243537,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189586,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					104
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
					0.5001,
					1
				]
			},
			"endBinding": {
				"elementId": "use_headless_table",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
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
			"id": "a4b36d13",
			"type": "text",
			"x": 324,
			"y": 600,
			"width": 162.2078094482422,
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
			"seed": 1049,
			"version": 5,
			"versionNonce": 778695889,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Uses state and handlers\n[hook call]",
			"originalText": "Uses state and handlers\n[hook call]",
			"rawText": "Uses state and handlers\n[hook call]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "an",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_ab_h",
			"type": "arrow",
			"x": 660,
			"y": 560,
			"width": 0,
			"height": 104,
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
			"version": 6,
			"versionNonce": 1575233745,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189586,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					104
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
					0.25,
					1
				]
			},
			"endBinding": {
				"elementId": "use_action_button",
				"mode": "orbit",
				"fixedPoint": [
					0.25,
					0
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
			"id": "3f8a4b03",
			"type": "text",
			"x": 668,
			"y": 591,
			"width": 88.94390869140625,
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
			"seed": 1051,
			"version": 5,
			"versionNonce": 151016529,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Uses state\nand handlers\n[hook call]",
			"originalText": "Uses state\nand handlers\n[hook call]",
			"rawText": "Uses state\nand handlers\n[hook call]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "ap",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_cf_h",
			"type": "arrow",
			"x": 848,
			"y": 560,
			"width": 0,
			"height": 104,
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
			"version": 6,
			"versionNonce": 856950865,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189587,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					104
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
					0.2588,
					1
				]
			},
			"endBinding": {
				"elementId": "use_confirm",
				"mode": "orbit",
				"fixedPoint": [
					0.2588,
					0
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
			"id": "8c7ddb43",
			"type": "text",
			"x": 856,
			"y": 591,
			"width": 88.94390869140625,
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
			"seed": 1053,
			"version": 5,
			"versionNonce": 278840273,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Uses state\nand handlers\n[hook call]",
			"originalText": "Uses state\nand handlers\n[hook call]",
			"rawText": "Uses state\nand handlers\n[hook call]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "ar",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_ff_h",
			"type": "arrow",
			"x": 1030,
			"y": 560,
			"width": 0,
			"height": 104,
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
			"version": 6,
			"versionNonce": 639367121,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189588,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					104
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
					0.2716,
					1
				]
			},
			"endBinding": {
				"elementId": "use_form_field",
				"mode": "orbit",
				"fixedPoint": [
					0.2716,
					0
				]
			},
			"customData": {
				"legacyTextWrap": true
			},
			"index": "as",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "d080c6f9",
			"type": "text",
			"x": 1038,
			"y": 591,
			"width": 88.94390869140625,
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
			"seed": 1055,
			"version": 5,
			"versionNonce": 163791697,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Uses state\nand handlers\n[hook call]",
			"originalText": "Uses state\nand handlers\n[hook call]",
			"rawText": "Uses state\nand handlers\n[hook call]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "at",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_h_load",
			"type": "arrow",
			"x": 122,
			"y": 806,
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
			"seed": 1056,
			"version": 6,
			"versionNonce": 1635383121,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189589,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					70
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
					0.1585,
					1
				]
			},
			"endBinding": {
				"elementId": "use_paged_loader",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"customData": {
				"legacyTextWrap": true
			},
			"index": "au",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "37a8567f",
			"type": "text",
			"x": 130,
			"y": 823,
			"width": 83.07191467285156,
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
			"seed": 1057,
			"version": 5,
			"versionNonce": 2032915153,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Loads pages\n[hook call]",
			"originalText": "Loads pages\n[hook call]",
			"rawText": "Loads pages\n[hook call]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "av",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_h_sel",
			"type": "arrow",
			"x": 316,
			"y": 806,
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
			"seed": 1058,
			"version": 6,
			"versionNonce": 267126481,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189591,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					70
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
					0.5001,
					1
				]
			},
			"endBinding": {
				"elementId": "use_selection",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"customData": {
				"legacyTextWrap": true
			},
			"index": "aw",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "d6cf9135",
			"type": "text",
			"x": 324,
			"y": 823,
			"width": 108.73587036132812,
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
			"seed": 1059,
			"version": 5,
			"versionNonce": 467038801,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Tracks selection\n[hook call]",
			"originalText": "Tracks selection\n[hook call]",
			"rawText": "Tracks selection\n[hook call]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "ax",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_h_poll",
			"type": "arrow",
			"x": 510,
			"y": 806,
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
			"seed": 1060,
			"version": 6,
			"versionNonce": 1416635985,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189592,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					70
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
					0.8415,
					1
				]
			},
			"endBinding": {
				"elementId": "use_polling",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"customData": {
				"legacyTextWrap": true
			},
			"index": "ay",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "ca7d7e7a",
			"type": "text",
			"x": 518,
			"y": 823,
			"width": 120.59187316894531,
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
			"seed": 1061,
			"version": 5,
			"versionNonce": 1593909713,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Schedules refresh\n[hook call]",
			"originalText": "Schedules refresh\n[hook call]",
			"rawText": "Schedules refresh\n[hook call]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "az",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "legend-frame",
			"type": "rectangle",
			"x": 300,
			"y": 1142,
			"width": 880,
			"height": 166,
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
			"version": 5,
			"versionNonce": 1015173769,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"index": "b02",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "0dcf3530",
			"type": "text",
			"x": 316,
			"y": 1148,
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
			"seed": 1064,
			"version": 5,
			"versionNonce": 1024372945,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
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
			"index": "b03",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "legend-box0",
			"type": "rectangle",
			"x": 316,
			"y": 1178,
			"width": 46,
			"height": 16,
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
			"seed": 1065,
			"version": 5,
			"versionNonce": 548682505,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"index": "b04",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "ed0259b0",
			"type": "text",
			"x": 374,
			"y": 1177,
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
			"seed": 1066,
			"version": 5,
			"versionNonce": 1538101329,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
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
			"index": "b05",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "legend-box1",
			"type": "rectangle",
			"x": 316,
			"y": 1201,
			"width": 46,
			"height": 16,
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
			"version": 5,
			"versionNonce": 1737823113,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"index": "b06",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "05ccf859",
			"type": "text",
			"x": 374,
			"y": 1200,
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
			"seed": 1068,
			"version": 5,
			"versionNonce": 306479057,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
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
			"index": "b07",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "legend-bnd",
			"type": "rectangle",
			"x": 316,
			"y": 1224,
			"width": 46,
			"height": 16,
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
			"version": 5,
			"versionNonce": 1036442633,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"index": "b08",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "0684d996",
			"type": "text",
			"x": 374,
			"y": 1223,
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
			"seed": 1070,
			"version": 5,
			"versionNonce": 1196523345,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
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
			"index": "b09",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "legend-ar0",
			"type": "arrow",
			"x": 316,
			"y": 1255,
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
			"seed": 1071,
			"version": 5,
			"versionNonce": 1806406793,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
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
			"index": "b0A",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "33505b48",
			"type": "text",
			"x": 374,
			"y": 1246,
			"width": 119.9998779296875,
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
			"version": 5,
			"versionNonce": 1636994769,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0B",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "legend-ar1",
			"type": "arrow",
			"x": 316,
			"y": 1278,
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
			"seed": 1073,
			"version": 5,
			"versionNonce": 1566915849,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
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
			"index": "b0C",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "9ee06631",
			"type": "text",
			"x": 374,
			"y": 1269,
			"width": 212.70375061035156,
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
			"version": 5,
			"versionNonce": 1074114129,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0D",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "fd8ef1cd",
			"type": "text",
			"x": 700,
			"y": 1177,
			"width": 394.9276123046875,
			"height": 110.39999999999999,
			"angle": 0,
			"strokeColor": "#1a1a1a",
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
			"version": 5,
			"versionNonce": 718656905,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795963189343,
			"link": null,
			"locked": false,
			"text": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nStacked boxes = number of running instances (none here).\nOther containers are shown as black boxes (ARCH-D04).\nThere is no arrow to HttpUtil, State Management\nor the gateway on purpose (H2).",
			"originalText": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nStacked boxes = number of running instances (none here).\nOther containers are shown as black boxes (ARCH-D04).\nThere is no arrow to HttpUtil, State Management\nor the gateway on purpose (H2).",
			"rawText": "Text in [brackets] on an arrow is the channel.\nArrow points from caller to callee.\nStacked boxes = number of running instances (none here).\nOther containers are shown as black boxes (ARCH-D04).\nThere is no arrow to HttpUtil, State Management\nor the gateway on purpose (H2).",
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
			"id": "pp_boundary",
			"type": "rectangle",
			"x": 0,
			"y": 90,
			"width": 1180,
			"height": 1040,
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
			"seed": 117900790,
			"version": 3,
			"versionNonce": 491715455,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031446803,
			"link": null,
			"locked": false,
			"created": null,
			"hasTextLink": false,
			"index": "b0F"
		},
		{
			"id": "c7pplabl",
			"type": "text",
			"x": 14,
			"y": 1103.3,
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
			"seed": 104036103,
			"version": 3,
			"versionNonce": 1607450609,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031446803,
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
			"created": null,
			"labelPosition": null,
			"baseFontSize": null,
			"index": "b0G"
		},
		{
			"id": "ui_group",
			"type": "rectangle",
			"x": 22,
			"y": 406,
			"width": 1136,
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
			"seed": 123114998,
			"version": 3,
			"versionNonce": 369177503,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031446803,
			"link": null,
			"locked": false,
			"created": null,
			"hasTextLink": false,
			"index": "b0H"
		},
		{
			"id": "c7uilabl",
			"type": "text",
			"x": 36,
			"y": 559.3,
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
			"seed": 104036182,
			"version": 3,
			"versionNonce": 747936209,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031446803,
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
			"created": null,
			"labelPosition": null,
			"baseFontSize": null,
			"index": "b0I"
		},
		{
			"id": "hook_group",
			"type": "rectangle",
			"x": 22,
			"y": 652,
			"width": 1136,
			"height": 370,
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
			"seed": 109508342,
			"version": 3,
			"versionNonce": 133654463,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031446803,
			"link": null,
			"locked": false,
			"created": null,
			"hasTextLink": false,
			"index": "b0J"
		},
		{
			"id": "c7hklabl",
			"type": "text",
			"x": 36,
			"y": 995.3,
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
			"seed": 104035974,
			"version": 3,
			"versionNonce": 593704881,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031446803,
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
			"created": null,
			"labelPosition": null,
			"baseFontSize": null,
			"index": "b0K"
		},
		{
			"id": "r_bk_reuse",
			"type": "arrow",
			"x": 166,
			"y": 168,
			"width": 756,
			"height": 32,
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
			"version": 4,
			"versionNonce": 559028191,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031446803,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-32
				],
				[
					756,
					-32
				],
				[
					756,
					0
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
			"created": null,
			"hasTextLink": false,
			"index": "b0L"
		},
		{
			"id": "c7bkrelb",
			"type": "text",
			"x": 420,
			"y": 112,
			"width": 198.11175537109375,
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
			"seed": 104035878,
			"version": 3,
			"versionNonce": 1717770641,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031446803,
			"link": null,
			"locked": false,
			"text": "Uses styled elements [props]",
			"originalText": "Uses styled elements [props]",
			"rawText": "Uses styled elements [props]",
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
			"index": "b0M"
		},
		{
			"id": "r_pr_reuse",
			"type": "arrow",
			"x": 566,
			"y": 227,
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
			"seed": 119928583,
			"version": 4,
			"versionNonce": 2015478783,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031446803,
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
				"elementId": "property_components",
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
			"created": null,
			"hasTextLink": false,
			"index": "b0N"
		},
		{
			"id": "c7prrelb",
			"type": "text",
			"x": 574,
			"y": 166,
			"width": 78.07991027832031,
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
			"seed": 104036103,
			"version": 3,
			"versionNonce": 1724628849,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796031446803,
			"link": null,
			"locked": false,
			"text": "Uses styled\nelements\n[props]",
			"originalText": "Uses styled\nelements\n[props]",
			"rawText": "Uses styled\nelements\n[props]",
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
			"index": "b0O"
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
		"scrollX": 254.8110075464732,
		"scrollY": 309.9408108808075,
		"zoom": {
			"value": 0.725902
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