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

Two doors into the system: REST through the gateway, Kafka through the broker. v2.1, 2026-12-01, not yet reviewed; v0.1 approved (PQ-61).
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
Answers CP and provider
search ^693c8eee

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
[External System: Shared by both
squads]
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

Consumes,
publishes [Kafka] ^8e558533

Consumes,
publishes [Kafka] ^7fc3294f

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
Event has no REST route.
Account, Catalogue and Rating also
use Kafka; those links are in the
backend container diagram. ^51fe4ad8

Routes /search
[HTTPS] ^5ea4c4a1

%%
## Drawing
```json
{
	"type": "excalidraw",
	"version": 2,
	"source": "https://github.com/zsviczian/obsidian-excalidraw-plugin/releases/tag/2.29.4",
	"elements": [
		{
			"id": "aed51be6",
			"type": "text",
			"x": 0,
			"y": 0,
			"width": 946.2594604492188,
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
			"version": 4,
			"versionNonce": 1100200118,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "a0",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "1c9e9516",
			"type": "text",
			"x": 0,
			"y": 40,
			"width": 962.3030395507812,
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
			"versionNonce": 489280938,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
			"link": null,
			"locked": false,
			"text": "Two doors into the system: REST through the gateway, Kafka through the broker. v2.1, 2026-12-01, not yet reviewed; v0.1 approved (PQ-61).\nWorking view, not a submitted container diagram. Databases, other caches and external systems are in the backend container diagram (D08).",
			"originalText": "Two doors into the system: REST through the gateway, Kafka through the broker. v2.1, 2026-12-01, not yet reviewed; v0.1 approved (PQ-61).\nWorking view, not a submitted container diagram. Databases, other caches and external systems are in the backend container diagram (D08).",
			"rawText": "Two doors into the system: REST through the gateway, Kafka through the broker. v2.1, 2026-12-01, not yet reviewed; v0.1 approved (PQ-61).\nWorking view, not a submitted container diagram. Databases, other caches and external systems are in the backend container diagram (D08).",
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
			"versionNonce": 54997494,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
			"link": null,
			"locked": false,
			"index": "a2",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "218f4b43",
			"type": "text",
			"x": 14,
			"y": 1360.6,
			"width": 235.72775268554688,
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
			"versionNonce": 494243946,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"versionNonce": 1253671734,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
			"link": null,
			"locked": false,
			"index": "a4",
			"created": null,
			"hasTextLink": false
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
			"versionNonce": 2046554922,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_provider_web"
				}
			],
			"updated": 1796099551210,
			"link": null,
			"locked": false,
			"customData": {
				"legacyTextWrap": true
			},
			"index": "a5",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "6d4754a2",
			"type": "text",
			"x": 93.6000747680664,
			"y": 120.2,
			"width": 172.7998504638672,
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
			"versionNonce": 709864566,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"index": "a6",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 623377898,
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
			"updated": 1796099551210,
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
			"id": "de5ffac1",
			"type": "text",
			"x": 69.66410827636719,
			"y": 281.2,
			"width": 220.67178344726562,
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
			"versionNonce": 533638582,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "a8",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"version": 7,
			"versionNonce": 1678318454,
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
				},
				{
					"type": "arrow",
					"id": "r_gw_sea"
				}
			],
			"updated": 1796099741221,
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
			"id": "a9203a40",
			"type": "text",
			"x": 324.6082763671875,
			"y": 464.4,
			"width": 460.783447265625,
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
			"seed": 1010,
			"version": 4,
			"versionNonce": 677086966,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "aA",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 1111296874,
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
			"updated": 1796099551210,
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
			"id": "6f508c74",
			"type": "text",
			"x": 46.45604705810547,
			"y": 668,
			"width": 97.08790588378906,
			"height": 184,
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
			"versionNonce": 1417361462,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "aC",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 773590570,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
			"link": null,
			"locked": false,
			"index": "aD",
			"created": null,
			"hasTextLink": false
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
			"versionNonce": 1544733046,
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
			"updated": 1796099551210,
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
			"versionNonce": 881637610,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"endArrowhead": null,
			"index": "aF",
			"created": null,
			"hasTextLink": false,
			"polygon": false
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
			"versionNonce": 845619894,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"endArrowhead": null,
			"index": "aG",
			"created": null,
			"hasTextLink": false,
			"polygon": false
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
			"versionNonce": 1696205738,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
			"link": null,
			"locked": false,
			"index": "aH",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "f0f2c559",
			"type": "text",
			"x": 228.4440460205078,
			"y": 668,
			"width": 98.11190795898438,
			"height": 184,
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
			"versionNonce": 438131702,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "aI",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "account_service-back1",
			"type": "rectangle",
			"x": 432.03821656050957,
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
			"version": 11,
			"versionNonce": 943347702,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100068414,
			"link": null,
			"locked": false,
			"index": "aJ",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "account_service",
			"type": "rectangle",
			"x": 422.03821656050957,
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
			"version": 11,
			"versionNonce": 39315766,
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
			"updated": 1796100068414,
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
			"id": "976f9c8b",
			"type": "text",
			"x": 437.76626679244316,
			"y": 686.4,
			"width": 108.54389953613281,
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
			"version": 11,
			"versionNonce": 246849078,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100068414,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "aL",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 757290614,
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
			"updated": 1796099551210,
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
			"id": "acbfa7b3",
			"type": "text",
			"x": 620.0960540771484,
			"y": 686.4,
			"width": 103.80789184570312,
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
			"versionNonce": 708572138,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "aN",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 513611702,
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
			"updated": 1796099551210,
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
			"id": "d94f236d",
			"type": "text",
			"x": 778.4560394287109,
			"y": 704.8,
			"width": 111.08792114257812,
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
				"g-rating_service"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1025,
			"version": 4,
			"versionNonce": 1999234730,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "aP",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"version": 5,
			"versionNonce": 1628804278,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "r_book_kafka",
					"type": "arrow"
				}
			],
			"updated": 1796100040228,
			"link": null,
			"locked": false,
			"index": "aQ",
			"created": null,
			"hasTextLink": false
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
			"versionNonce": 1061912938,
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
			"updated": 1796099551210,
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
			"id": "b390f4f9",
			"type": "text",
			"x": 940.6880569458008,
			"y": 695.6,
			"width": 110.62388610839844,
			"height": 128.79999999999998,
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
			"versionNonce": 1312236086,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "aS",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "discovery_service-back1",
			"type": "rectangle",
			"x": 221.80163785259322,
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
			"version": 18,
			"versionNonce": 1623401002,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "r_sea_disc",
					"type": "arrow"
				}
			],
			"updated": 1796099970060,
			"link": null,
			"locked": false,
			"index": "aT",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "discovery_service",
			"type": "rectangle",
			"x": 211.80163785259322,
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
			"version": 17,
			"versionNonce": 794538,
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
			"updated": 1796099970061,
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
			"id": "d989b1be",
			"type": "text",
			"x": 429.0818044785698,
			"y": 976.4,
			"width": 325.4396667480469,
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
				"g-discovery_service"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1031,
			"version": 17,
			"versionNonce": 1771197866,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099970062,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "aV",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "search_service-back1",
			"type": "rectangle",
			"x": 607.916287534122,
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
			"version": 53,
			"versionNonce": 401953514,
			"isDeleted": false,
			"boundElements": [
				{
					"id": "r_gw_sea",
					"type": "arrow"
				}
			],
			"updated": 1796099980924,
			"link": null,
			"locked": false,
			"index": "aW",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "search_service",
			"type": "rectangle",
			"x": 597.916287534122,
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
			"version": 52,
			"versionNonce": 1147102634,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_sea_disc"
				},
				{
					"type": "arrow",
					"id": "r_sea_kafka"
				},
				{
					"type": "arrow",
					"id": "r_gw_sea"
				}
			],
			"updated": 1796099980924,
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
			"id": "693c8eee",
			"type": "text",
			"x": 611.7323504613681,
			"y": 1120.2,
			"width": 172.3678741455078,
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
			"version": 52,
			"versionNonce": 1334283754,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099980925,
			"link": null,
			"locked": false,
			"text": "Search Service x 2\n[Container: Spring Boot]\nAnswers CP and provider\nsearch",
			"originalText": "Search Service x 2\n[Container: Spring Boot]\nAnswers CP and provider\nsearch",
			"rawText": "Search Service x 2\n[Container: Spring Boot]\nAnswers CP and provider\nsearch",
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
			"id": "event_notification_service",
			"type": "rectangle",
			"x": 312.9390354868061,
			"y": 1112.862602365787,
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
			"version": 16,
			"versionNonce": 383196202,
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
			"updated": 1796099974821,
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
			"id": "2116c552",
			"type": "text",
			"x": 329.95513350926706,
			"y": 1128.2626023657872,
			"width": 185.96780395507812,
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
				"g-event_notification_service"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1036,
			"version": 16,
			"versionNonce": 614257770,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099974822,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "aa",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 1461411626,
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
			"updated": 1796099551210,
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
			"id": "04d82cf5",
			"type": "text",
			"x": 401.18414306640625,
			"y": 1277.4,
			"width": 307.6317138671875,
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
				"g-kafka_broker"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1038,
			"version": 4,
			"versionNonce": 1110245494,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "ac",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"version": 5,
			"versionNonce": 1602752938,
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
			"updated": 1796099653310,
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
			"id": "feaefbe7",
			"type": "text",
			"x": 925.4161376953125,
			"y": 110,
			"width": 219.167724609375,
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
				"g-customer_portal"
			],
			"frameId": null,
			"roundness": null,
			"seed": 1040,
			"version": 4,
			"versionNonce": 2028044726,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "ae",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 557391018,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "r_spms_kafka"
				}
			],
			"updated": 1796099551210,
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
			"id": "70f87ac1",
			"type": "text",
			"x": 186.6481475830078,
			"y": 1456.2,
			"width": 226.70370483398438,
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
			"versionNonce": 2146687734,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
			"link": null,
			"locked": false,
			"text": "Shared PMS\n[External System: Shared by both\nsquads]\nForwards partner bookings",
			"originalText": "Shared PMS\n[External System: Shared by both\nsquads]\nForwards partner bookings",
			"rawText": "Shared PMS\n[External System: Shared by both\nsquads]\nForwards partner bookings",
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
			"versionNonce": 235140970,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			},
			"index": "ah",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "065e1463",
			"type": "text",
			"x": 188,
			"y": 212,
			"width": 91.53590393066406,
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
			"versionNonce": 1038683190,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "ai",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 975534634,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			},
			"index": "aj",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "dcc67656",
			"type": "text",
			"x": 188,
			"y": 383,
			"width": 141.55186462402344,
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
			"versionNonce": 10884470,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "ak",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 1418241258,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			},
			"index": "al",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "e91a4ada",
			"type": "text",
			"x": 810.7681579589844,
			"y": 300,
			"width": 121.23184204101562,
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
			"versionNonce": 292550326,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "am",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 1991800746,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			},
			"index": "an",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "fd2d03a2",
			"type": "text",
			"x": 30.696060180664062,
			"y": 556,
			"width": 56.30393981933594,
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
			"seed": 1050,
			"version": 4,
			"versionNonce": 1223405558,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "ao",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_gw_rev",
			"type": "arrow",
			"x": 277.5,
			"y": 540,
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
			"seed": 1051,
			"version": 4,
			"versionNonce": 1356853866,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			},
			"index": "ap",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "41b32ef2",
			"type": "text",
			"x": 285.5,
			"y": 548,
			"width": 85.44497775076957,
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
			"seed": 1052,
			"version": 24,
			"versionNonce": 1429501110,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099895804,
			"link": null,
			"locked": false,
			"text": "Checks\nrevoked\ntokens,\nread only\n[RESP]",
			"originalText": "Checks revoked tokens,\nread only [RESP]",
			"rawText": "Checks revoked tokens,\nread only [RESP]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": false,
			"hasTextLink": false,
			"index": "aq",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_gw_acc",
			"type": "arrow",
			"x": 492.03821656050957,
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
			"version": 11,
			"versionNonce": 1831948918,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100068414,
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
			},
			"index": "ar",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "e2182ac4",
			"type": "text",
			"x": 388.88633057418144,
			"y": 557.8780709736125,
			"width": 95.15188598632812,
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
			"seed": 1054,
			"version": 24,
			"versionNonce": 1395817322,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099922157,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "as",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 1726078954,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			},
			"index": "at",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "2305e41d",
			"type": "text",
			"x": 533.4241333007812,
			"y": 549.1756141947225,
			"width": 130.57586669921875,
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
			"version": 12,
			"versionNonce": 869858166,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099924004,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "au",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_gw_disc",
			"type": "arrow",
			"x": 184.9802627718046,
			"y": 540,
			"width": 20.82,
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
			"version": 17,
			"versionNonce": 1098816106,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099970061,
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
					20.82,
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
			},
			"index": "av",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "45a5e476",
			"type": "text",
			"x": 191.9726287758461,
			"y": 892.3284546898469,
			"width": 124.43186950683594,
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
			"version": 15,
			"versionNonce": 67535018,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100561292,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "aw",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 1684434282,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			},
			"index": "ax",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "a671a907",
			"type": "text",
			"x": 718.6095045678067,
			"y": 570.3894449499544,
			"width": 108.52789306640625,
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
			"version": 22,
			"versionNonce": 1814182698,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099926187,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "ay",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 1221144618,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			},
			"index": "az",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "5f5c3588",
			"type": "text",
			"x": 863.3239215993142,
			"y": 561.488626023658,
			"width": 121.26388549804688,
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
			"seed": 1062,
			"version": 14,
			"versionNonce": 860641846,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099928220,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b00",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "e91da021",
			"type": "text",
			"x": 355.67183724872837,
			"y": 693.4504094631484,
			"width": 56.831939697265625,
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
			"seed": 1064,
			"version": 16,
			"versionNonce": 973252214,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100071880,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b02",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_acc_rev",
			"type": "arrow",
			"x": 416.0382165605095,
			"y": 760.0199999999999,
			"width": 65.03821656050945,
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
			"version": 19,
			"versionNonce": 596349878,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100068414,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					-65.03821656050945,
					0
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
			},
			"index": "b02V",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "r_acc_disc",
			"type": "arrow",
			"x": 492.03821656050957,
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
			"version": 37,
			"versionNonce": 1498523062,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100080188,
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
					0.37417916742211477,
					0.3741791674221176
				]
			},
			"index": "b03",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "f93a03bb",
			"type": "text",
			"x": 411.5061048346286,
			"y": 875.4504094631484,
			"width": 69.11991882324219,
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
			"version": 27,
			"versionNonce": 1806176182,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100080812,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b04",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"version": 41,
			"versionNonce": 1710809450,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100089292,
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
					0.609564210289462,
					0.3904357897105385
				]
			},
			"index": "b05",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "3743b677",
			"type": "text",
			"x": 589.4131458258113,
			"y": 870.9008189262966,
			"width": 69.11991882324219,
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
			"version": 28,
			"versionNonce": 654286134,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100567634,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b06",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "10e6bef5",
			"type": "text",
			"x": 752.3304906399062,
			"y": 867.4886260236578,
			"width": 69.11991882324219,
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
			"version": 18,
			"versionNonce": 1230388842,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100094613,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b08",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"version": 69,
			"versionNonce": 554173814,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100104091,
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
					0.814909356101962,
					0.18509064389804025
				]
			},
			"index": "b08V",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "r_pms_disc",
			"type": "arrow",
			"x": 116.67096186359879,
			"y": 866,
			"width": 89.13,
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
			"version": 17,
			"versionNonce": 1550914922,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099970062,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					151.33
				],
				[
					89.13,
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
			},
			"index": "b09",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "d17166f6",
			"type": "text",
			"x": 113.62953815553988,
			"y": 1024.3026287758457,
			"width": 69.11991882324219,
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
			"version": 21,
			"versionNonce": 1576867050,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100497466,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0A",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_book_disc",
			"type": "arrow",
			"x": 955.8016378525932,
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
			"seed": 1073,
			"version": 17,
			"versionNonce": 960419882,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099970062,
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
			},
			"index": "b0B",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "cf54ae76",
			"type": "text",
			"x": 872.3248893186404,
			"y": 869.7634212920838,
			"width": 69.11991882324219,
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
			"version": 31,
			"versionNonce": 421678186,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100571341,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0C",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_sea_disc",
			"type": "arrow",
			"x": 697.916287534122,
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
			"version": 115,
			"versionNonce": 1735706346,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100002037,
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
				"elementId": "discovery_service-back1",
				"mode": "inside",
				"fixedPoint": [
					0.6250634879281918,
					0.9926524112829839
				]
			},
			"index": "b0D",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "a7c80f33",
			"type": "text",
			"x": 710.5490747703221,
			"y": 1066.440105640236,
			"width": 125.8558349609375,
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
			"version": 47,
			"versionNonce": 613449130,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100609913,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0E",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_evt_disc",
			"type": "arrow",
			"x": 422.9390354868061,
			"y": 1106.862602365787,
			"width": 0,
			"height": 46.86,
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
			"version": 29,
			"versionNonce": 783681258,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099974821,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-46.86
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
					0.2763,
					1
				]
			},
			"index": "b0F",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "7a1a3535",
			"type": "text",
			"x": 435.9287316638939,
			"y": 1066.220052820118,
			"width": 125.8558349609375,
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
			"version": 31,
			"versionNonce": 2134302710,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100607730,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0G",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_pms_kafka",
			"type": "arrow",
			"x": 73.33,
			"y": 866,
			"width": 0,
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
			"versionNonce": 153915626,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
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
			},
			"index": "b0H",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "fe12130e",
			"type": "text",
			"x": 82.35737122415391,
			"y": 1135.8905151033841,
			"width": 74.99437847043663,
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
			"seed": 1080,
			"version": 109,
			"versionNonce": 486619766,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100527971,
			"link": null,
			"locked": false,
			"text": "Consumes\nand\npublishes\n[Kafka]",
			"originalText": "Consumes and\npublishes\n[Kafka]",
			"rawText": "Consumes and\npublishes\n[Kafka]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": false,
			"hasTextLink": false,
			"index": "b0I",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_book_kafka",
			"type": "arrow",
			"x": 1006.0898718506527,
			"y": 876,
			"width": 0,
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
			"version": 65,
			"versionNonce": 1719496566,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100048116,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					388
				]
			],
			"lastCommittedPoint": null,
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false,
			"startBinding": {
				"elementId": "booking_service-back1",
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
					0.9310177026032601,
					0.06898229739673688
				]
			},
			"index": "b0J",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "1e1d9073",
			"type": "text",
			"x": 1000.7340459366523,
			"y": 908.2710706655328,
			"width": 85.04868167669377,
			"height": 77.32304027612528,
			"angle": 0,
			"strokeColor": "#1a1a1a",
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
			"version": 559,
			"versionNonce": 1913050678,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100546082,
			"locked": false,
			"text": "One group\nconsumes,\npublishes\n[Kafka]",
			"originalText": "One group\nconsumes,\npublishes [Kafka]",
			"rawText": "One group\nconsumes,\npublishes [Kafka]",
			"fontSize": 16.809356581766366,
			"fontFamily": 7,
			"textAlign": "right",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": false,
			"hasTextLink": false,
			"index": "b0K",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null,
			"link": null
		},
		{
			"id": "r_sea_kafka",
			"type": "arrow",
			"x": 697.916287534122,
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
			"version": 79,
			"versionNonce": 329716010,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099990180,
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
					0.525,
					1
				]
			},
			"endBinding": {
				"elementId": "kafka_broker",
				"mode": "orbit",
				"fixedPoint": [
					0.6416632944733346,
					0.3583367055266665
				]
			},
			"index": "b0L",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "8e558533",
			"type": "text",
			"x": 280.60383682320395,
			"y": 1215.1756141947221,
			"width": 120.86386108398438,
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
			"seed": 1084,
			"version": 98,
			"versionNonce": 2093706678,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099994767,
			"link": null,
			"locked": false,
			"text": "Consumes,\npublishes [Kafka]",
			"originalText": "Consumes,\npublishes [Kafka]",
			"rawText": "Consumes,\npublishes [Kafka]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "right",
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
			"id": "r_evt_kafka",
			"type": "arrow",
			"x": 422.9390354868061,
			"y": 1204.862602365787,
			"width": 0,
			"height": 59.14,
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
			"version": 40,
			"versionNonce": 1907174122,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099985492,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					59.14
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
					0.3771165466882219,
					0.37711654668822314
				]
			},
			"index": "b0N",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "7fc3294f",
			"type": "text",
			"x": 723.2502274795269,
			"y": 1220.8626023657869,
			"width": 120.86386108398438,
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
			"seed": 1086,
			"version": 172,
			"versionNonce": 20063286,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099993005,
			"link": null,
			"locked": false,
			"text": "Consumes,\npublishes [Kafka]",
			"originalText": "Consumes,\npublishes [Kafka]",
			"rawText": "Consumes,\npublishes [Kafka]",
			"fontSize": 16,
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
			"id": "r_cp_kafka",
			"type": "arrow",
			"x": 1145.9235668789809,
			"y": 214,
			"width": 59.92356687898084,
			"height": 1091,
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
			"version": 16,
			"versionNonce": 812809194,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099775085,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					1091
				],
				[
					-59.92356687898084,
					1091
				]
			],
			"lastCommittedPoint": null,
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false,
			"startBinding": {
				"mode": "orbit",
				"elementId": "customer_portal",
				"fixedPoint": [
					0.910828025477706,
					0.9108280254777068
				]
			},
			"endBinding": {
				"mode": "orbit",
				"elementId": "kafka_broker",
				"fixedPoint": [
					1,
					0.5001
				]
			},
			"index": "b0P",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "0c9ce8c6",
			"type": "text",
			"x": 1002.1274933611078,
			"y": 271.33575978161963,
			"width": 132.38388061523438,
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
			"seed": 1088,
			"version": 24,
			"versionNonce": 1388206454,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099849057,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0Q",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 887275178,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			},
			"index": "b0R",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "542d0665",
			"type": "text",
			"x": 308,
			"y": 1392,
			"width": 165.19984436035156,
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
			"versionNonce": 246241526,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0S",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 2709866,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
			"link": null,
			"locked": false,
			"index": "b0T",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "787f6df4",
			"type": "text",
			"x": 494,
			"y": 1455,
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
			"seed": 1094,
			"version": 4,
			"versionNonce": 1958922806,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"index": "b0U",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 1162779690,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
			"link": null,
			"locked": false,
			"index": "b0V",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "a9ef99c7",
			"type": "text",
			"x": 550,
			"y": 1482,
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
			"seed": 1096,
			"version": 4,
			"versionNonce": 1905791862,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"index": "b0W",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 574457578,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
			"link": null,
			"locked": false,
			"index": "b0X",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "11b876c5",
			"type": "text",
			"x": 550,
			"y": 1506,
			"width": 251.6317138671875,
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
			"versionNonce": 1332884662,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0Y",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 1065425322,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
			"link": null,
			"locked": false,
			"index": "b0Z",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "46d6e197",
			"type": "text",
			"x": 550,
			"y": 1530,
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
			"seed": 1100,
			"version": 4,
			"versionNonce": 1207315958,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0a",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 2084852842,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
			"link": null,
			"locked": false,
			"index": "b0b",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "e2f91943",
			"type": "text",
			"x": 550,
			"y": 1554,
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
			"seed": 1102,
			"version": 4,
			"versionNonce": 405339958,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0c",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 441595690,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"index": "b0d",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "4bd61fdf",
			"type": "text",
			"x": 896,
			"y": 1482,
			"width": 129.40785217285156,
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
			"versionNonce": 342861942,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0e",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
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
			"versionNonce": 1779810794,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"index": "b0f",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "f91574f7",
			"type": "text",
			"x": 896,
			"y": 1506,
			"width": 102.81588745117188,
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
			"versionNonce": 1016015286,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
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
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0g",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "51fe4ad8",
			"type": "text",
			"x": 840,
			"y": 1536,
			"width": 311.75970458984375,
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
			"seed": 1107,
			"version": 4,
			"versionNonce": 1989801130,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796099551210,
			"link": null,
			"locked": false,
			"text": "Stacked boxes = number of running instances.\nArrow points from caller to callee.\nEvent has no REST route.\nAccount, Catalogue and Rating also\nuse Kafka; those links are in the\nbackend container diagram.",
			"originalText": "Stacked boxes = number of running instances.\nArrow points from caller to callee.\nEvent has no REST route.\nAccount, Catalogue and Rating also\nuse Kafka; those links are in the\nbackend container diagram.",
			"rawText": "Stacked boxes = number of running instances.\nArrow points from caller to callee.\nEvent has no REST route.\nAccount, Catalogue and Rating also\nuse Kafka; those links are in the\nbackend container diagram.",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0h",
			"created": null,
			"labelPosition": null,
			"baseFontSize": null
		},
		{
			"id": "r_gw_sea",
			"type": "arrow",
			"x": 1086,
			"y": 492,
			"width": 300.88,
			"height": 670,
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
			"seed": 119928439,
			"version": 177,
			"versionNonce": 1840018858,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100025732,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					28.8,
					0
				],
				[
					28.8,
					670
				],
				[
					-272.08,
					670
				]
			],
			"lastCommittedPoint": null,
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false,
			"startBinding": {
				"mode": "orbit",
				"elementId": "api_gateway",
				"fixedPoint": [
					1,
					0.5001
				]
			},
			"endBinding": {
				"mode": "orbit",
				"elementId": "search_service-back1",
				"fixedPoint": [
					1,
					0.5001
				]
			},
			"index": "b0i",
			"created": null,
			"hasTextLink": false
		},
		{
			"id": "5ea4c4a1",
			"type": "text",
			"x": 853.7647954828932,
			"y": 1121.3094848966157,
			"width": 103.77589416503906,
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
			"seed": 55989779,
			"version": 116,
			"versionNonce": 107781354,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1796100549883,
			"link": null,
			"locked": false,
			"text": "Routes /search\n[HTTPS]",
			"originalText": "Routes /search\n[HTTPS]",
			"rawText": "Routes /search\n[HTTPS]",
			"fontSize": 16,
			"fontFamily": 7,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.15,
			"autoResize": true,
			"hasTextLink": false,
			"index": "b0j",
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
		"scrollX": 66.87052513658989,
		"scrollY": 17.40881230600155,
		"zoom": {
			"value": 0.973358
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