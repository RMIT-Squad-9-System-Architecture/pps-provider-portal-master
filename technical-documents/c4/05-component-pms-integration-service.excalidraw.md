---
excalidraw-plugin: parsed
excalidraw-autoexport: svg
tags: [c4, excalidraw, component, backend, pms, pps]
aliases: [PMS Integration Service Component Diagram, D11 C4 Component]
---

# ✏️ D11 — Sơ đồ Component: PMS Integration Service

> [!abstract] Tóm tắt
> Sơ đồ C4 Component của PMS Integration Service theo bốn tầng L1, sinh bằng script từ spec JSON trong đặc tả D11 (2026-11-26). Giao thức với Shared PMS là PP đề xuất chờ CP và Squad 10 (PQ-42); phần lấy từ D05, D06, D07 chờ PQ-48, PQ-52, PQ-61.

**Điều hướng:** ⬆ [[technical-documents/c4/00-index|C4 Architecture]] · [[technical-documents/c4/05-component-pms-integration-service|Đặc tả D11]]

## 🔗 Liên kết kiến thức

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough|D11 Walkthrough]]
- [[technical-documents/c4/02-container-provider-portal|D08 Backend Container]]
- [[technical-documents/c4/04-component-booking-service|D10 Booking Service Component]]

%%
# Excalidraw Data

## Text Elements
PMS Integration Service [Container: Spring Boot] x 1 instance
 ^AUE4hcRB

Domain Model layer ^fMB2xhXf

Controller layer ^MLqBz15G

Service layer ^OgK8Q17N

Repository layer ^ALfgxxEc

Security Filter ^JSsKTfBx

[Component: Spring Security] ^UbdQ3dPz

Re-checks JWE on PMS plan requests ^rDK6Uunn

PMS Subscription Controller ^Natq7Ed9

[Component: Spring MVC] ^X2Di9H9n

Serves plan purchase, status,
shared rooms, partner ratings ^l5GJxHxN

PMS Scheduler ^VFvdjsJz

[Component: Spring Scheduling] ^il6qc2Ng

Expires plans, cancels stale
orders, retries, reconciles ^bTYpDxEV

Listing Event Listener ^sL438Igs

[Component: Spring Kafka] ^tu9i9Ql5

Consumes listing changes for shared rooms ^bloDe3Pz

Partner Event Listener ^HYYgE5ay

[Component: Spring Kafka] ^X9gIcsbb

Consumes PMS publish
results and rating snapshots ^2NbG841A

Partner Request Listener ^mL4JmmzZ

[Component: Spring Kafka] ^Da9rPXAC

Consumes PMS quote,
create and cancel requests ^OuMOTTSZ

Booking Reply Listener ^dRbUWxFJ

[Component: Spring Kafka] ^uOApu6eb

Consumes Booking replies
and status changes ^WDIaHdvZ

Subscription Service ^rJI66ViU

[Component: Spring Boot] ^0XdVdB3A

Buys, captures and expires PMS plans ^3beaCDnn

Publication Service ^YvLGpQg2

[Component: Spring Boot] ^IyzBl2FL

Publishes and withdraws
rooms; stores partner ratings ^2xd53nKS

Partner Booking Relay Service ^X27kRB4F

[Component: Spring Boot] ^agb6viVg

Relays PMS bookings to
Booking; tracks correlation ^kqjom0wO

PMS Subscription ^HGm3OpPI

[Component: Domain Model] ^d1yZC9DY

SM-14 plan and SM-15 PayPal payment ^Y4478R0u

Shared Room Publication ^YGXeStNh

[Component: Domain Model] ^naVbuvvn

SM-16 shared room and listing version ^cKZpmV2g

Partner Rating Snapshot ^bBaklb3r

[Component: Domain Model] ^ez5PC3Kw

Partner rating summary received from PMS ^t8PGmu4W

Forwarded Booking ^sn3Fpug1

[Component: Domain Model] ^DmAwd3NY

SM-17 PMS booking linked to Booking ^LwGKw6jR

PMS Integration Repository ^O3JfBUrE

[Component: Spring Data JDBC] ^EG7NSvrX

Maps domain to pms_integration tables ^TqDIMw2a

Outbox Relay ^Ory2VOw9

[Component: Spring Kafka] ^o3tAU11H

Publishes outbox events to Kafka ^RFH88I2N

PayPal Client ^NytrWQvD

[Component: Resilience4j + HTTP] ^Ky8oJkie

Calls PayPal Orders with
breaker and idempotency key ^fBjMBKzh

API Gateway ^zRNleEMF

[Container: Spring Cloud Gateway] ^dNOGrpy1

Routes /pms requests to PMS Integration ^Oiy4Vmws

Discovery Service x 2 ^YdJZRhwl

[Container: Eureka] ^m5JnElMO

One credential per service ^HGZAtcsj

Kafka Broker ^s1ABh1ck

[Container: Kafka KRaft] ^n9PRTwEZ

Shared with CP; topic ACLs and quotas ^hvz8pz3h

pms_integration ^1pceRRYV

[Container: PostgreSQL] ^nPeOTRZU

Plans, publications,
forwarded bookings, ratings ^DDeUh88P

PayPal Sandbox ^JCZR6wzZ

[External System: Payment gateway] ^Ys5elp3q

Charges the 200 USD yearly PMS plan ^wgx8JMEK

Shared PMS ^rcIGJnpL

[External System: Cross-squad partner] ^FQjJt4c3

Shares rooms and bookings across squads ^7I42kWyH

Exchanges ^Ev6BftaT

Delivers ^904btR3c

Publishes ^VDDgf9i7

Sends ^iwoHnxBF

Delivers ^VmqNQbzw

Delivers ^QGOIRCTD

Reads / writes ^jdDVKAo1

Delegates ^HLaZKBLj

Passes ^M7ioMzkf

Reads / writes ^a95IBcf4

Delivers ^Ro64NEnB

Triggers ^40QepUa4

Applies ^zCULsnzX

Calls ^xCC66H4z

Checks ^MXJ04mYz

Reads ^NimnGO68

Triggers ^DgMzrxiN

Checks ^Sif8dbOc

Calls ^75yGizLt

Triggers ^FvzMa80c

Applies ^H29De2jF

Creates / captures ^YQRLSA1X

Retries ^A0e9eaX5

Reads / writes ^LIj0sR5j

Registers ^D6ULLYLr

Checks ^Mcxfrv0W

Passes ^kML2gsdH

Reads ^SZxy97S0

Routes ^CvAn9cmO

Reads / writes ^cGSdWwPc

Uses ^r4ptSwO6

Uses ^2M3reEbm

Uses ^7zWntDPM

Uses ^jcmot413

Maps ^Ex05g13Q

Maps ^AGCnjjgp

Maps ^hYeX1sTa

Maps ^HbjNNCcT

Legend ^MYasuVca

Component ^91wCCIOn

Container ^1WzToxoC

External system ^C2iAeIKf

Relationship ^VW7rOUXH

Dashed frames mark the container boundary and four layers. Arrow points from caller to callee.
Stacked boxes = number of running instances. See the specification for topic families (PQ-42). ^aPgHTlls

[Component Diagram] Provider Portal - PMS Integration Service ^t81c0eb9

RoomScanner Squad 9 | Team 17 | 2026-11-27 | D11 v1 ^t377a763

## Drawing
```json
{
	"type": "excalidraw",
	"version": 2,
	"source": "https://github.com/zsviczian/obsidian-excalidraw-plugin/releases/tag/2.29.4",
	"elements": [
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2000,
			"version": 103,
			"versionNonce": 136056505,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749491794,
			"link": null,
			"locked": false,
			"id": "t81c0eb9",
			"type": "text",
			"x": 46.48197413470098,
			"y": 92.96831190678569,
			"width": 1020.427734375,
			"height": 45,
			"text": "[Component Diagram] Provider Portal - PMS Integration Service",
			"originalText": "[Component Diagram] Provider Portal - PMS Integration Service",
			"rawText": "[Component Diagram] Provider Portal - PMS Integration Service",
			"fontSize": 36,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "a0",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#40556c",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 58173283,
			"version": 1,
			"versionNonce": 58173283,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749491794,
			"link": null,
			"locked": false,
			"id": "t377a763",
			"type": "text",
			"x": 46.48197413470098,
			"y": 145.9683119067857,
			"width": 486.9375,
			"height": 23.75,
			"text": "RoomScanner Squad 9 | Team 17 | 2026-11-27 | D11 v1",
			"originalText": "RoomScanner Squad 9 | Team 17 | 2026-11-27 | D11 v1",
			"rawText": "RoomScanner Squad 9 | Team 17 | 2026-11-27 | D11 v1",
			"fontSize": 19,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "a04",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#62788d",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "dashed",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 10
			},
			"seed": 27841,
			"version": 3,
			"versionNonce": 1464157171,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749481043,
			"link": null,
			"locked": false,
			"id": "controller_frame",
			"type": "rectangle",
			"x": 180,
			"y": 566,
			"width": 2890,
			"height": 797,
			"created": null,
			"hasTextLink": false,
			"index": "a08"
		},
		{
			"angle": 0,
			"strokeColor": "#62788d",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "dashed",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 10
			},
			"seed": 27842,
			"version": 3,
			"versionNonce": 496462013,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749481043,
			"link": null,
			"locked": false,
			"id": "service_frame",
			"type": "rectangle",
			"x": 582.4405,
			"y": 1820,
			"width": 2097.5595,
			"height": 264,
			"created": null,
			"hasTextLink": false,
			"index": "a0G"
		},
		{
			"angle": 0,
			"strokeColor": "#62788d",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "dashed",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 10
			},
			"seed": 27843,
			"version": 3,
			"versionNonce": 947801491,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749481043,
			"link": null,
			"locked": false,
			"id": "domain_frame",
			"type": "rectangle",
			"x": 582.4405,
			"y": 2677,
			"width": 2097.5595,
			"height": 264,
			"created": null,
			"hasTextLink": false,
			"index": "a0V"
		},
		{
			"angle": 0,
			"strokeColor": "#62788d",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "dashed",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 10
			},
			"seed": 27844,
			"version": 3,
			"versionNonce": 1334135069,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749481043,
			"link": null,
			"locked": false,
			"id": "repository_frame",
			"type": "rectangle",
			"x": 1255,
			"y": 3366,
			"width": 500,
			"height": 264,
			"created": null,
			"hasTextLink": false,
			"index": "a0l"
		},
		{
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
				"type": 3,
				"value": 14
			},
			"seed": 2002,
			"version": 65,
			"versionNonce": 755673811,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "3rtjeaAB",
					"type": "arrow"
				}
			],
			"updated": 1795749737799,
			"link": null,
			"locked": false,
			"id": "pms_integration_service",
			"type": "rectangle",
			"x": 140,
			"y": 434,
			"width": 2970,
			"height": 3334,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "a2",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2003,
			"version": 9,
			"versionNonce": 1835507229,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751633186,
			"locked": false,
			"id": "AUE4hcRB",
			"type": "text",
			"x": 156,
			"y": 3734,
			"width": 546.953125,
			"height": 50,
			"text": "PMS Integration Service [Container: Spring Boot] x 1 instance\n",
			"originalText": "PMS Integration Service [Container: Spring Boot] x 1 instance\n",
			"rawText": "PMS Integration Service [Container: Spring Boot] x 1 instance\n",
			"fontSize": 20,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "a3",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#34495e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2005,
			"version": 2,
			"versionNonce": 1497618259,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "fMB2xhXf",
			"type": "text",
			"x": 598.4405,
			"y": 2691,
			"width": 168.958984375,
			"height": 23.75,
			"text": "Domain Model layer",
			"originalText": "Domain Model layer",
			"rawText": "Domain Model layer",
			"fontSize": 19,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "a5",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#34495e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2006,
			"version": 2,
			"versionNonce": 788937565,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "MLqBz15G",
			"type": "text",
			"x": 196,
			"y": 580,
			"width": 128.8251953125,
			"height": 23.75,
			"text": "Controller layer",
			"originalText": "Controller layer",
			"rawText": "Controller layer",
			"fontSize": 19,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "a6",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#34495e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2007,
			"version": 2,
			"versionNonce": 1477670131,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "OgK8Q17N",
			"type": "text",
			"x": 598.4405,
			"y": 1834,
			"width": 109.81591796875,
			"height": 23.75,
			"text": "Service layer",
			"originalText": "Service layer",
			"rawText": "Service layer",
			"fontSize": 19,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "a7",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#34495e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2008,
			"version": 67,
			"versionNonce": 1246587933,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749663011,
			"link": null,
			"locked": false,
			"id": "ALfgxxEc",
			"type": "text",
			"x": 1278.6932101650386,
			"y": 3595.409884621081,
			"width": 137.27685546875,
			"height": 23.75,
			"text": "Repository layer",
			"originalText": "Repository layer",
			"rawText": "Repository layer",
			"fontSize": 19,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "a8",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"security_filter_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2009,
			"version": 7,
			"versionNonce": 1539437789,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "zWjVAyjl",
					"type": "arrow"
				},
				{
					"id": "H2qHAkf5",
					"type": "arrow"
				}
			],
			"updated": 1795749616826,
			"link": null,
			"locked": false,
			"id": "security_filter",
			"type": "rectangle",
			"x": 220,
			"y": 650,
			"width": 330,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "a9",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"security_filter_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2010,
			"version": 2,
			"versionNonce": 1613416477,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "JSsKTfBx",
			"type": "text",
			"x": 320.82080078125,
			"y": 674.25,
			"width": 128.3583984375,
			"height": 26.25,
			"text": "Security Filter",
			"originalText": "Security Filter",
			"rawText": "Security Filter",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aA",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"security_filter_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2011,
			"version": 2,
			"versionNonce": 584782899,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "UbdQ3dPz",
			"type": "text",
			"x": 287.034912109375,
			"y": 704.25,
			"width": 195.93017578125,
			"height": 18.75,
			"text": "[Component: Spring Security]",
			"originalText": "[Component: Spring Security]",
			"rawText": "[Component: Spring Security]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aB",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"security_filter_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2012,
			"version": 2,
			"versionNonce": 1530248317,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "rDK6Uunn",
			"type": "text",
			"x": 264.39697265625,
			"y": 728.25,
			"width": 241.2060546875,
			"height": 17.5,
			"text": "Re-checks JWE on PMS plan requests",
			"originalText": "Re-checks JWE on PMS plan requests",
			"rawText": "Re-checks JWE on PMS plan requests",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aC",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_subscription_controller_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2013,
			"version": 332,
			"versionNonce": 647228509,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "H2qHAkf5",
					"type": "arrow"
				},
				{
					"id": "EN3l79Zk",
					"type": "arrow"
				},
				{
					"id": "5QWGqqox",
					"type": "arrow"
				}
			],
			"updated": 1795749991782,
			"link": null,
			"locked": false,
			"id": "pms_subscription_controller",
			"type": "rectangle",
			"x": 220,
			"y": 1183,
			"width": 330,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "aD",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_subscription_controller_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2014,
			"version": 326,
			"versionNonce": 1556026141,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685520936,
			"link": null,
			"locked": false,
			"id": "Natq7Ed9",
			"type": "text",
			"x": 253.1142578125,
			"y": 1198.5,
			"width": 263.771484375,
			"height": 26.25,
			"text": "PMS Subscription Controller",
			"originalText": "PMS Subscription Controller",
			"rawText": "PMS Subscription Controller",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aE",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_subscription_controller_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2015,
			"version": 326,
			"versionNonce": 549779763,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685520936,
			"link": null,
			"locked": false,
			"id": "X2Di9H9n",
			"type": "text",
			"x": 297.4609375,
			"y": 1228.5,
			"width": 175.078125,
			"height": 18.75,
			"text": "[Component: Spring MVC]",
			"originalText": "[Component: Spring MVC]",
			"rawText": "[Component: Spring MVC]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aF",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_subscription_controller_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2016,
			"version": 326,
			"versionNonce": 1963501437,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685520936,
			"link": null,
			"locked": false,
			"id": "l5GJxHxN",
			"type": "text",
			"x": 292.783203125,
			"y": 1252.5,
			"width": 184.43359375,
			"height": 35,
			"text": "Serves plan purchase, status,\nshared rooms, partner ratings",
			"originalText": "Serves plan purchase, status,\nshared rooms, partner ratings",
			"rawText": "Serves plan purchase, status,\nshared rooms, partner ratings",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aG",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_scheduler_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2017,
			"version": 9,
			"versionNonce": 1046977299,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "2Nb5m18P",
					"type": "arrow"
				},
				{
					"id": "g2uSpV5K",
					"type": "arrow"
				},
				{
					"id": "WUxdiuGi",
					"type": "arrow"
				}
			],
			"updated": 1795750977073,
			"link": null,
			"locked": false,
			"id": "pms_scheduler",
			"type": "rectangle",
			"x": 622.4405,
			"y": 1183,
			"width": 372.55949999999996,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "aH",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_scheduler_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2018,
			"version": 2,
			"versionNonce": 1757106589,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "VFvdjsJz",
			"type": "text",
			"x": 735.7688339843751,
			"y": 1198.5,
			"width": 145.90283203125,
			"height": 26.25,
			"text": "PMS Scheduler",
			"originalText": "PMS Scheduler",
			"rawText": "PMS Scheduler",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aI",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_scheduler_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2019,
			"version": 2,
			"versionNonce": 277996211,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "il6qc2Ng",
			"type": "text",
			"x": 700.7356308593751,
			"y": 1228.5,
			"width": 215.96923828125,
			"height": 18.75,
			"text": "[Component: Spring Scheduling]",
			"originalText": "[Component: Spring Scheduling]",
			"rawText": "[Component: Spring Scheduling]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aJ",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_scheduler_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2020,
			"version": 2,
			"versionNonce": 1677268477,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "bTYpDxEV",
			"type": "text",
			"x": 722.3447617187501,
			"y": 1252.5,
			"width": 172.7509765625,
			"height": 35,
			"text": "Expires plans, cancels stale\norders, retries, reconciles",
			"originalText": "Expires plans, cancels stale\norders, retries, reconciles",
			"rawText": "Expires plans, cancels stale\norders, retries, reconciles",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aK",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"listing_event_listener_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2021,
			"version": 7,
			"versionNonce": 78897683,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "SIGFtSGv",
					"type": "arrow"
				},
				{
					"id": "s4JtZ8sW",
					"type": "arrow"
				}
			],
			"updated": 1795749929771,
			"link": null,
			"locked": false,
			"id": "listing_event_listener",
			"type": "rectangle",
			"x": 1295.9259478602526,
			"y": 1183,
			"width": 420,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "aL",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"listing_event_listener_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2022,
			"version": 78,
			"versionNonce": 1724274259,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749825375,
			"link": null,
			"locked": false,
			"id": "sL438Igs",
			"type": "text",
			"x": 1405.5350787196276,
			"y": 1207.25,
			"width": 200.78173828125,
			"height": 26.25,
			"text": "Listing Event Listener",
			"originalText": "Listing Event Listener",
			"rawText": "Listing Event Listener",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aM",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"listing_event_listener_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2023,
			"version": 78,
			"versionNonce": 787354611,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749825375,
			"link": null,
			"locked": false,
			"id": "tu9i9Ql5",
			"type": "text",
			"x": 1415.8746783290026,
			"y": 1237.25,
			"width": 180.1025390625,
			"height": 18.75,
			"text": "[Component: Spring Kafka]",
			"originalText": "[Component: Spring Kafka]",
			"rawText": "[Component: Spring Kafka]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aN",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"listing_event_listener_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2024,
			"version": 78,
			"versionNonce": 1116544403,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749825375,
			"link": null,
			"locked": false,
			"id": "bloDe3Pz",
			"type": "text",
			"x": 1369.3610064540026,
			"y": 1261.25,
			"width": 273.1298828125,
			"height": 17.5,
			"text": "Consumes listing changes for shared rooms",
			"originalText": "Consumes listing changes for shared rooms",
			"rawText": "Consumes listing changes for shared rooms",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aO",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"partner_event_listener_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2025,
			"version": 6,
			"versionNonce": 299936403,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "RLTiOh3B",
					"type": "arrow"
				},
				{
					"id": "ZIOUVGnr",
					"type": "arrow"
				}
			],
			"updated": 1795749806201,
			"link": null,
			"locked": false,
			"id": "partner_event_listener",
			"type": "rectangle",
			"x": 1920,
			"y": 1183,
			"width": 330,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "aP",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"partner_event_listener_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2026,
			"version": 2,
			"versionNonce": 502995741,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "HYYgE5ay",
			"type": "text",
			"x": 1980.528076171875,
			"y": 1198.5,
			"width": 208.94384765625,
			"height": 26.25,
			"text": "Partner Event Listener",
			"originalText": "Partner Event Listener",
			"rawText": "Partner Event Listener",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aQ",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"partner_event_listener_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2027,
			"version": 2,
			"versionNonce": 657289523,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "X9gIcsbb",
			"type": "text",
			"x": 1994.94873046875,
			"y": 1228.5,
			"width": 180.1025390625,
			"height": 18.75,
			"text": "[Component: Spring Kafka]",
			"originalText": "[Component: Spring Kafka]",
			"rawText": "[Component: Spring Kafka]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aR",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"partner_event_listener_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2028,
			"version": 2,
			"versionNonce": 1099149181,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "2NbG841A",
			"type": "text",
			"x": 1997.44873046875,
			"y": 1252.5,
			"width": 175.1025390625,
			"height": 35,
			"text": "Consumes PMS publish\nresults and rating snapshots",
			"originalText": "Consumes PMS publish\nresults and rating snapshots",
			"rawText": "Consumes PMS publish\nresults and rating snapshots",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aS",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"partner_request_listener_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2029,
			"version": 7,
			"versionNonce": 1121596371,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "TQZ7apzo",
					"type": "arrow"
				},
				{
					"id": "JoWz4h5P",
					"type": "arrow"
				}
			],
			"updated": 1795750977073,
			"link": null,
			"locked": false,
			"id": "partner_request_listener",
			"type": "rectangle",
			"x": 2310,
			"y": 1183,
			"width": 330,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "aT",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"partner_request_listener_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2030,
			"version": 2,
			"versionNonce": 599439325,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "mL4JmmzZ",
			"type": "text",
			"x": 2358.26953125,
			"y": 1198.5,
			"width": 233.4609375,
			"height": 26.25,
			"text": "Partner Request Listener",
			"originalText": "Partner Request Listener",
			"rawText": "Partner Request Listener",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aU",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"partner_request_listener_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2031,
			"version": 2,
			"versionNonce": 340983923,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "Da9rPXAC",
			"type": "text",
			"x": 2384.94873046875,
			"y": 1228.5,
			"width": 180.1025390625,
			"height": 18.75,
			"text": "[Component: Spring Kafka]",
			"originalText": "[Component: Spring Kafka]",
			"rawText": "[Component: Spring Kafka]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aV",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"partner_request_listener_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2032,
			"version": 2,
			"versionNonce": 1320268861,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "OuMOTTSZ",
			"type": "text",
			"x": 2390.94873046875,
			"y": 1252.5,
			"width": 168.1025390625,
			"height": 35,
			"text": "Consumes PMS quote,\ncreate and cancel requests",
			"originalText": "Consumes PMS quote,\ncreate and cancel requests",
			"rawText": "Consumes PMS quote,\ncreate and cancel requests",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aW",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"booking_reply_listener_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2033,
			"version": 7,
			"versionNonce": 1662516371,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "7nj1Qzdp",
					"type": "arrow"
				},
				{
					"id": "BQr1mxFd",
					"type": "arrow"
				}
			],
			"updated": 1795750977073,
			"link": null,
			"locked": false,
			"id": "booking_reply_listener",
			"type": "rectangle",
			"x": 2700,
			"y": 1183,
			"width": 330,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "aX",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"booking_reply_listener_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2034,
			"version": 2,
			"versionNonce": 239740061,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "dRbUWxFJ",
			"type": "text",
			"x": 2757.021240234375,
			"y": 1198.5,
			"width": 215.95751953125,
			"height": 26.25,
			"text": "Booking Reply Listener",
			"originalText": "Booking Reply Listener",
			"rawText": "Booking Reply Listener",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aY",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"booking_reply_listener_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2035,
			"version": 2,
			"versionNonce": 1850589107,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "uOApu6eb",
			"type": "text",
			"x": 2774.94873046875,
			"y": 1228.5,
			"width": 180.1025390625,
			"height": 18.75,
			"text": "[Component: Spring Kafka]",
			"originalText": "[Component: Spring Kafka]",
			"rawText": "[Component: Spring Kafka]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aZ",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"booking_reply_listener_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2036,
			"version": 2,
			"versionNonce": 909478141,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "WDIaHdvZ",
			"type": "text",
			"x": 2781.73486328125,
			"y": 1252.5,
			"width": 166.5302734375,
			"height": 35,
			"text": "Consumes Booking replies\nand status changes",
			"originalText": "Consumes Booking replies\nand status changes",
			"rawText": "Consumes Booking replies\nand status changes",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aa",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"subscription_service_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2037,
			"version": 17,
			"versionNonce": 902378717,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "EN3l79Zk",
					"type": "arrow"
				},
				{
					"id": "wg11m0VH",
					"type": "arrow"
				},
				{
					"id": "g2uSpV5K",
					"type": "arrow"
				},
				{
					"id": "Ss0MvmkA",
					"type": "arrow"
				},
				{
					"id": "PaEJpoNl",
					"type": "arrow"
				},
				{
					"id": "knggXz96",
					"type": "arrow"
				}
			],
			"updated": 1795751186928,
			"link": null,
			"locked": false,
			"id": "subscription_service",
			"type": "rectangle",
			"x": 622.4405,
			"y": 1904,
			"width": 372.55949999999996,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "ab",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"subscription_service_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2038,
			"version": 2,
			"versionNonce": 670392669,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "rJI66ViU",
			"type": "text",
			"x": 713.0102890625001,
			"y": 1928.25,
			"width": 191.419921875,
			"height": 26.25,
			"text": "Subscription Service",
			"originalText": "Subscription Service",
			"rawText": "Subscription Service",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "ac",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"subscription_service_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2039,
			"version": 2,
			"versionNonce": 93433587,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "0XdVdB3A",
			"type": "text",
			"x": 722.4189804687501,
			"y": 1958.25,
			"width": 172.6025390625,
			"height": 18.75,
			"text": "[Component: Spring Boot]",
			"originalText": "[Component: Spring Boot]",
			"rawText": "[Component: Spring Boot]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "ad",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"subscription_service_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2040,
			"version": 2,
			"versionNonce": 417017277,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "3beaCDnn",
			"type": "text",
			"x": 688.4931992187501,
			"y": 1982.25,
			"width": 240.4541015625,
			"height": 17.5,
			"text": "Buys, captures and expires PMS plans",
			"originalText": "Buys, captures and expires PMS plans",
			"rawText": "Buys, captures and expires PMS plans",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "ae",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"publication_service_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2041,
			"version": 24,
			"versionNonce": 1444905075,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "ZIOUVGnr",
					"type": "arrow"
				},
				{
					"id": "s4JtZ8sW",
					"type": "arrow"
				},
				{
					"id": "wg11m0VH",
					"type": "arrow"
				},
				{
					"id": "5QWGqqox",
					"type": "arrow"
				},
				{
					"id": "2Nb5m18P",
					"type": "arrow"
				},
				{
					"id": "5OTCcVfP",
					"type": "arrow"
				},
				{
					"id": "VjL5pOuu",
					"type": "arrow"
				},
				{
					"id": "7X6Fcb8S",
					"type": "arrow"
				},
				{
					"id": "7hwhxYq1",
					"type": "arrow"
				}
			],
			"updated": 1795751715206,
			"link": null,
			"locked": false,
			"id": "publication_service",
			"type": "rectangle",
			"x": 1295.803899854481,
			"y": 1904,
			"width": 420,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "af",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"publication_service_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2042,
			"version": 87,
			"versionNonce": 409525245,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751721490,
			"link": null,
			"locked": false,
			"id": "YvLGpQg2",
			"type": "text",
			"x": 1416.507757276356,
			"y": 1919.5,
			"width": 178.59228515625,
			"height": 26.25,
			"text": "Publication Service",
			"originalText": "Publication Service",
			"rawText": "Publication Service",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "ag",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"publication_service_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2043,
			"version": 87,
			"versionNonce": 776361053,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751721490,
			"link": null,
			"locked": false,
			"id": "IyzBl2FL",
			"type": "text",
			"x": 1419.502630323231,
			"y": 1949.5,
			"width": 172.6025390625,
			"height": 18.75,
			"text": "[Component: Spring Boot]",
			"originalText": "[Component: Spring Boot]",
			"rawText": "[Component: Spring Boot]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "ah",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"publication_service_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2044,
			"version": 87,
			"versionNonce": 781566141,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751721490,
			"link": null,
			"locked": false,
			"id": "2xd53nKS",
			"type": "text",
			"x": 1416.324895948231,
			"y": 1973.5,
			"width": 178.9580078125,
			"height": 35,
			"text": "Publishes and withdraws\nrooms; stores partner ratings",
			"originalText": "Publishes and withdraws\nrooms; stores partner ratings",
			"rawText": "Publishes and withdraws\nrooms; stores partner ratings",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "ai",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"partner_booking_relay_service_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2045,
			"version": 47,
			"versionNonce": 881216723,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "cX94WXMf",
					"type": "arrow"
				},
				{
					"id": "BQr1mxFd",
					"type": "arrow"
				},
				{
					"id": "JoWz4h5P",
					"type": "arrow"
				},
				{
					"id": "WUxdiuGi",
					"type": "arrow"
				},
				{
					"id": "sO44bcIx",
					"type": "arrow"
				},
				{
					"id": "Ha7hnwmG",
					"type": "arrow"
				},
				{
					"id": "7zvcyE1I",
					"type": "arrow"
				},
				{
					"id": "H34YQrtj",
					"type": "arrow"
				}
			],
			"updated": 1795751446917,
			"link": null,
			"locked": false,
			"id": "partner_booking_relay_service",
			"type": "rectangle",
			"x": 2310,
			"y": 1904,
			"width": 330,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "aj",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"partner_booking_relay_service_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2046,
			"version": 23,
			"versionNonce": 978707389,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795750977073,
			"link": null,
			"locked": false,
			"id": "X27kRB4F",
			"type": "text",
			"x": 2332.014404296875,
			"y": 1919.5,
			"width": 285.97119140625,
			"height": 26.25,
			"text": "Partner Booking Relay Service",
			"originalText": "Partner Booking Relay Service",
			"rawText": "Partner Booking Relay Service",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "ak",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"partner_booking_relay_service_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2047,
			"version": 23,
			"versionNonce": 691602067,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795750977073,
			"link": null,
			"locked": false,
			"id": "agb6viVg",
			"type": "text",
			"x": 2388.69873046875,
			"y": 1949.5,
			"width": 172.6025390625,
			"height": 18.75,
			"text": "[Component: Spring Boot]",
			"originalText": "[Component: Spring Boot]",
			"rawText": "[Component: Spring Boot]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "al",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"partner_booking_relay_service_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2048,
			"version": 23,
			"versionNonce": 1690067997,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795750977073,
			"link": null,
			"locked": false,
			"id": "kqjom0wO",
			"type": "text",
			"x": 2392.517578125,
			"y": 1973.5,
			"width": 164.96484375,
			"height": 35,
			"text": "Relays PMS bookings to\nBooking; tracks correlation",
			"originalText": "Relays PMS bookings to\nBooking; tracks correlation",
			"rawText": "Relays PMS bookings to\nBooking; tracks correlation",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "am",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"subscription_model_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2049,
			"version": 60,
			"versionNonce": 1092114355,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "PaEJpoNl",
					"type": "arrow"
				},
				{
					"id": "5OTCcVfP",
					"type": "arrow"
				},
				{
					"id": "sO44bcIx",
					"type": "arrow"
				},
				{
					"id": "4nmN3StH",
					"type": "arrow"
				}
			],
			"updated": 1795751145236,
			"link": null,
			"locked": false,
			"id": "subscription_model",
			"type": "rectangle",
			"x": 622.4405,
			"y": 2761,
			"width": 372.55949999999996,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "an",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"subscription_model_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2050,
			"version": 50,
			"versionNonce": 1033291987,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751067018,
			"link": null,
			"locked": false,
			"id": "HGm3OpPI",
			"type": "text",
			"x": 725.2688339843751,
			"y": 2785.25,
			"width": 166.90283203125,
			"height": 26.25,
			"text": "PMS Subscription",
			"originalText": "PMS Subscription",
			"rawText": "PMS Subscription",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "ao",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"subscription_model_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2051,
			"version": 50,
			"versionNonce": 582296029,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751067018,
			"link": null,
			"locked": false,
			"id": "d1yZC9DY",
			"type": "text",
			"x": 713.2563828125001,
			"y": 2815.25,
			"width": 190.927734375,
			"height": 18.75,
			"text": "[Component: Domain Model]",
			"originalText": "[Component: Domain Model]",
			"rawText": "[Component: Domain Model]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "ap",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"subscription_model_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2052,
			"version": 50,
			"versionNonce": 1745630835,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751067018,
			"link": null,
			"locked": false,
			"id": "Y4478R0u",
			"type": "text",
			"x": 683.8208359375001,
			"y": 2839.25,
			"width": 249.798828125,
			"height": 17.5,
			"text": "SM-14 plan and SM-15 PayPal payment",
			"originalText": "SM-14 plan and SM-15 PayPal payment",
			"rawText": "SM-14 plan and SM-15 PayPal payment",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aq",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"publication_model_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2053,
			"version": 9,
			"versionNonce": 686000189,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "VjL5pOuu",
					"type": "arrow"
				},
				{
					"id": "Ha7hnwmG",
					"type": "arrow"
				},
				{
					"id": "MJ8dMQ07",
					"type": "arrow"
				}
			],
			"updated": 1795751364536,
			"link": null,
			"locked": false,
			"id": "publication_model",
			"type": "rectangle",
			"x": 1295,
			"y": 2761,
			"width": 420,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "ar",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"publication_model_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2054,
			"version": 2,
			"versionNonce": 715682909,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "YGXeStNh",
			"type": "text",
			"x": 1385.931640625,
			"y": 2785.25,
			"width": 238.13671875,
			"height": 26.25,
			"text": "Shared Room Publication",
			"originalText": "Shared Room Publication",
			"rawText": "Shared Room Publication",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "as",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"publication_model_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2055,
			"version": 2,
			"versionNonce": 160254963,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "naVbuvvn",
			"type": "text",
			"x": 1409.5361328125,
			"y": 2815.25,
			"width": 190.927734375,
			"height": 18.75,
			"text": "[Component: Domain Model]",
			"originalText": "[Component: Domain Model]",
			"rawText": "[Component: Domain Model]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "at",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"publication_model_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2056,
			"version": 2,
			"versionNonce": 431218877,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "cKZpmV2g",
			"type": "text",
			"x": 1385.166015625,
			"y": 2839.25,
			"width": 239.66796875,
			"height": 17.5,
			"text": "SM-16 shared room and listing version",
			"originalText": "SM-16 shared room and listing version",
			"rawText": "SM-16 shared room and listing version",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "au",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"rating_snapshot_model_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2057,
			"version": 6,
			"versionNonce": 1257674877,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "7X6Fcb8S",
					"type": "arrow"
				},
				{
					"id": "pDhFdrMl",
					"type": "arrow"
				}
			],
			"updated": 1795751335034,
			"link": null,
			"locked": false,
			"id": "rating_snapshot_model",
			"type": "rectangle",
			"x": 1920,
			"y": 2761,
			"width": 330,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "av",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"rating_snapshot_model_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2058,
			"version": 2,
			"versionNonce": 22200605,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "bBaklb3r",
			"type": "text",
			"x": 1970.0126953125,
			"y": 2785.25,
			"width": 229.974609375,
			"height": 26.25,
			"text": "Partner Rating Snapshot",
			"originalText": "Partner Rating Snapshot",
			"rawText": "Partner Rating Snapshot",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "aw",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"rating_snapshot_model_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2059,
			"version": 2,
			"versionNonce": 51063603,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "ez5PC3Kw",
			"type": "text",
			"x": 1989.5361328125,
			"y": 2815.25,
			"width": 190.927734375,
			"height": 18.75,
			"text": "[Component: Domain Model]",
			"originalText": "[Component: Domain Model]",
			"rawText": "[Component: Domain Model]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "ax",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"rating_snapshot_model_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2060,
			"version": 2,
			"versionNonce": 1727436157,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "t8PGmu4W",
			"type": "text",
			"x": 1950.40380859375,
			"y": 2839.25,
			"width": 269.1923828125,
			"height": 17.5,
			"text": "Partner rating summary received from PMS",
			"originalText": "Partner rating summary received from PMS",
			"rawText": "Partner rating summary received from PMS",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "ay",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"forwarded_booking_model_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2061,
			"version": 9,
			"versionNonce": 1802358579,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "1uoVzhNV",
					"type": "arrow"
				},
				{
					"id": "7zvcyE1I",
					"type": "arrow"
				}
			],
			"updated": 1795751432867,
			"link": null,
			"locked": false,
			"id": "forwarded_booking_model",
			"type": "rectangle",
			"x": 2310,
			"y": 2761,
			"width": 330,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "az",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"forwarded_booking_model_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2062,
			"version": 2,
			"versionNonce": 635493853,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "sn3Fpug1",
			"type": "text",
			"x": 2383.950439453125,
			"y": 2785.25,
			"width": 182.09912109375,
			"height": 26.25,
			"text": "Forwarded Booking",
			"originalText": "Forwarded Booking",
			"rawText": "Forwarded Booking",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b00",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"forwarded_booking_model_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2063,
			"version": 2,
			"versionNonce": 1267350131,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "DmAwd3NY",
			"type": "text",
			"x": 2379.5361328125,
			"y": 2815.25,
			"width": 190.927734375,
			"height": 18.75,
			"text": "[Component: Domain Model]",
			"originalText": "[Component: Domain Model]",
			"rawText": "[Component: Domain Model]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b01",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"forwarded_booking_model_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2064,
			"version": 2,
			"versionNonce": 891492925,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "LwGKw6jR",
			"type": "text",
			"x": 2355.54541015625,
			"y": 2839.25,
			"width": 238.9091796875,
			"height": 17.5,
			"text": "SM-17 PMS booking linked to Booking",
			"originalText": "SM-17 PMS booking linked to Booking",
			"rawText": "SM-17 PMS booking linked to Booking",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b02",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_repository_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2065,
			"version": 25,
			"versionNonce": 431142419,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "LFQyh031",
					"type": "arrow"
				},
				{
					"id": "4nmN3StH",
					"type": "arrow"
				},
				{
					"id": "knggXz96",
					"type": "arrow"
				},
				{
					"id": "Gbfu0PD6",
					"type": "arrow"
				},
				{
					"id": "pDhFdrMl",
					"type": "arrow"
				},
				{
					"id": "1uoVzhNV",
					"type": "arrow"
				},
				{
					"id": "MJ8dMQ07",
					"type": "arrow"
				},
				{
					"id": "H34YQrtj",
					"type": "arrow"
				},
				{
					"id": "7hwhxYq1",
					"type": "arrow"
				}
			],
			"updated": 1795751578677,
			"link": null,
			"locked": false,
			"id": "pms_repository",
			"type": "rectangle",
			"x": 1295,
			"y": 3450,
			"width": 420,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "b03",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_repository_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2066,
			"version": 77,
			"versionNonce": 838652307,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751647840,
			"link": null,
			"locked": false,
			"id": "O3JfBUrE",
			"type": "text",
			"x": 1376.605712890625,
			"y": 3474.25,
			"width": 256.78857421875,
			"height": 26.25,
			"text": "PMS Integration Repository",
			"originalText": "PMS Integration Repository",
			"rawText": "PMS Integration Repository",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b04",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_repository_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2067,
			"version": 78,
			"versionNonce": 473114419,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751647840,
			"link": null,
			"locked": false,
			"id": "EG7NSvrX",
			"type": "text",
			"x": 1396.6162109375,
			"y": 3504.25,
			"width": 216.767578125,
			"height": 18.75,
			"text": "[Component: Spring Data JDBC]",
			"originalText": "[Component: Spring Data JDBC]",
			"rawText": "[Component: Spring Data JDBC]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b05",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_repository_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2068,
			"version": 78,
			"versionNonce": 1145948371,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751647840,
			"link": null,
			"locked": false,
			"id": "TqDIMw2a",
			"type": "text",
			"x": 1382.8212890625,
			"y": 3528.25,
			"width": 244.357421875,
			"height": 17.5,
			"text": "Maps domain to pms_integration tables",
			"originalText": "Maps domain to pms_integration tables",
			"rawText": "Maps domain to pms_integration tables",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b06",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"outbox_relay_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2069,
			"version": 8,
			"versionNonce": 1698858749,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "AencC2ng",
					"type": "arrow"
				},
				{
					"id": "Gbfu0PD6",
					"type": "arrow"
				}
			],
			"updated": 1795751320535,
			"link": null,
			"locked": false,
			"id": "outbox_relay",
			"type": "rectangle",
			"x": 2310,
			"y": 3450,
			"width": 330,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "b07",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"outbox_relay_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2070,
			"version": 2,
			"versionNonce": 1255704413,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "Ory2VOw9",
			"type": "text",
			"x": 2411.384765625,
			"y": 3474.25,
			"width": 127.23046875,
			"height": 26.25,
			"text": "Outbox Relay",
			"originalText": "Outbox Relay",
			"rawText": "Outbox Relay",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b08",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"outbox_relay_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2071,
			"version": 2,
			"versionNonce": 1381755123,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "o3tAU11H",
			"type": "text",
			"x": 2384.94873046875,
			"y": 3504.25,
			"width": 180.1025390625,
			"height": 18.75,
			"text": "[Component: Spring Kafka]",
			"originalText": "[Component: Spring Kafka]",
			"rawText": "[Component: Spring Kafka]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b09",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"outbox_relay_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2072,
			"version": 2,
			"versionNonce": 6919101,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "RFH88I2N",
			"type": "text",
			"x": 2371.490234375,
			"y": 3528.25,
			"width": 207.01953125,
			"height": 17.5,
			"text": "Publishes outbox events to Kafka",
			"originalText": "Publishes outbox events to Kafka",
			"rawText": "Publishes outbox events to Kafka",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0A",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#5D82A8",
			"backgroundColor": "#85BBF0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"paypal_client_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2073,
			"version": 6,
			"versionNonce": 957868947,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "6hZqveCs",
					"type": "arrow"
				},
				{
					"id": "Ss0MvmkA",
					"type": "arrow"
				}
			],
			"updated": 1795751043974,
			"link": null,
			"locked": false,
			"id": "paypal_client",
			"type": "rectangle",
			"x": 622.4405,
			"y": 3450,
			"width": 372.55949999999996,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "b0B",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"paypal_client_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2074,
			"version": 93,
			"versionNonce": 864375133,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751656947,
			"link": null,
			"locked": false,
			"id": "NytrWQvD",
			"type": "text",
			"x": 745.6894882812501,
			"y": 3465.5,
			"width": 126.0615234375,
			"height": 26.25,
			"text": "PayPal Client",
			"originalText": "PayPal Client",
			"rawText": "PayPal Client",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0C",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"paypal_client_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2075,
			"version": 93,
			"versionNonce": 216866237,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751656947,
			"link": null,
			"locked": false,
			"id": "Ky8oJkie",
			"type": "text",
			"x": 693.0452011718751,
			"y": 3495.5,
			"width": 231.35009765625,
			"height": 18.75,
			"text": "[Component: Resilience4j + HTTP]",
			"originalText": "[Component: Resilience4j + HTTP]",
			"rawText": "[Component: Resilience4j + HTTP]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0D",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"paypal_client_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2076,
			"version": 93,
			"versionNonce": 341597725,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751656947,
			"link": null,
			"locked": false,
			"id": "fBjMBKzh",
			"type": "text",
			"x": 716.8896835937501,
			"y": 3519.5,
			"width": 183.6611328125,
			"height": 35,
			"text": "Calls PayPal Orders with\nbreaker and idempotency key",
			"originalText": "Calls PayPal Orders with\nbreaker and idempotency key",
			"rawText": "Calls PayPal Orders with\nbreaker and idempotency key",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0E",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#2E6295",
			"backgroundColor": "#438DD5",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"api_gateway_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2077,
			"version": 4,
			"versionNonce": 1591520563,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "zWjVAyjl",
					"type": "arrow"
				}
			],
			"updated": 1795749497381,
			"link": null,
			"locked": false,
			"id": "api_gateway",
			"type": "rectangle",
			"x": 220,
			"y": 190,
			"width": 330,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "b0F",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"api_gateway_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2078,
			"version": 2,
			"versionNonce": 535785693,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "zRNleEMF",
			"type": "text",
			"x": 323.72265625,
			"y": 202,
			"width": 122.5546875,
			"height": 26.25,
			"text": "API Gateway",
			"originalText": "API Gateway",
			"rawText": "API Gateway",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0G",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"api_gateway_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2079,
			"version": 2,
			"versionNonce": 765613939,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "dNOGrpy1",
			"type": "text",
			"x": 269.105224609375,
			"y": 232,
			"width": 231.78955078125,
			"height": 18.75,
			"text": "[Container: Spring Cloud Gateway]",
			"originalText": "[Container: Spring Cloud Gateway]",
			"rawText": "[Container: Spring Cloud Gateway]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0H",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"api_gateway_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2080,
			"version": 2,
			"versionNonce": 904351037,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "Oiy4Vmws",
			"type": "text",
			"x": 256.99365234375,
			"y": 256,
			"width": 256.0126953125,
			"height": 17.5,
			"text": "Routes /pms requests to PMS Integration",
			"originalText": "Routes /pms requests to PMS Integration",
			"rawText": "Routes /pms requests to PMS Integration",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0I",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#2E6295",
			"backgroundColor": "#438DD5",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"discovery_service_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2081,
			"version": 4,
			"versionNonce": 2120769501,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "3rtjeaAB",
					"type": "arrow"
				}
			],
			"updated": 1795749737799,
			"link": null,
			"locked": false,
			"id": "discovery_service__stack1",
			"type": "rectangle",
			"x": 2320,
			"y": 200,
			"width": 330,
			"height": 120,
			"index": "b0J",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#2E6295",
			"backgroundColor": "#438DD5",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"discovery_service_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2082,
			"version": 3,
			"versionNonce": 1114289907,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749517130,
			"link": null,
			"locked": false,
			"id": "discovery_service",
			"type": "rectangle",
			"x": 2310,
			"y": 190,
			"width": 330,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "b0K",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"discovery_service_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2083,
			"version": 2,
			"versionNonce": 1593005747,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "YdJZRhwl",
			"type": "text",
			"x": 2374.055419921875,
			"y": 202,
			"width": 201.88916015625,
			"height": 26.25,
			"text": "Discovery Service x 2",
			"originalText": "Discovery Service x 2",
			"rawText": "Discovery Service x 2",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0L",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"discovery_service_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2084,
			"version": 2,
			"versionNonce": 1033429501,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "m5JnElMO",
			"type": "text",
			"x": 2410.382080078125,
			"y": 232,
			"width": 129.23583984375,
			"height": 18.75,
			"text": "[Container: Eureka]",
			"originalText": "[Container: Eureka]",
			"rawText": "[Container: Eureka]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0M",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"discovery_service_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2085,
			"version": 2,
			"versionNonce": 777783379,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "HGZAtcsj",
			"type": "text",
			"x": 2393.29345703125,
			"y": 256,
			"width": 163.4130859375,
			"height": 17.5,
			"text": "One credential per service",
			"originalText": "One credential per service",
			"rawText": "One credential per service",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0N",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#2E6295",
			"backgroundColor": "#438DD5",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"kafka_broker_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 60
			},
			"seed": 2086,
			"version": 20,
			"versionNonce": 1715862877,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "Nc4sv3ay",
					"type": "arrow"
				},
				{
					"id": "AencC2ng",
					"type": "arrow"
				},
				{
					"id": "7nj1Qzdp",
					"type": "arrow"
				},
				{
					"id": "TQZ7apzo",
					"type": "arrow"
				},
				{
					"id": "RLTiOh3B",
					"type": "arrow"
				},
				{
					"id": "SIGFtSGv",
					"type": "arrow"
				},
				{
					"id": "cX94WXMf",
					"type": "arrow"
				}
			],
			"updated": 1795750977073,
			"link": null,
			"locked": false,
			"id": "kafka_broker",
			"type": "rectangle",
			"x": 3470,
			"y": 1123.5755,
			"width": 300,
			"height": 746,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "b0O",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"kafka_broker_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2087,
			"version": 2,
			"versionNonce": 486376947,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "s1ABh1ck",
			"type": "text",
			"x": 3559.30712890625,
			"y": 1456.5755,
			"width": 121.3857421875,
			"height": 26.25,
			"text": "Kafka Broker",
			"originalText": "Kafka Broker",
			"rawText": "Kafka Broker",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0P",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"kafka_broker_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2088,
			"version": 2,
			"versionNonce": 1610368701,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "n9PRTwEZ",
			"type": "text",
			"x": 3539.1259765625,
			"y": 1486.5755,
			"width": 161.748046875,
			"height": 18.75,
			"text": "[Container: Kafka KRaft]",
			"originalText": "[Container: Kafka KRaft]",
			"rawText": "[Container: Kafka KRaft]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0Q",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"kafka_broker_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2089,
			"version": 2,
			"versionNonce": 1641959315,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "hvz8pz3h",
			"type": "text",
			"x": 3497.0419921875,
			"y": 1510.5755,
			"width": 245.916015625,
			"height": 17.5,
			"text": "Shared with CP; topic ACLs and quotas",
			"originalText": "Shared with CP; topic ACLs and quotas",
			"rawText": "Shared with CP; topic ACLs and quotas",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0R",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#2E6295",
			"backgroundColor": "#438DD5",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_integration_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2090,
			"version": 2,
			"versionNonce": 1839097629,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "pms_integration__bottom",
			"type": "ellipse",
			"x": 1295,
			"y": 4036,
			"width": 420,
			"height": 28,
			"index": "b0S",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "transparent",
			"backgroundColor": "#438DD5",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_integration_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2091,
			"version": 3,
			"versionNonce": 1939502515,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749653631,
			"link": null,
			"locked": false,
			"id": "pms_integration",
			"type": "rectangle",
			"x": 1295,
			"y": 3930,
			"width": 420,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "b0T",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#2E6295",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_integration_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2092,
			"version": 2,
			"versionNonce": 1457355645,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "pms_integration__left",
			"type": "line",
			"x": 1295,
			"y": 3930,
			"width": 0,
			"height": 120,
			"points": [
				[
					0,
					0
				],
				[
					0,
					120
				]
			],
			"lastCommittedPoint": null,
			"startBinding": null,
			"endBinding": null,
			"startArrowhead": null,
			"endArrowhead": null,
			"index": "b0U",
			"created": null,
			"hasTextLink": false,
			"polygon": false
		},
		{
			"angle": 0,
			"strokeColor": "#2E6295",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_integration_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2093,
			"version": 2,
			"versionNonce": 744998611,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "pms_integration__right",
			"type": "line",
			"x": 1715,
			"y": 3930,
			"width": 0,
			"height": 120,
			"points": [
				[
					0,
					0
				],
				[
					0,
					120
				]
			],
			"lastCommittedPoint": null,
			"startBinding": null,
			"endBinding": null,
			"startArrowhead": null,
			"endArrowhead": null,
			"index": "b0V",
			"created": null,
			"hasTextLink": false,
			"polygon": false
		},
		{
			"angle": 0,
			"strokeColor": "#2E6295",
			"backgroundColor": "#438DD5",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_integration_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2094,
			"version": 3,
			"versionNonce": 2097491795,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "LFQyh031",
					"type": "arrow"
				}
			],
			"updated": 1795749656839,
			"link": null,
			"locked": false,
			"id": "pms_integration__top",
			"type": "ellipse",
			"x": 1295,
			"y": 3916,
			"width": 420,
			"height": 28,
			"index": "b0W",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_integration_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2095,
			"version": 82,
			"versionNonce": 1999207699,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751668633,
			"link": null,
			"locked": false,
			"id": "1pceRRYV",
			"type": "text",
			"x": 1444.324158338524,
			"y": 3956.4058996083695,
			"width": 135.189453125,
			"height": 23.75,
			"text": "pms_integration",
			"originalText": "pms_integration",
			"rawText": "pms_integration",
			"fontSize": 19,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0X",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_integration_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2096,
			"version": 82,
			"versionNonce": 2109629107,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751668633,
			"link": null,
			"locked": false,
			"id": "nPeOTRZU",
			"type": "text",
			"x": 1430.209900526024,
			"y": 3986.4058996083695,
			"width": 163.41796875,
			"height": 18.75,
			"text": "[Container: PostgreSQL]",
			"originalText": "[Container: PostgreSQL]",
			"rawText": "[Container: PostgreSQL]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0Y",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"pms_integration_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2097,
			"version": 82,
			"versionNonce": 1474663507,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751668633,
			"link": null,
			"locked": false,
			"id": "DDeUh88P",
			"type": "text",
			"x": 1425.926209119774,
			"y": 4010.4058996083695,
			"width": 171.9853515625,
			"height": 35,
			"text": "Plans, publications,\nforwarded bookings, ratings",
			"originalText": "Plans, publications,\nforwarded bookings, ratings",
			"rawText": "Plans, publications,\nforwarded bookings, ratings",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0Z",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#6B6B6B",
			"backgroundColor": "#999999",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"payment_gateway_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2098,
			"version": 4,
			"versionNonce": 1741067763,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "6hZqveCs",
					"type": "arrow"
				}
			],
			"updated": 1795749670164,
			"link": null,
			"locked": false,
			"id": "payment_gateway",
			"type": "rectangle",
			"x": 622.4405,
			"y": 3930,
			"width": 372.55949999999996,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "b0a",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"payment_gateway_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2099,
			"version": 44,
			"versionNonce": 389167251,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751663917,
			"link": null,
			"locked": false,
			"id": "JCZR6wzZ",
			"type": "text",
			"x": 737.5285817135466,
			"y": 3954.856089742743,
			"width": 155.27490234375,
			"height": 26.25,
			"text": "PayPal Sandbox",
			"originalText": "PayPal Sandbox",
			"rawText": "PayPal Sandbox",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0b",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"payment_gateway_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2100,
			"version": 44,
			"versionNonce": 606318131,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751663917,
			"link": null,
			"locked": false,
			"id": "Ys5elp3q",
			"type": "text",
			"x": 692.6135426510466,
			"y": 3984.856089742743,
			"width": 245.10498046875,
			"height": 18.75,
			"text": "[External System: Payment gateway]",
			"originalText": "[External System: Payment gateway]",
			"rawText": "[External System: Payment gateway]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0c",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"payment_gateway_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2101,
			"version": 44,
			"versionNonce": 714436563,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751663917,
			"link": null,
			"locked": false,
			"id": "wgx8JMEK",
			"type": "text",
			"x": 693.7734547604216,
			"y": 4008.856089742743,
			"width": 242.78515625,
			"height": 17.5,
			"text": "Charges the 200 USD yearly PMS plan",
			"originalText": "Charges the 200 USD yearly PMS plan",
			"rawText": "Charges the 200 USD yearly PMS plan",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0d",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#6B6B6B",
			"backgroundColor": "#999999",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"shared_pms_group"
			],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 12
			},
			"seed": 2102,
			"version": 170,
			"versionNonce": 17059539,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "Nc4sv3ay",
					"type": "arrow"
				}
			],
			"updated": 1795749542944,
			"link": null,
			"locked": false,
			"id": "shared_pms",
			"type": "rectangle",
			"x": 4371.950667199663,
			"y": 1433.8683882492705,
			"width": 360,
			"height": 120,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "b0e",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"shared_pms_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2103,
			"version": 168,
			"versionNonce": 654767635,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749542945,
			"link": null,
			"locked": false,
			"id": "rcIGJnpL",
			"type": "text",
			"x": 4492.421614465288,
			"y": 1445.8683882492705,
			"width": 119.05810546875,
			"height": 26.25,
			"text": "Shared PMS",
			"originalText": "Shared PMS",
			"rawText": "Shared PMS",
			"fontSize": 21,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0f",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"shared_pms_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2104,
			"version": 168,
			"versionNonce": 629455795,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749542945,
			"link": null,
			"locked": false,
			"id": "FQjJt4c3",
			"type": "text",
			"x": 4420.649397668413,
			"y": 1475.8683882492705,
			"width": 262.6025390625,
			"height": 18.75,
			"text": "[External System: Cross-squad partner]",
			"originalText": "[External System: Cross-squad partner]",
			"rawText": "[External System: Cross-squad partner]",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0g",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"shared_pms_group"
			],
			"frameId": null,
			"roundness": null,
			"seed": 2105,
			"version": 168,
			"versionNonce": 1199099219,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749542945,
			"link": null,
			"locked": false,
			"id": "7I42kWyH",
			"type": "text",
			"x": 4417.709944543413,
			"y": 1499.8683882492705,
			"width": 268.4814453125,
			"height": 17.5,
			"text": "Shares rooms and bookings across squads",
			"originalText": "Shares rooms and bookings across squads",
			"rawText": "Shares rooms and bookings across squads",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b0h",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2145,
			"version": 102,
			"versionNonce": 1346375485,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749545156,
			"link": null,
			"locked": false,
			"id": "Ev6BftaT",
			"type": "text",
			"x": 4069.853594590063,
			"y": 1466.3683882492703,
			"width": 89.0595703125,
			"height": 22.5,
			"text": "Exchanges",
			"originalText": "Exchanges",
			"rawText": "Exchanges",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1L",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2147,
			"version": 70,
			"versionNonce": 1880316979,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749756755,
			"link": null,
			"locked": false,
			"id": "904btR3c",
			"type": "text",
			"x": 2781.5026694911344,
			"y": 834.2866603174732,
			"width": 65.0126953125,
			"height": 22.5,
			"text": "Delivers",
			"originalText": "Delivers",
			"rawText": "Delivers",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1N",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2149,
			"version": 31,
			"versionNonce": 510202589,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749634556,
			"link": null,
			"locked": false,
			"id": "VDDgf9i7",
			"type": "text",
			"x": 3144.031483568913,
			"y": 3477.0937032862175,
			"width": 78.046875,
			"height": 22.5,
			"text": "Publishes",
			"originalText": "Publishes",
			"rawText": "Publishes",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1P",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2151,
			"version": 102,
			"versionNonce": 1398889917,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749778104,
			"link": null,
			"locked": false,
			"id": "iwoHnxBF",
			"type": "text",
			"x": 3051.806856482119,
			"y": 2011.3618483938085,
			"width": 51.0380859375,
			"height": 22.5,
			"text": "Sends",
			"originalText": "Sends",
			"rawText": "Sends",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1R",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2153,
			"version": 108,
			"versionNonce": 972320595,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749705641,
			"link": null,
			"locked": false,
			"id": "VmqNQbzw",
			"type": "text",
			"x": 3225.233034694956,
			"y": 1214.8484106251801,
			"width": 65.0126953125,
			"height": 22.5,
			"text": "Delivers",
			"originalText": "Delivers",
			"rawText": "Delivers",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1T",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2155,
			"version": 79,
			"versionNonce": 2051074867,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749740008,
			"link": null,
			"locked": false,
			"id": "QGOIRCTD",
			"type": "text",
			"x": 2888.1324071934673,
			"y": 964.1900715752038,
			"width": 65.0126953125,
			"height": 22.5,
			"text": "Delivers",
			"originalText": "Delivers",
			"rawText": "Delivers",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1V",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2157,
			"version": 429,
			"versionNonce": 1952087645,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751622544,
			"link": null,
			"locked": false,
			"id": "jdDVKAo1",
			"type": "text",
			"x": 650.6146301724546,
			"y": 3285.7484568211767,
			"width": 114.0380859375,
			"height": 22.5,
			"text": "Reads / writes",
			"originalText": "Reads / writes",
			"rawText": "Reads / writes",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1X",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2159,
			"version": 62,
			"versionNonce": 1429761565,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749619403,
			"link": null,
			"locked": false,
			"id": "HLaZKBLj",
			"type": "text",
			"x": 266.8141688322863,
			"y": 970.2589569674395,
			"width": 81.052734375,
			"height": 22.5,
			"text": "Delegates",
			"originalText": "Delegates",
			"rawText": "Delegates",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1Z",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2161,
			"version": 70,
			"versionNonce": 1172082099,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749786019,
			"link": null,
			"locked": false,
			"id": "M7ioMzkf",
			"type": "text",
			"x": 2869.4940704797464,
			"y": 1717.9410404773141,
			"width": 59.02734375,
			"height": 22.5,
			"text": "Passes",
			"originalText": "Passes",
			"rawText": "Passes",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1b",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2163,
			"version": 103,
			"versionNonce": 1419569629,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751487498,
			"link": null,
			"locked": false,
			"id": "a95IBcf4",
			"type": "text",
			"x": 2827.011112854135,
			"y": 2699.4290143012886,
			"width": 114.0380859375,
			"height": 22.5,
			"text": "Reads / writes",
			"originalText": "Reads / writes",
			"rawText": "Reads / writes",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1d",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2165,
			"version": 103,
			"versionNonce": 374743197,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749718375,
			"link": null,
			"locked": false,
			"id": "Ro64NEnB",
			"type": "text",
			"x": 2953.1048349352986,
			"y": 1056.1232359363175,
			"width": 65.0126953125,
			"height": 22.5,
			"text": "Delivers",
			"originalText": "Delivers",
			"rawText": "Delivers",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1f",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2167,
			"version": 102,
			"versionNonce": 715939837,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795750944515,
			"link": null,
			"locked": false,
			"id": "40QepUa4",
			"type": "text",
			"x": 724.277569083068,
			"y": 1490.3267706357049,
			"width": 65.3466796875,
			"height": 22.5,
			"text": "Triggers",
			"originalText": "Triggers",
			"rawText": "Triggers",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1h",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2169,
			"version": 67,
			"versionNonce": 1830852115,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749810497,
			"link": null,
			"locked": false,
			"id": "zCULsnzX",
			"type": "text",
			"x": 2095.7583462960083,
			"y": 1689.2670334185527,
			"width": 59.0361328125,
			"height": 22.5,
			"text": "Applies",
			"originalText": "Applies",
			"rawText": "Applies",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1j",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2171,
			"version": 100,
			"versionNonce": 2105264957,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795750997503,
			"link": null,
			"locked": false,
			"id": "xCC66H4z",
			"type": "text",
			"x": 360.8886595935858,
			"y": 1901.1823772023113,
			"width": 40.0078125,
			"height": 22.5,
			"text": "Calls",
			"originalText": "Calls",
			"rawText": "Calls",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1l",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2173,
			"version": 101,
			"versionNonce": 1554345811,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751519971,
			"link": null,
			"locked": false,
			"id": "MXJ04mYz",
			"type": "text",
			"x": 990.9894019658493,
			"y": 2365.056486482809,
			"width": 60.0205078125,
			"height": 22.5,
			"text": "Checks",
			"originalText": "Checks",
			"rawText": "Checks",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1n",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2175,
			"version": 170,
			"versionNonce": 533089373,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795750001026,
			"link": null,
			"locked": false,
			"id": "NimnGO68",
			"type": "text",
			"x": 490.42477063337765,
			"y": 1576.7485205322075,
			"width": 52.03125,
			"height": 22.5,
			"text": "Reads",
			"originalText": "Reads",
			"rawText": "Reads",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1p",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2177,
			"version": 57,
			"versionNonce": 891876371,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795750980387,
			"link": null,
			"locked": false,
			"id": "DgMzrxiN",
			"type": "text",
			"x": 1723.8049767474702,
			"y": 1508.4630514113794,
			"width": 65.3466796875,
			"height": 22.5,
			"text": "Triggers",
			"originalText": "Triggers",
			"rawText": "Triggers",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1r",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2179,
			"version": 247,
			"versionNonce": 714405459,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751302493,
			"link": null,
			"locked": false,
			"id": "Sif8dbOc",
			"type": "text",
			"x": 1946.5473022500166,
			"y": 2267.6764232432342,
			"width": 60.0205078125,
			"height": 22.5,
			"text": "Checks",
			"originalText": "Checks",
			"rawText": "Checks",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1t",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2181,
			"version": 230,
			"versionNonce": 660646429,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751507946,
			"link": null,
			"locked": false,
			"id": "75yGizLt",
			"type": "text",
			"x": 214.6170404341658,
			"y": 2737.8662108551935,
			"width": 40.0078125,
			"height": 22.5,
			"text": "Calls",
			"originalText": "Calls",
			"rawText": "Calls",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1v",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2183,
			"version": 131,
			"versionNonce": 621392637,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751180968,
			"link": null,
			"locked": false,
			"id": "FvzMa80c",
			"type": "text",
			"x": 1102.5475124901714,
			"y": 1893.2650851240096,
			"width": 73.68277058211372,
			"height": 25.37026128987372,
			"text": "Triggers",
			"originalText": "Triggers",
			"rawText": "Triggers",
			"fontSize": 20.29620903189898,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1x",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2185,
			"version": 79,
			"versionNonce": 322964179,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749933022,
			"link": null,
			"locked": false,
			"id": "H29De2jF",
			"type": "text",
			"x": 1520.5091474701678,
			"y": 1671.0071612721385,
			"width": 59.0361328125,
			"height": 22.5,
			"text": "Applies",
			"originalText": "Applies",
			"rawText": "Applies",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b1z",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2187,
			"version": 68,
			"versionNonce": 1253271059,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749671796,
			"link": null,
			"locked": false,
			"id": "YQRLSA1X",
			"type": "text",
			"x": 828.4135101650386,
			"y": 3729.3887523118697,
			"width": 147.0673828125,
			"height": 22.5,
			"text": "Creates / captures",
			"originalText": "Creates / captures",
			"rawText": "Creates / captures",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b21",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2189,
			"version": 81,
			"versionNonce": 1945123453,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795750919161,
			"link": null,
			"locked": false,
			"id": "A0e9eaX5",
			"type": "text",
			"x": 1199.9733373907088,
			"y": 1418.9566977273157,
			"width": 57.0146484375,
			"height": 22.5,
			"text": "Retries",
			"originalText": "Retries",
			"rawText": "Retries",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b23",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2191,
			"version": 62,
			"versionNonce": 2078195261,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751194054,
			"link": null,
			"locked": false,
			"id": "LIj0sR5j",
			"type": "text",
			"x": 1155.117311913495,
			"y": 2554.2399078465864,
			"width": 114.0380859375,
			"height": 22.5,
			"text": "Reads / writes",
			"originalText": "Reads / writes",
			"rawText": "Reads / writes",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b25",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2193,
			"version": 45,
			"versionNonce": 700052253,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749525315,
			"link": null,
			"locked": false,
			"id": "D6ULLYLr",
			"type": "text",
			"x": 2505.392094158326,
			"y": 373.11585121287965,
			"width": 76.025390625,
			"height": 22.5,
			"text": "Registers",
			"originalText": "Registers",
			"rawText": "Registers",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b27",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2195,
			"version": 242,
			"versionNonce": 135348349,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751515707,
			"link": null,
			"locked": false,
			"id": "Mcxfrv0W",
			"type": "text",
			"x": 930.2208365285372,
			"y": 2268.341904893139,
			"width": 60.0205078125,
			"height": 22.5,
			"text": "Checks",
			"originalText": "Checks",
			"rawText": "Checks",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b29",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2197,
			"version": 79,
			"versionNonce": 1254469011,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749794189,
			"link": null,
			"locked": false,
			"id": "kML2gsdH",
			"type": "text",
			"x": 2484.6604969594337,
			"y": 1641.2418846372702,
			"width": 59.02734375,
			"height": 22.5,
			"text": "Passes",
			"originalText": "Passes",
			"rawText": "Passes",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2B",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2199,
			"version": 133,
			"versionNonce": 1380117171,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751325125,
			"link": null,
			"locked": false,
			"id": "SZxy97S0",
			"type": "text",
			"x": 2015.7282359288195,
			"y": 3640.4860819270807,
			"width": 52.03125,
			"height": 22.5,
			"text": "Reads",
			"originalText": "Reads",
			"rawText": "Reads",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2D",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2201,
			"version": 115,
			"versionNonce": 521859229,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749500551,
			"link": null,
			"locked": false,
			"id": "CvAn9cmO",
			"type": "text",
			"x": 312.2431766265539,
			"y": 471.5347330716065,
			"width": 57.0322265625,
			"height": 22.5,
			"text": "Routes",
			"originalText": "Routes",
			"rawText": "Routes",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2F",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2203,
			"version": 95,
			"versionNonce": 306842451,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795749660537,
			"link": null,
			"locked": false,
			"id": "cGSdWwPc",
			"type": "text",
			"x": 1370.8959378828577,
			"y": 3720.413418712039,
			"width": 114.0380859375,
			"height": 22.5,
			"text": "Reads / writes",
			"originalText": "Reads / writes",
			"rawText": "Reads / writes",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2H",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2205,
			"version": 147,
			"versionNonce": 1770471827,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751510538,
			"link": null,
			"locked": false,
			"id": "r4ptSwO6",
			"type": "text",
			"x": 761.5225767126351,
			"y": 2404.1335191332764,
			"width": 41.009765625,
			"height": 22.5,
			"text": "Uses",
			"originalText": "Uses",
			"rawText": "Uses",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2J",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2207,
			"version": 50,
			"versionNonce": 1375519965,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751212851,
			"link": null,
			"locked": false,
			"id": "2M3reEbm",
			"type": "text",
			"x": 1457.7481608835378,
			"y": 2279.568449451212,
			"width": 41.009765625,
			"height": 22.5,
			"text": "Uses",
			"originalText": "Uses",
			"rawText": "Uses",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2L",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2209,
			"version": 229,
			"versionNonce": 414525075,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751281276,
			"link": null,
			"locked": false,
			"id": "7zWntDPM",
			"type": "text",
			"x": 2099.4304613974923,
			"y": 2500.393290492916,
			"width": 41.009765625,
			"height": 22.5,
			"text": "Uses",
			"originalText": "Uses",
			"rawText": "Uses",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2N",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2211,
			"version": 86,
			"versionNonce": 541481107,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751435315,
			"link": null,
			"locked": false,
			"id": "jcmot413",
			"type": "text",
			"x": 2422.8961760297802,
			"y": 2448.8532096408107,
			"width": 41.009765625,
			"height": 22.5,
			"text": "Uses",
			"originalText": "Uses",
			"rawText": "Uses",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2P",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2213,
			"version": 65,
			"versionNonce": 1681560061,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751151246,
			"link": null,
			"locked": false,
			"id": "Ex05g13Q",
			"type": "text",
			"x": 913.2765999960442,
			"y": 3027.9814884585144,
			"width": 44.015625,
			"height": 22.5,
			"text": "Maps",
			"originalText": "Maps",
			"rawText": "Maps",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2R",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2215,
			"version": 81,
			"versionNonce": 1702448563,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751366168,
			"link": null,
			"locked": false,
			"id": "AGCnjjgp",
			"type": "text",
			"x": 1519.312115735382,
			"y": 3206.1297022460617,
			"width": 44.015625,
			"height": 22.5,
			"text": "Maps",
			"originalText": "Maps",
			"rawText": "Maps",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2T",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2217,
			"version": 62,
			"versionNonce": 429271699,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751336542,
			"link": null,
			"locked": false,
			"id": "hYeX1sTa",
			"type": "text",
			"x": 1858.8046926405434,
			"y": 3476.9109311818847,
			"width": 44.015625,
			"height": 22.5,
			"text": "Maps",
			"originalText": "Maps",
			"rawText": "Maps",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2V",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2219,
			"version": 111,
			"versionNonce": 83463219,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795751349121,
			"link": null,
			"locked": false,
			"id": "HbjNNCcT",
			"type": "text",
			"x": 2264.6288743464866,
			"y": 3141.8605578835145,
			"width": 44.015625,
			"height": 22.5,
			"text": "Maps",
			"originalText": "Maps",
			"rawText": "Maps",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2X",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#999999",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": {
				"type": 3,
				"value": 8
			},
			"seed": 2220,
			"version": 2,
			"versionNonce": 1593906045,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "legend",
			"type": "rectangle",
			"x": 3590,
			"y": 3894,
			"width": 620,
			"height": 200,
			"index": "b2Y",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2221,
			"version": 2,
			"versionNonce": 1542041299,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "MYasuVca",
			"type": "text",
			"x": 3606,
			"y": 3904,
			"width": 66.73828125,
			"height": 25,
			"text": "Legend",
			"originalText": "Legend",
			"rawText": "Legend",
			"fontSize": 20,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2Z",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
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
				"type": 3,
				"value": 4
			},
			"seed": 2222,
			"version": 2,
			"versionNonce": 1944820701,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "legend_sw_0",
			"type": "rectangle",
			"x": 3606,
			"y": 3944,
			"width": 26,
			"height": 18,
			"index": "b2a",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2223,
			"version": 2,
			"versionNonce": 1192385651,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "91wCCIOn",
			"type": "text",
			"x": 3640,
			"y": 3944,
			"width": 77.548828125,
			"height": 18.75,
			"text": "Component",
			"originalText": "Component",
			"rawText": "Component",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2b",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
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
				"type": 3,
				"value": 4
			},
			"seed": 2224,
			"version": 2,
			"versionNonce": 791025725,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "legend_sw_1",
			"type": "rectangle",
			"x": 3806,
			"y": 3944,
			"width": 26,
			"height": 18,
			"index": "b2c",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2225,
			"version": 2,
			"versionNonce": 1343510035,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "1WzToxoC",
			"type": "text",
			"x": 3840,
			"y": 3944,
			"width": 65.0390625,
			"height": 18.75,
			"text": "Container",
			"originalText": "Container",
			"rawText": "Container",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2d",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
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
				"type": 3,
				"value": 4
			},
			"seed": 2226,
			"version": 2,
			"versionNonce": 714213533,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "legend_sw_2",
			"type": "rectangle",
			"x": 4006,
			"y": 3944,
			"width": 26,
			"height": 18,
			"index": "b2e",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2227,
			"version": 2,
			"versionNonce": 98966451,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "C2iAeIKf",
			"type": "text",
			"x": 4040,
			"y": 3944,
			"width": 106.69921875,
			"height": 18.75,
			"text": "External system",
			"originalText": "External system",
			"rawText": "External system",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2f",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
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
			"seed": 2228,
			"version": 2,
			"versionNonce": 1205923069,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "legend_sync",
			"type": "arrow",
			"x": 3606,
			"y": 3994,
			"width": 60,
			"height": 0,
			"points": [
				[
					0,
					0
				],
				[
					60,
					0
				]
			],
			"lastCommittedPoint": null,
			"startBinding": null,
			"endBinding": null,
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"legend": true
			},
			"index": "b2g",
			"created": null,
			"hasTextLink": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2229,
			"version": 2,
			"versionNonce": 1420701011,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "VW7rOUXH",
			"type": "text",
			"x": 3680,
			"y": 3985,
			"width": 82.55126953125,
			"height": 18.75,
			"text": "Relationship",
			"originalText": "Relationship",
			"rawText": "Relationship",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2h",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2232,
			"version": 2,
			"versionNonce": 972919229,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1795685510941,
			"link": null,
			"locked": false,
			"id": "aPgHTlls",
			"type": "text",
			"x": 3606,
			"y": 4046,
			"width": 546.25390625,
			"height": 32.5,
			"text": "Dashed frames mark the container boundary and four layers. Arrow points from caller to callee.\nStacked boxes = number of running instances. See the specification for topic families (PQ-42).",
			"originalText": "Dashed frames mark the container boundary and four layers. Arrow points from caller to callee.\nStacked boxes = number of running instances. See the specification for topic families (PQ-42).",
			"rawText": "Dashed frames mark the container boundary and four layers. Arrow points from caller to callee.\nStacked boxes = number of running instances. See the specification for topic families (PQ-42).",
			"fontSize": 13,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "b2k",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "zWjVAyjl",
			"type": "arrow",
			"x": 385.033,
			"y": 316,
			"width": 0,
			"height": 328,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2l",
			"roundness": {
				"type": 2
			},
			"seed": 695128147,
			"version": 115,
			"versionNonce": 380497299,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795749498883,
			"created": 1795749497380,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					328
				]
			],
			"startBinding": {
				"elementId": "api_gateway",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"endBinding": {
				"elementId": "security_filter",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "3rtjeaAB",
			"type": "arrow",
			"x": 2485.945177939256,
			"y": 428,
			"width": 0.8615013870748953,
			"height": 102,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2n",
			"roundness": {
				"type": 2
			},
			"seed": 612196499,
			"version": 257,
			"versionNonce": 1148371741,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795749737799,
			"created": 1795749518971,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					-0.8615013870748953,
					-102
				]
			],
			"startBinding": {
				"elementId": "pms_integration_service",
				"mode": "orbit",
				"fixedPoint": [
					0.7918709150711253,
					0.20812908492887497
				]
			},
			"endBinding": {
				"elementId": "discovery_service__stack1",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "Nc4sv3ay",
			"type": "arrow",
			"x": 4365.950667199663,
			"y": 1493.907995612149,
			"width": 589.9506671996637,
			"height": 2.714497024972161,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2o",
			"roundness": {
				"type": 2
			},
			"seed": 369640691,
			"version": 129,
			"versionNonce": 802749555,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795749542945,
			"created": 1795749538363,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					-589.9506671996637,
					2.714497024972161
				]
			],
			"startBinding": {
				"elementId": "shared_pms",
				"mode": "orbit",
				"fixedPoint": [
					0,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					1,
					0.5001
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "cX94WXMf",
			"type": "arrow",
			"x": 2646,
			"y": 2003.7822666014479,
			"width": 906.8983311837969,
			"height": 128.20676660144795,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2r",
			"roundness": null,
			"seed": 1328143571,
			"version": 472,
			"versionNonce": 283182963,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795750977073,
			"created": 1795749597705,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					906.8983311837969,
					0
				],
				[
					906.8983311837969,
					-128.20676660144795
				]
			],
			"startBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					1.018181818181818,
					0.8315188883453989
				]
			},
			"endBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					0.2763277706126564,
					1.0080428954423593
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "H2qHAkf5",
			"type": "arrow",
			"x": 385.033,
			"y": 776,
			"width": 0,
			"height": 401,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2s",
			"roundness": null,
			"seed": 2070779837,
			"version": 83,
			"versionNonce": 252097245,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795749618116,
			"created": 1795749616826,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					401
				]
			],
			"startBinding": {
				"elementId": "security_filter",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"endBinding": {
				"elementId": "pms_subscription_controller",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "AencC2ng",
			"type": "arrow",
			"x": 2646,
			"y": 3503.696820719876,
			"width": 974.0300000000002,
			"height": 1628.1213207198762,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2t",
			"roundness": null,
			"seed": 1311151485,
			"version": 154,
			"versionNonce": 1845617469,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795749632132,
			"created": 1795749630338,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					974.0300000000002,
					0
				],
				[
					974.0300000000002,
					-1628.1213207198762
				]
			],
			"startBinding": {
				"elementId": "outbox_relay",
				"mode": "orbit",
				"fixedPoint": [
					1.018181818181818,
					0.4474735059989674
				]
			},
			"endBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.0080428954423593
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "LFQyh031",
			"type": "arrow",
			"x": 1505.042,
			"y": 3576,
			"width": 0,
			"height": 334,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2w",
			"roundness": null,
			"seed": 2126989139,
			"version": 65,
			"versionNonce": 703188211,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795749656839,
			"created": 1795749655058,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					334
				]
			],
			"startBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"endBinding": {
				"elementId": "pms_integration__top",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.21428571428571427
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "6hZqveCs",
			"type": "arrow",
			"x": 808.75750595,
			"y": 3576,
			"width": 0,
			"height": 348,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2x",
			"roundness": null,
			"seed": 2058190515,
			"version": 67,
			"versionNonce": 285564819,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795749670164,
			"created": 1795749667516,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					348
				]
			],
			"startBinding": {
				"elementId": "paypal_client",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"endBinding": {
				"elementId": "payment_gateway",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "7nj1Qzdp",
			"type": "arrow",
			"x": 3464,
			"y": 1243.3948451915087,
			"width": 428,
			"height": 0.38284519150874985,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2y",
			"roundness": null,
			"seed": 1175616467,
			"version": 95,
			"versionNonce": 274662109,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795749703852,
			"created": 1795749699388,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					-428,
					-0.38284519150874985
				]
			],
			"startBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					-0.02,
					0.16061574422454258
				]
			},
			"endBinding": {
				"elementId": "booking_reply_listener",
				"mode": "orbit",
				"fixedPoint": [
					1.018181818181818,
					0.5001
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "TQZ7apzo",
			"type": "arrow",
			"x": 3565.9913629348357,
			"y": 1117.5755,
			"width": 1090.9583629348358,
			"height": 95.42450000000008,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b30",
			"roundness": null,
			"seed": 482430749,
			"version": 127,
			"versionNonce": 1742583325,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795749727242,
			"created": 1795749715031,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-36
				],
				[
					-1090.9583629348358,
					-36
				],
				[
					-1090.9583629348358,
					59.42450000000008
				]
			],
			"startBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					0.3199712097827857,
					-0.00804289544235925
				]
			},
			"endBinding": {
				"elementId": "partner_request_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "RLTiOh3B",
			"type": "arrow",
			"x": 3620.03,
			"y": 1117.5755,
			"width": 1534.9970000000003,
			"height": 182.00423062574896,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b31",
			"roundness": null,
			"seed": 1005042781,
			"version": 122,
			"versionNonce": 1989062589,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795750977076,
			"created": 1795749731654,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-122.57973062574888
				],
				[
					-1534.9970000000003,
					-122.57973062574888
				],
				[
					-1534.9970000000003,
					59.42450000000008
				]
			],
			"startBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.00804289544235925
				]
			},
			"endBinding": {
				"elementId": "partner_event_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": [
				{
					"index": 2,
					"start": [
						0,
						-122.57973062574888
					],
					"end": [
						-1534.9970000000003,
						-122.57973062574888
					]
				}
			],
			"startIsSpecial": false,
			"endIsSpecial": false
		},
		{
			"id": "SIGFtSGv",
			"type": "arrow",
			"x": 3703.7548347090915,
			"y": 1117.5755,
			"width": 2197.786886848839,
			"height": 311.5164715059128,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b32",
			"roundness": null,
			"seed": 1447143667,
			"version": 221,
			"versionNonce": 939241501,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795750977076,
			"created": 1795749749383,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-252.09197150591274
				],
				[
					-2197.786886848839,
					-252.09197150591274
				],
				[
					-2197.786886848839,
					59.42450000000008
				]
			],
			"startBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					0.7791827823636382,
					-0.00804289544235925
				]
			},
			"endBinding": {
				"elementId": "listing_event_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": [
				{
					"index": 2,
					"start": [
						0,
						-252.09197150591274
					],
					"end": [
						-2197.786886848839,
						-252.09197150591274
					]
				}
			],
			"startIsSpecial": false,
			"endIsSpecial": false
		},
		{
			"id": "BQr1mxFd",
			"type": "arrow",
			"x": 2865.033,
			"y": 1309,
			"width": 219.0329999999999,
			"height": 623.8203130196935,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b33",
			"roundness": null,
			"seed": 655607571,
			"version": 156,
			"versionNonce": 1829056083,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751462638,
			"created": 1795749783192,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					623.8203130196935
				],
				[
					-219.0329999999999,
					623.8203130196935
				]
			],
			"startBinding": {
				"elementId": "booking_reply_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"endBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					1.018181818181818,
					0.24016927516411216
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "JoWz4h5P",
			"type": "arrow",
			"x": 2475.033,
			"y": 1309,
			"width": 0,
			"height": 589,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b34",
			"roundness": null,
			"seed": 1739496915,
			"version": 92,
			"versionNonce": 1624613139,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795750977073,
			"created": 1795749791743,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					589
				]
			],
			"startBinding": {
				"elementId": "partner_request_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"endBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "ZIOUVGnr",
			"type": "arrow",
			"x": 2085.033,
			"y": 1309,
			"width": 363.22910014551894,
			"height": 620.3355717207892,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b35",
			"roundness": null,
			"seed": 1132974515,
			"version": 117,
			"versionNonce": 1239218707,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751715206,
			"created": 1795749806199,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					620.3355717207892
				],
				[
					-363.22910014551894,
					620.3355717207892
				]
			],
			"startBinding": {
				"elementId": "partner_event_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"endBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					1.0142857142857142,
					0.2111297643399098
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "EN3l79Zk",
			"type": "arrow",
			"x": 214,
			"y": 1243.012,
			"width": 455.9520198994638,
			"height": 688.4888058047256,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b36",
			"roundness": null,
			"seed": 482050717,
			"version": 215,
			"versionNonce": 1073824467,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751067025,
			"created": 1795749848651,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					-53.511519899463735,
					0
				],
				[
					-53.511519899463735,
					688.4888058047256
				],
				[
					402.44050000000004,
					688.4888058047256
				]
			],
			"startBinding": {
				"elementId": "pms_subscription_controller",
				"mode": "orbit",
				"fixedPoint": [
					-0.01818181818181818,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "subscription_service",
				"mode": "orbit",
				"fixedPoint": [
					-0.01610481010415786,
					0.22917338170604656
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": [
				{
					"index": 2,
					"start": [
						-53.511519899463735,
						0
					],
					"end": [
						-53.511519899463735,
						688.4888058047256
					]
				}
			],
			"startIsSpecial": false,
			"endIsSpecial": false
		},
		{
			"id": "s4JtZ8sW",
			"type": "arrow",
			"x": 1505.9679478602525,
			"y": 1309,
			"width": 0.12204800577160313,
			"height": 589,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b37",
			"roundness": null,
			"seed": 604494131,
			"version": 51,
			"versionNonce": 117063603,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751715206,
			"created": 1795749929770,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					-0.12204800577160313,
					589
				]
			],
			"startBinding": {
				"elementId": "listing_event_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"endBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "wg11m0VH",
			"type": "arrow",
			"x": 1001,
			"y": 1926.5748522575186,
			"width": 288.80389985448096,
			"height": 0.9852177684304024,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b38",
			"roundness": null,
			"seed": 1844213181,
			"version": 130,
			"versionNonce": 1738395987,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751715206,
			"created": 1795749971266,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					288.80389985448096,
					0.9852177684304024
				]
			],
			"startBinding": {
				"elementId": "subscription_service",
				"mode": "orbit",
				"fixedPoint": [
					1.0161048101041577,
					0.1881237688126551
				]
			},
			"endBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					-0.014285714285714285,
					0.19633391688290847
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "5QWGqqox",
			"type": "arrow",
			"x": 385.033,
			"y": 1309,
			"width": 979.0056040530184,
			"height": 589,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b39",
			"roundness": null,
			"seed": 527720253,
			"version": 90,
			"versionNonce": 1025388275,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751715206,
			"created": 1795749991780,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					294.5
				],
				[
					979.0056040530184,
					294.5
				],
				[
					979.0056040530184,
					589
				]
			],
			"startBinding": {
				"elementId": "pms_subscription_controller",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"endBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.16246358142508913,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "2Nb5m18P",
			"type": "arrow",
			"x": 1001,
			"y": 1243.012,
			"width": 433.4969906008539,
			"height": 654.988,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3A",
			"roundness": null,
			"seed": 1686081779,
			"version": 244,
			"versionNonce": 1778505875,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751715206,
			"created": 1795750458229,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					40,
					0
				],
				[
					40,
					200.81980068383632
				],
				[
					433.4969906008539,
					200.81980068383632
				],
				[
					433.4969906008539,
					654.988
				]
			],
			"startBinding": {
				"elementId": "pms_scheduler",
				"mode": "orbit",
				"fixedPoint": [
					1.0161048101041577,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.3302216446342213,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": [
				{
					"index": 3,
					"start": [
						40,
						200.81980068383632
					],
					"end": [
						433.4969906008539,
						200.81980068383632
					]
				}
			],
			"startIsSpecial": false,
			"endIsSpecial": false
		},
		{
			"id": "g2uSpV5K",
			"type": "arrow",
			"x": 808.75750595,
			"y": 1309,
			"width": 0,
			"height": 589,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3B",
			"roundness": null,
			"seed": 458483165,
			"version": 88,
			"versionNonce": 1836529373,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795750893654,
			"created": 1795750892210,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					589
				]
			],
			"startBinding": {
				"elementId": "pms_scheduler",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"endBinding": {
				"elementId": "subscription_service",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "WUxdiuGi",
			"type": "arrow",
			"x": 911.9627913593706,
			"y": 1309,
			"width": 1467.9832110329291,
			"height": 589,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3C",
			"roundness": null,
			"seed": 1360144595,
			"version": 615,
			"versionNonce": 997307069,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751428341,
			"created": 1795750957791,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					229.76430367421244
				],
				[
					1467.9832110329291,
					229.76430367421244
				],
				[
					1467.9832110329291,
					589
				]
			],
			"startBinding": {
				"elementId": "pms_scheduler",
				"mode": "orbit",
				"fixedPoint": [
					0.7771169205438879,
					1.05
				]
			},
			"endBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					0.21195758300696896,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": [
				{
					"index": 2,
					"start": [
						0,
						229.76430367421244
					],
					"end": [
						1467.9832110329291,
						229.76430367421244
					]
				}
			],
			"startIsSpecial": false,
			"endIsSpecial": false
		},
		{
			"id": "PaEJpoNl",
			"type": "arrow",
			"x": 808.75750595,
			"y": 2030,
			"width": 0,
			"height": 724.9999999999995,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3D",
			"roundness": null,
			"seed": 1425147699,
			"version": 518,
			"versionNonce": 1970885683,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751071753,
			"created": 1795751002608,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					724.9999999999995
				]
			],
			"startBinding": {
				"elementId": "subscription_service",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"endBinding": {
				"elementId": "subscription_model",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.05000000000000379
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "Ss0MvmkA",
			"type": "arrow",
			"x": 616.4405,
			"y": 1964.012,
			"width": 337.6832810553836,
			"height": 1546.0000000000002,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3E",
			"roundness": null,
			"seed": 288452339,
			"version": 282,
			"versionNonce": 756793075,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751506331,
			"created": 1795751042442,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					-337.6832810553836,
					0
				],
				[
					-337.6832810553836,
					1546.0000000000002
				],
				[
					0,
					1546.0000000000002
				]
			],
			"startBinding": {
				"elementId": "subscription_service",
				"mode": "orbit",
				"fixedPoint": [
					-0.01610481010415786,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "paypal_client",
				"mode": "orbit",
				"fixedPoint": [
					-0.01610481010415786,
					0.5001
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": [
				{
					"index": 2,
					"start": [
						-337.6832810553836,
						0
					],
					"end": [
						-337.6832810553836,
						1546.0000000000002
					]
				}
			],
			"startIsSpecial": false,
			"endIsSpecial": false
		},
		{
			"id": "5OTCcVfP",
			"type": "arrow",
			"x": 1422.2635191484806,
			"y": 2030,
			"width": 535.0360218230654,
			"height": 724.9999999999995,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3F",
			"roundness": null,
			"seed": 8312317,
			"version": 256,
			"versionNonce": 1006587443,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751715206,
			"created": 1795751080486,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					270.45773858406665
				],
				[
					-535.0360218230654,
					270.45773858406665
				],
				[
					-535.0360218230654,
					724.9999999999995
				]
			],
			"startBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.30109433165238,
					1.05
				]
			},
			"endBinding": {
				"elementId": "subscription_model",
				"mode": "orbit",
				"fixedPoint": [
					0.710724051662661,
					-0.05000000000000379
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": [
				{
					"index": 2,
					"start": [
						0,
						270.45773858406665
					],
					"end": [
						-535.0360218230654,
						270.45773858406665
					]
				}
			],
			"startIsSpecial": false,
			"endIsSpecial": false
		},
		{
			"id": "sO44bcIx",
			"type": "arrow",
			"x": 2370.1614790552785,
			"y": 2030,
			"width": 1413.8156965153503,
			"height": 724.9999999999995,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3G",
			"roundness": null,
			"seed": 2037045213,
			"version": 95,
			"versionNonce": 739057437,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751109301,
			"created": 1795751105851,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					362.5
				],
				[
					-1413.8156965153503,
					362.5
				],
				[
					-1413.8156965153503,
					724.9999999999995
				]
			],
			"startBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					0.18230751228872275,
					1.05
				]
			},
			"endBinding": {
				"elementId": "subscription_model",
				"mode": "orbit",
				"fixedPoint": [
					0.8962468613467868,
					-0.05000000000000379
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "4nmN3StH",
			"type": "arrow",
			"x": 1289,
			"y": 3550.4359943006607,
			"width": 480.24249405,
			"height": 663.4359943006607,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3H",
			"roundness": null,
			"seed": 1947428659,
			"version": 271,
			"versionNonce": 1931056275,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751578679,
			"created": 1795751144033,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					-256.38343303571537,
					0
				],
				[
					-256.38343303571537,
					-497.22233134946373
				],
				[
					-480.24249405,
					-497.22233134946373
				],
				[
					-480.24249405,
					-663.4359943006607
				]
			],
			"startBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					-0.014285714285714285,
					0.8369666191721724
				]
			},
			"endBinding": {
				"elementId": "subscription_model",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": [
				{
					"index": 2,
					"start": [
						-256.38343303571537,
						0
					],
					"end": [
						-256.38343303571537,
						-497.22233134946373
					]
				},
				{
					"index": 3,
					"start": [
						-256.38343303571537,
						-497.22233134946373
					],
					"end": [
						-480.24249405,
						-497.22233134946373
					]
				}
			],
			"startIsSpecial": false,
			"endIsSpecial": false
		},
		{
			"id": "knggXz96",
			"type": "arrow",
			"x": 1001,
			"y": 1995.581460001659,
			"width": 288,
			"height": 1479.2684713932242,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3I",
			"roundness": null,
			"seed": 204265405,
			"version": 274,
			"versionNonce": 1119849011,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751578679,
			"created": 1795751186927,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					141.69695646290143,
					0
				],
				[
					141.69695646290143,
					1479.2684713932242
				],
				[
					288,
					1479.2684713932242
				]
			],
			"startBinding": {
				"elementId": "subscription_service",
				"mode": "orbit",
				"fixedPoint": [
					1.0161048101041577,
					0.7631788333471585
				]
			},
			"endBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					-0.014285714285714285,
					0.20708276162402703
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": [
				{
					"index": 2,
					"start": [
						141.69695646290143,
						0
					],
					"end": [
						141.69695646290143,
						1479.2684713932242
					]
				}
			],
			"startIsSpecial": false,
			"endIsSpecial": false
		},
		{
			"id": "VjL5pOuu",
			"type": "arrow",
			"x": 1505.8458998544809,
			"y": 2030,
			"width": 0.8038998544809601,
			"height": 725,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3J",
			"roundness": null,
			"seed": 2079695923,
			"version": 81,
			"versionNonce": 100470739,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751715206,
			"created": 1795751209728,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					-0.8038998544809601,
					725
				]
			],
			"startBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"endBinding": {
				"elementId": "publication_model",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "7X6Fcb8S",
			"type": "arrow",
			"x": 1721.803899854481,
			"y": 1995.445543954478,
			"width": 363.22910014551894,
			"height": 759.5544560455221,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3K",
			"roundness": null,
			"seed": 1651887837,
			"version": 106,
			"versionNonce": 2047974771,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751715206,
			"created": 1795751228354,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					363.22910014551894,
					0
				],
				[
					363.22910014551894,
					759.5544560455221
				]
			],
			"startBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					1.0142857142857142,
					0.7620461996206491
				]
			},
			"endBinding": {
				"elementId": "rating_snapshot_model",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "Ha7hnwmG",
			"type": "arrow",
			"x": 2431.2583957156303,
			"y": 2030,
			"width": 808.5202451955286,
			"height": 725,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3L",
			"roundness": null,
			"seed": 1926623315,
			"version": 655,
			"versionNonce": 260461341,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751428341,
			"created": 1795751256173,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					264.37849148842906
				],
				[
					-808.5202451955286,
					264.37849148842906
				],
				[
					-808.5202451955286,
					725
				]
			],
			"startBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					0.3674496839867584,
					1.05
				]
			},
			"endBinding": {
				"elementId": "publication_model",
				"mode": "orbit",
				"fixedPoint": [
					0.780328929809766,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": [
				{
					"index": 2,
					"start": [
						0,
						264.37849148842906
					],
					"end": [
						-808.5202451955286,
						264.37849148842906
					]
				}
			],
			"startIsSpecial": false,
			"endIsSpecial": false
		},
		{
			"id": "Gbfu0PD6",
			"type": "arrow",
			"x": 2475.033,
			"y": 3576,
			"width": 869.174732602879,
			"height": 91.73332684191473,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3M",
			"roundness": null,
			"seed": 864482781,
			"version": 165,
			"versionNonce": 1096141779,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751578679,
			"created": 1795751320534,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					91.73332684191473
				],
				[
					-869.174732602879,
					91.73332684191473
				],
				[
					-869.174732602879,
					0
				]
			],
			"startBinding": {
				"elementId": "outbox_relay",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"endBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					0.740138731897907,
					1.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": [
				{
					"index": 2,
					"start": [
						0,
						91.73332684191473
					],
					"end": [
						-869.174732602879,
						91.73332684191473
					]
				}
			],
			"startIsSpecial": false,
			"endIsSpecial": false
		},
		{
			"id": "pDhFdrMl",
			"type": "arrow",
			"x": 1721,
			"y": 3510.012,
			"width": 364.0329999999999,
			"height": 623.0120000000002,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3N",
			"roundness": null,
			"seed": 911421405,
			"version": 88,
			"versionNonce": 820543709,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751335034,
			"created": 1795751333921,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					364.0329999999999,
					0
				],
				[
					364.0329999999999,
					-623.0120000000002
				]
			],
			"startBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					1.0142857142857142,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "rating_snapshot_model",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "1uoVzhNV",
			"type": "arrow",
			"x": 1677.5316326163595,
			"y": 3444,
			"width": 797.5013673836404,
			"height": 557,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3O",
			"roundness": null,
			"seed": 2005652413,
			"version": 109,
			"versionNonce": 1123211635,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751578679,
			"created": 1795751344924,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-274.5124265192544
				],
				[
					797.5013673836404,
					-274.5124265192544
				],
				[
					797.5013673836404,
					-557
				]
			],
			"startBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					0.9107896014675226,
					-0.05
				]
			},
			"endBinding": {
				"elementId": "forwarded_booking_model",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": [
				{
					"index": 2,
					"start": [
						0,
						-274.5124265192544
					],
					"end": [
						797.5013673836404,
						-274.5124265192544
					]
				}
			],
			"startIsSpecial": false,
			"endIsSpecial": false
		},
		{
			"id": "MJ8dMQ07",
			"type": "arrow",
			"x": 1505.042,
			"y": 3444,
			"width": 0,
			"height": 557,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3P",
			"roundness": null,
			"seed": 1952062973,
			"version": 39,
			"versionNonce": 1797355677,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751364536,
			"created": 1795751363614,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-557
				]
			],
			"startBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.05
				]
			},
			"endBinding": {
				"elementId": "publication_model",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "7zvcyE1I",
			"type": "arrow",
			"x": 2475.033,
			"y": 2030,
			"width": 0,
			"height": 725,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3Q",
			"roundness": null,
			"seed": 2144208819,
			"version": 109,
			"versionNonce": 636711123,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751432867,
			"created": 1795751431212,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					725
				]
			],
			"startBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1.05
				]
			},
			"endBinding": {
				"elementId": "forwarded_booking_model",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "H34YQrtj",
			"type": "arrow",
			"x": 2646,
			"y": 1964.012,
			"width": 1219.9592049073206,
			"height": 1479.988,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3R",
			"roundness": null,
			"seed": 1424903155,
			"version": 402,
			"versionNonce": 1423782675,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751578679,
			"created": 1795751446916,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					171.0943750939914,
					0
				],
				[
					171.0943750939914,
					1345.0101625960194
				],
				[
					-1048.8648298133292,
					1345.0101625960194
				],
				[
					-1048.8648298133292,
					1479.988
				]
			],
			"startBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					1.018181818181818,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					0.7193694528254068,
					-0.05
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": [
				{
					"index": 2,
					"start": [
						171.0943750939914,
						0
					],
					"end": [
						171.0943750939914,
						1345.0101625960194
					]
				},
				{
					"index": 3,
					"start": [
						171.0943750939914,
						1345.0101625960194
					],
					"end": [
						-1048.8648298133292,
						1345.0101625960194
					]
				}
			],
			"startIsSpecial": false,
			"endIsSpecial": false
		},
		{
			"id": "7hwhxYq1",
			"type": "arrow",
			"x": 1340.4462076264845,
			"y": 2030,
			"width": 908.3861260461292,
			"height": 1480.0120000000002,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b3S",
			"roundness": null,
			"seed": 975888317,
			"version": 622,
			"versionNonce": 1132689171,
			"isDeleted": false,
			"boundElements": null,
			"updated": 1795751715206,
			"created": 1795751554110,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					173.9492483837921
				],
				[
					-908.3861260461292,
					173.9492483837921
				],
				[
					-908.3861260461292,
					1285.3847961661613
				],
				[
					-241.17071277941795,
					1285.3847961661613
				],
				[
					-241.17071277941795,
					1480.0120000000002
				],
				[
					-51.446207626484465,
					1480.0120000000002
				]
			],
			"startBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.10629120898096073,
					1.05
				]
			},
			"endBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					-0.014285714285714285,
					0.5001
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": [
				{
					"index": 2,
					"start": [
						0,
						173.9492483837921
					],
					"end": [
						-908.3861260461292,
						173.9492483837921
					]
				},
				{
					"index": 3,
					"start": [
						-908.3861260461292,
						173.9492483837921
					],
					"end": [
						-908.3861260461292,
						1285.3847961661613
					]
				},
				{
					"index": 4,
					"start": [
						-908.3861260461292,
						1285.3847961661613
					],
					"end": [
						-241.17071277941795,
						1285.3847961661613
					]
				},
				{
					"index": 5,
					"start": [
						-241.17071277941795,
						1285.3847961661613
					],
					"end": [
						-241.17071277941795,
						1480.0120000000002
					]
				}
			],
			"startIsSpecial": false,
			"endIsSpecial": false
		},
		{
			"angle": 0,
			"strokeColor": "#1a1a1a",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 2001,
			"version": 3,
			"versionNonce": 1594975709,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749489186,
			"link": null,
			"locked": false,
			"id": "PhQY4Y1p",
			"type": "text",
			"x": 40,
			"y": 84,
			"width": 1011.75927734375,
			"height": 71.25,
			"text": "[Component Diagram] Provider Portal - PMS Integration Service ^title\n\nRoomScanner Squad 9 | Team 17 | 2026-11-26 | D11 v1 | L1 layers: entry/Controller, Service, Domain Model, Repository",
			"originalText": "[Component Diagram] Provider Portal - PMS Integration Service ^title\n\nRoomScanner Squad 9 | Team 17 | 2026-11-26 | D11 v1 | L1 layers: entry/Controller, Service, Domain Model, Repository",
			"rawText": "[Component Diagram] Provider Portal - PMS Integration Service ^title\n\nRoomScanner Squad 9 | Team 17 | 2026-11-26 | D11 v1 | L1 layers: entry/Controller, Service, Domain Model, Repository",
			"fontSize": 19,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"autoResize": true,
			"lineHeight": 1.25,
			"index": "a1",
			"created": null,
			"hasTextLink": false,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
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
			"seed": 2106,
			"version": 4,
			"versionNonce": 1127335187,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749494736,
			"link": null,
			"locked": false,
			"id": "gateway_filter",
			"type": "arrow",
			"x": 385,
			"y": 310,
			"width": 75,
			"height": 340,
			"points": [
				[
					0,
					0
				],
				[
					0,
					50
				],
				[
					-75,
					50
				],
				[
					-75,
					74
				],
				[
					0,
					74
				],
				[
					0,
					340
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "api_gateway",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"endBinding": {
				"elementId": "security_filter",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "gateway_filter"
			},
			"index": "b0i",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2107,
			"version": 328,
			"versionNonce": 1769632509,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749614927,
			"link": null,
			"locked": false,
			"id": "filter_controller",
			"type": "arrow",
			"x": 385,
			"y": 770,
			"width": 99,
			"height": 413,
			"points": [
				[
					0,
					0
				],
				[
					0,
					274
				],
				[
					-99,
					274
				],
				[
					-99,
					298
				],
				[
					0,
					298
				],
				[
					0,
					413
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "security_filter",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"endBinding": {
				"elementId": "pms_subscription_controller",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "filter_controller"
			},
			"index": "b0j",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2108,
			"version": 328,
			"versionNonce": 374052317,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749843370,
			"link": null,
			"locked": false,
			"id": "controller_subscription",
			"type": "arrow",
			"x": 330,
			"y": 1303,
			"width": 416.627,
			"height": 601,
			"points": [
				[
					0,
					0
				],
				[
					0,
					45.8161
				],
				[
					416.627,
					45.8161
				],
				[
					416.627,
					601
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "pms_subscription_controller",
				"mode": "orbit",
				"fixedPoint": [
					0.3333333333333333,
					1
				]
			},
			"endBinding": {
				"elementId": "subscription_service",
				"mode": "orbit",
				"fixedPoint": [
					0.33333333333333315,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "controller_subscription"
			},
			"index": "b0k",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2109,
			"version": 328,
			"versionNonce": 291838589,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749990178,
			"link": null,
			"locked": false,
			"id": "controller_publication",
			"type": "arrow",
			"x": 440,
			"y": 1303,
			"width": 939,
			"height": 601,
			"points": [
				[
					0,
					0
				],
				[
					0,
					102.4126
				],
				[
					939,
					102.4126
				],
				[
					939,
					601
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "pms_subscription_controller",
				"mode": "orbit",
				"fixedPoint": [
					0.6666666666666666,
					1
				]
			},
			"endBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.2,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "controller_publication"
			},
			"index": "b0l",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2110,
			"version": 4,
			"versionNonce": 40356125,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795750890753,
			"link": null,
			"locked": false,
			"id": "scheduler_subscription",
			"type": "arrow",
			"x": 715.5804,
			"y": 1303,
			"width": 239.2331,
			"height": 601,
			"points": [
				[
					0,
					0
				],
				[
					0,
					159.009
				],
				[
					155.2331,
					159.009
				],
				[
					155.2331,
					365
				],
				[
					239.2331,
					365
				],
				[
					239.2331,
					389
				],
				[
					155.2331,
					389
				],
				[
					155.2331,
					601
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "pms_scheduler",
				"mode": "orbit",
				"fixedPoint": [
					0.25000006710337547,
					1
				]
			},
			"endBinding": {
				"elementId": "subscription_service",
				"mode": "orbit",
				"fixedPoint": [
					0.6666666666666665,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "scheduler_subscription"
			},
			"index": "b0m",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2111,
			"version": 4,
			"versionNonce": 1005330867,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795750456787,
			"link": null,
			"locked": false,
			"id": "scheduler_publication",
			"type": "arrow",
			"x": 808.7203,
			"y": 1303,
			"width": 654.2797,
			"height": 601,
			"points": [
				[
					0,
					0
				],
				[
					0,
					215.6054
				],
				[
					654.2797,
					215.6054
				],
				[
					654.2797,
					601
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "pms_scheduler",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"endBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.4,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "scheduler_publication"
			},
			"index": "b0n",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2112,
			"version": 4,
			"versionNonce": 576270739,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795750954042,
			"link": null,
			"locked": false,
			"id": "scheduler_relay",
			"type": "arrow",
			"x": 901.8600999999999,
			"y": 1308.9999999999998,
			"width": 1490.6399000000001,
			"height": 589.0000000000002,
			"points": [
				[
					0,
					0
				],
				[
					1.1368683772161603e-13,
					266.2018000000002
				],
				[
					1490.6399000000001,
					266.2018000000002
				],
				[
					1490.6399000000001,
					589.0000000000002
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "pms_scheduler",
				"mode": "orbit",
				"fixedPoint": [
					0.7499999328966245,
					1
				]
			},
			"endBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					0.25,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "scheduler_relay"
			},
			"index": "b0o",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2113,
			"version": 5,
			"versionNonce": 842889715,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749928101,
			"link": null,
			"locked": false,
			"id": "listing_publication",
			"type": "arrow",
			"x": 1505.925555983161,
			"y": 1309,
			"width": 77,
			"height": 588.9999999999998,
			"points": [
				[
					0,
					0
				],
				[
					-0.9255559831610753,
					131
				],
				[
					76.07444401683892,
					131
				],
				[
					76.07444401683892,
					155
				],
				[
					-0.9255559831610753,
					155
				],
				[
					-0.9255559831610753,
					322.7982
				],
				[
					41.074444016838925,
					322.7982
				],
				[
					41.07444401683915,
					588.9999999999998
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "listing_event_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"endBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.6,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "listing_publication"
			},
			"index": "b0p",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2114,
			"version": 4,
			"versionNonce": 1552519795,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749804635,
			"link": null,
			"locked": false,
			"id": "partner_event_publication",
			"type": "arrow",
			"x": 2085,
			"y": 1303,
			"width": 454,
			"height": 601,
			"points": [
				[
					0,
					0
				],
				[
					0,
					385.3946
				],
				[
					-454,
					385.3946
				],
				[
					-454,
					601
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "partner_event_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"endBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.8,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "partner_event_publication"
			},
			"index": "b0q",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2115,
			"version": 4,
			"versionNonce": 555673235,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749790359,
			"link": null,
			"locked": false,
			"id": "request_relay",
			"type": "arrow",
			"x": 2475.032052631579,
			"y": 1309,
			"width": 77,
			"height": 589,
			"points": [
				[
					0,
					0
				],
				[
					-0.03205263157906302,
					203
				],
				[
					76.96794736842094,
					203
				],
				[
					76.96794736842094,
					227
				],
				[
					-0.03205263157906302,
					227
				],
				[
					0.0004093249426659895,
					589
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "partner_request_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"endBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "request_relay"
			},
			"index": "b0r",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2116,
			"version": 4,
			"versionNonce": 442589139,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749781282,
			"link": null,
			"locked": false,
			"id": "reply_relay",
			"type": "arrow",
			"x": 2865.032602878051,
			"y": 1309,
			"width": 307.53260287805097,
			"height": 589,
			"points": [
				[
					0,
					0
				],
				[
					-0.032602878050965955,
					492.5874
				],
				[
					-307.53260287805097,
					492.5874
				],
				[
					-307.53260287805097,
					589
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "booking_reply_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"endBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					0.75,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "reply_relay"
			},
			"index": "b0s",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2117,
			"version": 4,
			"versionNonce": 494457085,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749969668,
			"link": null,
			"locked": false,
			"id": "subscription_publication",
			"type": "arrow",
			"x": 845.9762,
			"y": 2024,
			"width": 519.0238,
			"height": 43.8077,
			"points": [
				[
					0,
					0
				],
				[
					0,
					43.8077
				],
				[
					519.0238,
					43.8077
				],
				[
					519.0238,
					0
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "subscription_service",
				"mode": "orbit",
				"fixedPoint": [
					0.5999999999999999,
					1
				]
			},
			"endBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.16666666666666666,
					1
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "subscription_publication"
			},
			"index": "b0t",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2118,
			"version": 5,
			"versionNonce": 1077618675,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751000357,
			"link": null,
			"locked": false,
			"id": "subscription_uses",
			"type": "arrow",
			"x": 696.9524000000001,
			"y": 2030.0000000000002,
			"width": 77.62800000000004,
			"height": 724.9999999999993,
			"points": [
				[
					0,
					0
				],
				[
					-1.1368683772161603e-13,
					33.99999999999977
				],
				[
					-59.000000000000114,
					33.99999999999977
				],
				[
					-59.000000000000114,
					57.99999999999977
				],
				[
					-1.1368683772161603e-13,
					57.99999999999977
				],
				[
					-1.1368683772161603e-13,
					91.92309999999978
				],
				[
					18.627999999999886,
					91.92309999999978
				],
				[
					18.62799999999993,
					724.9999999999993
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "subscription_service",
				"mode": "orbit",
				"fixedPoint": [
					0.19999999999999993,
					1
				]
			},
			"endBinding": {
				"elementId": "subscription_model",
				"mode": "orbit",
				"fixedPoint": [
					0.25000006710337547,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "subscription_uses"
			},
			"index": "b0u",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2119,
			"version": 5,
			"versionNonce": 865207539,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751208068,
			"link": null,
			"locked": false,
			"id": "publication_uses",
			"type": "arrow",
			"x": 1505.0403425250838,
			"y": 2030,
			"width": 70.04034252508382,
			"height": 725,
			"points": [
				[
					0,
					0
				],
				[
					-0.04034252508381542,
					146.0385
				],
				[
					-70.04034252508382,
					146.0385
				],
				[
					-70.04034252508382,
					725
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"endBinding": {
				"elementId": "publication_model",
				"mode": "orbit",
				"fixedPoint": [
					0.3333333333333333,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "publication_uses"
			},
			"index": "b0v",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2120,
			"version": 5,
			"versionNonce": 1153430045,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751226897,
			"link": null,
			"locked": false,
			"id": "publication_rating",
			"type": "arrow",
			"x": 1645,
			"y": 2030.0000000000002,
			"width": 440.03262701061067,
			"height": 724.9999999999998,
			"points": [
				[
					0,
					0
				],
				[
					0,
					200.15379999999976
				],
				[
					440,
					200.15379999999976
				],
				[
					440.03262701061067,
					724.9999999999998
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.8333333333333334,
					1
				]
			},
			"endBinding": {
				"elementId": "rating_snapshot_model",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "publication_rating"
			},
			"index": "b0w",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2121,
			"version": 75,
			"versionNonce": 1375355197,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751078646,
			"link": null,
			"locked": false,
			"id": "publication_plan_check",
			"type": "arrow",
			"x": 1414.9999999999998,
			"y": 2030,
			"width": 606.2797,
			"height": 725,
			"points": [
				[
					0,
					0
				],
				[
					2.2737367544323206e-13,
					254.2692
				],
				[
					-606.2796999999998,
					254.2692
				],
				[
					-568.3374300637906,
					725
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.2857142857142857,
					1
				]
			},
			"endBinding": {
				"elementId": "subscription_model",
				"mode": "orbit",
				"fixedPoint": [
					0.6131829067169534,
					0.38681709328304803
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "publication_plan_check"
			},
			"index": "b0x",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2122,
			"version": 27,
			"versionNonce": 935676019,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751429745,
			"link": null,
			"locked": false,
			"id": "relay_uses",
			"type": "arrow",
			"x": 2574,
			"y": 2030,
			"width": 99,
			"height": 725,
			"points": [
				[
					0,
					0
				],
				[
					0,
					308.3846
				],
				[
					-99,
					308.3846
				],
				[
					-98.96746851108674,
					725
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					0.8,
					1
				]
			},
			"endBinding": {
				"elementId": "forwarded_booking_model",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "relay_uses"
			},
			"index": "b0y",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2123,
			"version": 99,
			"versionNonce": 187906845,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751098062,
			"link": null,
			"locked": false,
			"id": "relay_plan_check",
			"type": "arrow",
			"x": 2376,
			"y": 2030,
			"width": 1474.1399,
			"height": 725,
			"points": [
				[
					0,
					0
				],
				[
					0,
					362.5
				],
				[
					-1474.1399,
					362.5
				],
				[
					-1428.4313412205174,
					725
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					0.2,
					1
				]
			},
			"endBinding": {
				"elementId": "subscription_model",
				"mode": "orbit",
				"fixedPoint": [
					0.8796081600438568,
					0.12039183995614924
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "relay_plan_check"
			},
			"index": "b0z",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2124,
			"version": 25,
			"versionNonce": 591452435,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751247021,
			"link": null,
			"locked": false,
			"id": "relay_publication_check",
			"type": "arrow",
			"x": 2442.0000000000005,
			"y": 2030,
			"width": 867.0000000000007,
			"height": 725,
			"points": [
				[
					0,
					0
				],
				[
					-4.547473508864641e-13,
					416.6154
				],
				[
					-867.0000000000005,
					416.6154
				],
				[
					-867.0000000000007,
					725
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					0.4,
					1
				]
			},
			"endBinding": {
				"elementId": "publication_model",
				"mode": "orbit",
				"fixedPoint": [
					0.6666666666666666,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "relay_publication_check"
			},
			"index": "b10",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2125,
			"version": 5,
			"versionNonce": 1365120797,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751162949,
			"link": null,
			"locked": false,
			"id": "subscription_repo",
			"type": "arrow",
			"x": 920.4881,
			"y": 2030,
			"width": 427.0119,
			"height": 1414,
			"points": [
				[
					0,
					0
				],
				[
					0,
					470.7308
				],
				[
					144.5119,
					470.7308
				],
				[
					144.5119,
					898.8861
				],
				[
					427.0119,
					898.8861
				],
				[
					427.01189999999997,
					1414
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "subscription_service",
				"mode": "orbit",
				"fixedPoint": [
					0.8,
					1
				]
			},
			"endBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					0.125,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "subscription_repo"
			},
			"index": "b11",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2126,
			"version": 5,
			"versionNonce": 1969863421,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751551631,
			"link": null,
			"locked": false,
			"id": "publication_repo",
			"type": "arrow",
			"x": 1595,
			"y": 2030,
			"width": 310.33330000000024,
			"height": 1413.9999999999995,
			"points": [
				[
					0,
					0
				],
				[
					0,
					524.8462
				],
				[
					167.8333,
					524.8462
				],
				[
					167.8333,
					958.0396
				],
				[
					-142.5,
					958.0396
				],
				[
					-142.50000000000023,
					1413.9999999999995
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "publication_service",
				"mode": "orbit",
				"fixedPoint": [
					0.7142857142857143,
					1
				]
			},
			"endBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					0.375,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "publication_repo"
			},
			"index": "b12",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2127,
			"version": 25,
			"versionNonce": 473799859,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751445171,
			"link": null,
			"locked": false,
			"id": "relay_repo",
			"type": "arrow",
			"x": 2508,
			"y": 2030.0000000000002,
			"width": 898,
			"height": 1413.9999999999993,
			"points": [
				[
					0,
					0
				],
				[
					0,
					578.9614999999998
				],
				[
					-707.5833,
					578.9614999999998
				],
				[
					-707.5833,
					1017.1930999999997
				],
				[
					-898,
					1017.1930999999997
				],
				[
					-898,
					1413.9999999999993
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					0.6,
					1
				]
			},
			"endBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					0.75,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "relay_repo"
			},
			"index": "b13",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2128,
			"version": 52,
			"versionNonce": 1177847795,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751141166,
			"link": null,
			"locked": false,
			"id": "repo_map_subscription",
			"type": "arrow",
			"x": 1400,
			"y": 3444,
			"width": 591.2797,
			"height": 557,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-337.6535
				],
				[
					-591.2797,
					-337.6535
				],
				[
					-591.2434846830918,
					-557
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					0.25,
					0
				]
			},
			"endBinding": {
				"elementId": "subscription_model",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "repo_map_subscription"
			},
			"index": "b14",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2129,
			"version": 4,
			"versionNonce": 579307837,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751362133,
			"link": null,
			"locked": false,
			"id": "repo_map_publication",
			"type": "arrow",
			"x": 1505.0414814814815,
			"y": 3444,
			"width": 62,
			"height": 557,
			"points": [
				[
					0,
					0
				],
				[
					-0.04148148148146902,
					-480
				],
				[
					61.95851851851853,
					-480
				],
				[
					61.95851851851853,
					-504
				],
				[
					-0.04148148148146902,
					-504
				],
				[
					-0.0037526679220718506,
					-557
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"endBinding": {
				"elementId": "publication_model",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "repo_map_publication"
			},
			"index": "b15",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2130,
			"version": 4,
			"versionNonce": 1238471453,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751332314,
			"link": null,
			"locked": false,
			"id": "repo_map_rating",
			"type": "arrow",
			"x": 1557.5000000000002,
			"y": 3444.0000000000005,
			"width": 527.5324238382555,
			"height": 557.0000000000005,
			"points": [
				[
					0,
					0
				],
				[
					-2.2737367544323206e-13,
					-219.34650000000045
				],
				[
					527.4999999999998,
					-219.34650000000045
				],
				[
					527.5324238382552,
					-557.0000000000005
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					0.625,
					0
				]
			},
			"endBinding": {
				"elementId": "rating_snapshot_model",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "repo_map_rating"
			},
			"index": "b16",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2131,
			"version": 4,
			"versionNonce": 1589096189,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751343131,
			"link": null,
			"locked": false,
			"id": "repo_map_forwarded",
			"type": "arrow",
			"x": 1662.5,
			"y": 3444,
			"width": 812.5325084493334,
			"height": 557,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-160.1931
				],
				[
					812.5,
					-160.1931
				],
				[
					812.5325084493334,
					-557
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					0.875,
					0
				]
			},
			"endBinding": {
				"elementId": "forwarded_booking_model",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "repo_map_forwarded"
			},
			"index": "b17",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2132,
			"version": 3,
			"versionNonce": 600567827,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749653631,
			"link": null,
			"locked": false,
			"id": "repo_db",
			"type": "arrow",
			"x": 1505,
			"y": 3570,
			"width": 132,
			"height": 360,
			"points": [
				[
					0,
					0
				],
				[
					0,
					42
				],
				[
					-132,
					42
				],
				[
					-132,
					66
				],
				[
					0,
					66
				],
				[
					0,
					360
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"endBinding": {
				"elementId": "pms_integration",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "repo_db"
			},
			"index": "b18",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2133,
			"version": 4,
			"versionNonce": 1478386845,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795751036307,
			"link": null,
			"locked": false,
			"id": "subscription_paypal",
			"type": "arrow",
			"x": 771.4643,
			"y": 2024,
			"width": 348.5357,
			"height": 1426,
			"points": [
				[
					0,
					0
				],
				[
					0,
					639.0769
				],
				[
					348.5357,
					639.0769
				],
				[
					348.5357,
					1318.9604
				],
				[
					37.256,
					1318.9604
				],
				[
					37.256,
					1426
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "subscription_service",
				"mode": "orbit",
				"fixedPoint": [
					0.39999999999999986,
					1
				]
			},
			"endBinding": {
				"elementId": "paypal_client",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "subscription_paypal"
			},
			"index": "b19",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2134,
			"version": 3,
			"versionNonce": 1447460723,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749665811,
			"link": null,
			"locked": false,
			"id": "paypal_call",
			"type": "arrow",
			"x": 808.7203,
			"y": 3570,
			"width": 165,
			"height": 360,
			"points": [
				[
					0,
					0
				],
				[
					0,
					42
				],
				[
					165,
					42
				],
				[
					165,
					66
				],
				[
					0,
					66
				],
				[
					0,
					360
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "paypal_client",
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
					0.5001,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "paypal_call"
			},
			"index": "b1A",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2135,
			"version": 3,
			"versionNonce": 1555382515,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749556662,
			"link": null,
			"locked": false,
			"id": "relay_send",
			"type": "arrow",
			"x": 2640,
			"y": 1964,
			"width": 830,
			"height": 174.4245,
			"points": [
				[
					0,
					0
				],
				[
					415,
					0
				],
				[
					415,
					-174.4245
				],
				[
					830,
					-174.4245
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					1,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					0,
					0.8927613941018767
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "relay_send"
			},
			"index": "b1B",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2136,
			"version": 3,
			"versionNonce": 1193163869,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749640936,
			"link": null,
			"locked": false,
			"id": "outbox_read",
			"type": "arrow",
			"x": 2310,
			"y": 3530,
			"width": 595,
			"height": 0,
			"points": [
				[
					0,
					0
				],
				[
					-595,
					0
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "outbox_relay",
				"mode": "orbit",
				"fixedPoint": [
					0,
					0.6666666666666666
				]
			},
			"endBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					1,
					0.6666666666666666
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "outbox_read"
			},
			"index": "b1C",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2137,
			"version": 4,
			"versionNonce": 216260797,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749628671,
			"link": null,
			"locked": false,
			"id": "outbox_kafka",
			"type": "arrow",
			"x": 2646,
			"y": 3510.0119265306125,
			"width": 974.0298902723043,
			"height": 1634.4364265306128,
			"points": [
				[
					0,
					0
				],
				[
					974,
					-0.011926530612527131
				],
				[
					974.0298902723043,
					-1634.4364265306128
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "outbox_relay",
				"mode": "orbit",
				"fixedPoint": [
					1,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "outbox_kafka"
			},
			"index": "b1D",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2138,
			"version": 5,
			"versionNonce": 1725184435,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749747489,
			"link": null,
			"locked": false,
			"id": "kafka_listing",
			"type": "arrow",
			"x": 3674.9999999999995,
			"y": 1117.5755,
			"width": 2170,
			"height": 356.4892000000001,
			"points": [
				[
					0,
					0
				],
				[
					4.547473508864641e-13,
					-297.0647
				],
				[
					-2169.9999999999995,
					-297.0647
				],
				[
					-2169.958695193125,
					59.42450000000008
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					0.6833333333333333,
					0
				]
			},
			"endBinding": {
				"elementId": "listing_event_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "kafka_listing"
			},
			"index": "b1E",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2139,
			"version": 4,
			"versionNonce": 545734557,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749730120,
			"link": null,
			"locked": false,
			"id": "kafka_partner_events",
			"type": "arrow",
			"x": 3620.029252084814,
			"y": 1117.5755,
			"width": 1535.0292520848138,
			"height": 294.09350000000006,
			"points": [
				[
					0,
					0
				],
				[
					-0.02925208481383379,
					-234.669
				],
				[
					-1535.0292520848138,
					-234.669
				],
				[
					-1534.9969118791778,
					59.42450000000008
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"endBinding": {
				"elementId": "partner_event_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "kafka_partner_events"
			},
			"index": "b1F",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2140,
			"version": 4,
			"versionNonce": 1992458845,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749712264,
			"link": null,
			"locked": false,
			"id": "kafka_partner_requests",
			"type": "arrow",
			"x": 3565,
			"y": 1117.5755000000001,
			"width": 1090,
			"height": 231.6978000000001,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-172.27330000000023
				],
				[
					-1090,
					-172.27330000000023
				],
				[
					-1089.9678329904618,
					59.42449999999985
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					0.31666666666666665,
					0
				]
			},
			"endBinding": {
				"elementId": "partner_request_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "kafka_partner_requests"
			},
			"index": "b1G",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2141,
			"version": 4,
			"versionNonce": 105006227,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749697370,
			"link": null,
			"locked": false,
			"id": "kafka_replies",
			"type": "arrow",
			"x": 3510.000078154123,
			"y": 1119.4582638166478,
			"width": 645.000078154123,
			"height": 169.30220000000008,
			"points": [
				[
					0,
					0
				],
				[
					-7.815412300260505e-05,
					-111.76046381664787
				],
				[
					-645.000078154123,
					-111.76046381664787
				],
				[
					-644.9682076322474,
					57.541736183352214
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					0.13333333333333333,
					0
				]
			},
			"endBinding": {
				"elementId": "booking_reply_listener",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					0
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "kafka_replies"
			},
			"index": "b1H",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2142,
			"version": 3,
			"versionNonce": 704882803,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749533876,
			"link": null,
			"locked": false,
			"id": "pms_kafka",
			"type": "arrow",
			"x": 4354,
			"y": 1183.5755,
			"width": 584,
			"height": 0,
			"points": [
				[
					0,
					0
				],
				[
					-584,
					0
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "shared_pms",
				"mode": "orbit",
				"fixedPoint": [
					0,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					1,
					0.08042895442359249
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "pms_kafka"
			},
			"index": "b1I",
			"created": null,
			"hasTextLink": false
		},
		{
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
			"seed": 2143,
			"version": 3,
			"versionNonce": 2111527251,
			"isDeleted": true,
			"boundElements": [],
			"updated": 1795749517130,
			"link": null,
			"locked": false,
			"id": "boundary_discovery",
			"type": "arrow",
			"x": 2475,
			"y": 434,
			"width": 94,
			"height": 124,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-50
				],
				[
					94,
					-50
				],
				[
					94,
					-74
				],
				[
					0,
					-74
				],
				[
					0,
					-124
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "pms_integration_service",
				"mode": "orbit",
				"fixedPoint": [
					0.7861952861952862,
					0
				]
			},
			"endBinding": {
				"elementId": "discovery_service",
				"mode": "orbit",
				"fixedPoint": [
					0.5001,
					1
				]
			},
			"startArrowhead": null,
			"endArrowhead": "triangle",
			"elbowed": false,
			"customData": {
				"relId": "boundary_discovery"
			},
			"index": "b1J",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "e7pQChEt",
			"type": "arrow",
			"x": 2743.9167530900477,
			"y": 338.74957931317897,
			"width": 215.34081587724813,
			"height": 82.76442371246719,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2m",
			"roundness": {
				"type": 2
			},
			"seed": 1296035453,
			"version": 285,
			"versionNonce": 2134023325,
			"isDeleted": true,
			"boundElements": null,
			"updated": 1795749515761,
			"created": 1795749506735,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					-41.382211856233425,
					0
				],
				[
					137.17441570436267,
					16.09308238853521
				],
				[
					-33.71888606377843,
					13.027709975390508
				],
				[
					-78.16640017288546,
					-66.67134132393198
				],
				[
					-8.429756596080097,
					-58.24165488812298
				]
			],
			"startBinding": null,
			"endBinding": null,
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "f5HHGxOo",
			"type": "arrow",
			"x": 2646,
			"y": 1966.8155340346964,
			"width": 669.92080838927,
			"height": 307.8414156129172,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2p",
			"roundness": {
				"type": 2
			},
			"seed": 1786372147,
			"version": 556,
			"versionNonce": 1007170621,
			"isDeleted": true,
			"boundElements": null,
			"updated": 1795749571367,
			"created": 1795749558887,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					607.5012730380063,
					283.85841584725245
				],
				[
					669.92080838927,
					22.831586808337306
				],
				[
					617.4318130588917,
					-23.982999765664772
				]
			],
			"startBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					1,
					0.5001
				]
			},
			"endBinding": null,
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "cnUdxwtp",
			"type": "arrow",
			"x": 2646,
			"y": 1960.6334802409638,
			"width": 818,
			"height": 460.60486048192774,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2q",
			"roundness": {
				"type": 2
			},
			"seed": 1634680755,
			"version": 632,
			"versionNonce": 750873597,
			"isDeleted": true,
			"boundElements": null,
			"updated": 1795749586500,
			"created": 1795749573811,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					818,
					-460.60486048192774
				]
			],
			"startBinding": {
				"elementId": "partner_booking_relay_service",
				"mode": "orbit",
				"fixedPoint": [
					1,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					0,
					0.5001
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "v0p6txdl",
			"type": "arrow",
			"x": 2304,
			"y": 3510.012,
			"width": 583,
			"height": 0,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2u",
			"roundness": null,
			"seed": 1089898781,
			"version": 32,
			"versionNonce": 824105245,
			"isDeleted": true,
			"boundElements": null,
			"updated": 1795751318532,
			"created": 1795749642577,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					-583,
					0
				]
			],
			"startBinding": {
				"elementId": "outbox_relay",
				"mode": "orbit",
				"fixedPoint": [
					-0.01818181818181818,
					0.5001
				]
			},
			"endBinding": {
				"elementId": "pms_repository",
				"mode": "orbit",
				"fixedPoint": [
					1.0142857142857142,
					0.5001
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "WvL3cROP",
			"type": "arrow",
			"x": 1776.7845067812361,
			"y": 3773.9999999999995,
			"width": 208.9990326689765,
			"height": 42,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2v",
			"roundness": null,
			"seed": 197031581,
			"version": 60,
			"versionNonce": 959382813,
			"isDeleted": true,
			"boundElements": null,
			"updated": 1795749651883,
			"created": 1795749649892,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					42
				],
				[
					-208.9990326689765,
					42
				],
				[
					-208.9990326689765,
					0
				]
			],
			"startBinding": {
				"elementId": "pms_integration_service",
				"mode": "orbit",
				"fixedPoint": [
					0.5511058945391367,
					1.0017996400719855
				]
			},
			"endBinding": {
				"elementId": "pms_integration_service",
				"mode": "orbit",
				"fixedPoint": [
					0.4807358498694477,
					1.0017996400719855
				]
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
		},
		{
			"id": "XT0qtNHD",
			"type": "arrow",
			"x": 3330.2358342334564,
			"y": 1047.238577765445,
			"width": 39.80455829047514,
			"height": 103.49197910299472,
			"angle": 0,
			"strokeColor": "#1e1e1e",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 1,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"index": "b2z",
			"roundness": null,
			"seed": 609595421,
			"version": 36,
			"versionNonce": 1415507635,
			"isDeleted": true,
			"boundElements": null,
			"updated": 1795749711300,
			"created": 1795749708915,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-51.74598955149736
				],
				[
					-39.80455829047514,
					-51.74598955149736
				],
				[
					-39.80455829047514,
					-103.49197910299472
				]
			],
			"startBinding": null,
			"endBinding": null,
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": true,
			"fixedSegments": null,
			"startIsSpecial": null,
			"endIsSpecial": null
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
		"currentItemArrowType": "elbow",
		"currentItemFrameRole": null,
		"scrollX": 754.9018073560692,
		"scrollY": -243.08359630871075,
		"zoom": {
			"value": 0.229316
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