---
excalidraw-plugin: parsed
excalidraw-autoexport: png
id: HO-M2-29
tags: [excalidraw, handoffs, milestone-2, code-review, qna, pps]
aliases: ["qa-02-3-refund-states"]
---

# ✏️ Khoản hoàn tiền đi qua những trạng thái nào (QA-02)

> [!abstract] TL;DR
> Key sai làm khoản hoàn quay vòng ở UNKNOWN tới khi có người sửa key. Đây là sơ đồ minh họa cho hỏi đáp, không phải sơ đồ C4 chính thức.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-wrong-paypal-key|QA-02]]

## 🔗 Liên kết kiến thức

- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-wrong-paypal-key|QA-02]]

%%
# Excalidraw Data

## Text Elements
Khoản hoàn tiền đi qua những trạng thái nào ^9f60aa27

Cột status của bảng payment_operation | QA-02 | HO-M2-29 | 2026-12-27 ^449bd439

Hủy đơn ^1c229d9e

đã trả tiền ^397bd309

REQUESTED ^9e8ebf00

việc mới ^e8feb20d

FAILED ^8ea4f220

hoàn thất bại ^32614fd3

SUCCEEDED ^3c997a06

đã hoàn tiền ^0594e166

UNKNOWN ^a106dd16

chưa rõ kết quả ^291106be

PayPal hoàn xong ^add21bd2

PayPal nói không với khoản này ^d9b51f9b

mất mạng, hoặc key sai ^9684278d

key đã sửa, hoặc có mạng lại ^55b54f19

mỗi phút thử lại,
key vẫn sai ^0ac36842

Mất mạng thì chờ một lát là xong. Key sai thì quay vòng mãi, cho tới khi có người sửa. ^7997c97d

## Drawing
```json
{
	"type": "excalidraw",
	"version": 2,
	"source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
	"elements": [
		{
			"id": "9f60aa27",
			"type": "text",
			"x": 40,
			"y": 20,
			"width": 648.4399999999999,
			"height": 32.5,
			"angle": 0,
			"strokeColor": "#0B1220",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 167119522,
			"version": 1,
			"versionNonce": 167119523,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Khoản hoàn tiền đi qua những trạng thái nào",
			"rawText": "Khoản hoàn tiền đi qua những trạng thái nào",
			"originalText": "Khoản hoàn tiền đi qua những trạng thái nào",
			"fontSize": 26,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "449bd439",
			"type": "text",
			"x": 40,
			"y": 60,
			"width": 560.28,
			"height": 17.5,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 71941443,
			"version": 1,
			"versionNonce": 71941444,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Cột status của bảng payment_operation | QA-02 | HO-M2-29 | 2026-12-27",
			"rawText": "Cột status của bảng payment_operation | QA-02 | HO-M2-29 | 2026-12-27",
			"originalText": "Cột status của bảng payment_operation | QA-02 | HO-M2-29 | 2026-12-27",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "6c282cc3",
			"type": "rectangle",
			"x": 60,
			"y": 270,
			"width": 180,
			"height": 80,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "#EEF1F5",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"df034a28"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 113410764,
			"version": 1,
			"versionNonce": 113410765,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "1673739b"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "1c229d9e",
			"type": "text",
			"x": 68,
			"y": 288.125,
			"width": 164,
			"height": 21.25,
			"angle": 0,
			"strokeColor": "#0B1220",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"df034a28"
			],
			"frameId": null,
			"roundness": null,
			"seed": 29501913,
			"version": 1,
			"versionNonce": 29501914,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Hủy đơn",
			"rawText": "Hủy đơn",
			"originalText": "Hủy đơn",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "397bd309",
			"type": "text",
			"x": 68,
			"y": 314.375,
			"width": 164,
			"height": 17.5,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"df034a28"
			],
			"frameId": null,
			"roundness": null,
			"seed": 60276016,
			"version": 1,
			"versionNonce": 60276017,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "đã trả tiền",
			"rawText": "đã trả tiền",
			"originalText": "đã trả tiền",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "e9c7c0ea",
			"type": "rectangle",
			"x": 330,
			"y": 270,
			"width": 230,
			"height": 80,
			"angle": 0,
			"strokeColor": "#1F618D",
			"backgroundColor": "#DCEBFA",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"d29d1b90"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 245136398,
			"version": 1,
			"versionNonce": 245136399,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "1673739b"
				},
				{
					"type": "arrow",
					"id": "a164be0b"
				},
				{
					"type": "arrow",
					"id": "c067aac5"
				},
				{
					"type": "arrow",
					"id": "983fd105"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "9e8ebf00",
			"type": "text",
			"x": 338,
			"y": 288.125,
			"width": 214,
			"height": 21.25,
			"angle": 0,
			"strokeColor": "#0B1220",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"d29d1b90"
			],
			"frameId": null,
			"roundness": null,
			"seed": 166259696,
			"version": 1,
			"versionNonce": 166259697,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "REQUESTED",
			"rawText": "REQUESTED",
			"originalText": "REQUESTED",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "e8feb20d",
			"type": "text",
			"x": 338,
			"y": 314.375,
			"width": 214,
			"height": 17.5,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"d29d1b90"
			],
			"frameId": null,
			"roundness": null,
			"seed": 244312864,
			"version": 1,
			"versionNonce": 244312865,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "việc mới",
			"rawText": "việc mới",
			"originalText": "việc mới",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "b4b2a99d",
			"type": "rectangle",
			"x": 940,
			"y": 130,
			"width": 270,
			"height": 80,
			"angle": 0,
			"strokeColor": "#B3261E",
			"backgroundColor": "#FBE3E1",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"f06ba04b"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 189475481,
			"version": 1,
			"versionNonce": 189475482,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "c067aac5"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "8ea4f220",
			"type": "text",
			"x": 948,
			"y": 148.125,
			"width": 254,
			"height": 21.25,
			"angle": 0,
			"strokeColor": "#0B1220",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"f06ba04b"
			],
			"frameId": null,
			"roundness": null,
			"seed": 149573410,
			"version": 1,
			"versionNonce": 149573411,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "FAILED",
			"rawText": "FAILED",
			"originalText": "FAILED",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "32614fd3",
			"type": "text",
			"x": 948,
			"y": 174.375,
			"width": 254,
			"height": 17.5,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"f06ba04b"
			],
			"frameId": null,
			"roundness": null,
			"seed": 52827389,
			"version": 1,
			"versionNonce": 52827390,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "hoàn thất bại",
			"rawText": "hoàn thất bại",
			"originalText": "hoàn thất bại",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "10e6176c",
			"type": "rectangle",
			"x": 940,
			"y": 270,
			"width": 270,
			"height": 80,
			"angle": 0,
			"strokeColor": "#1E7B45",
			"backgroundColor": "#E3F4E8",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"7a331a05"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 17719670,
			"version": 1,
			"versionNonce": 17719671,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "a164be0b"
				},
				{
					"type": "arrow",
					"id": "f69e99ce"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "3c997a06",
			"type": "text",
			"x": 948,
			"y": 288.125,
			"width": 254,
			"height": 21.25,
			"angle": 0,
			"strokeColor": "#0B1220",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"7a331a05"
			],
			"frameId": null,
			"roundness": null,
			"seed": 63543200,
			"version": 1,
			"versionNonce": 63543201,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "SUCCEEDED",
			"rawText": "SUCCEEDED",
			"originalText": "SUCCEEDED",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "0594e166",
			"type": "text",
			"x": 948,
			"y": 314.375,
			"width": 254,
			"height": 17.5,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"7a331a05"
			],
			"frameId": null,
			"roundness": null,
			"seed": 5852694,
			"version": 1,
			"versionNonce": 5852695,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "đã hoàn tiền",
			"rawText": "đã hoàn tiền",
			"originalText": "đã hoàn tiền",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "c3706006",
			"type": "rectangle",
			"x": 940,
			"y": 440,
			"width": 270,
			"height": 80,
			"angle": 0,
			"strokeColor": "#B9770E",
			"backgroundColor": "#FDEBD0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"d422cbd9"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 204932608,
			"version": 1,
			"versionNonce": 204932609,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "983fd105"
				},
				{
					"type": "arrow",
					"id": "f69e99ce"
				},
				{
					"type": "arrow",
					"id": "81e79a7c"
				},
				{
					"type": "arrow",
					"id": "81e79a7c"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "a106dd16",
			"type": "text",
			"x": 948,
			"y": 458.125,
			"width": 254,
			"height": 21.25,
			"angle": 0,
			"strokeColor": "#0B1220",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"d422cbd9"
			],
			"frameId": null,
			"roundness": null,
			"seed": 168848849,
			"version": 1,
			"versionNonce": 168848850,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "UNKNOWN",
			"rawText": "UNKNOWN",
			"originalText": "UNKNOWN",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "291106be",
			"type": "text",
			"x": 948,
			"y": 484.375,
			"width": 254,
			"height": 17.5,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"d422cbd9"
			],
			"frameId": null,
			"roundness": null,
			"seed": 43061355,
			"version": 1,
			"versionNonce": 43061356,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "chưa rõ kết quả",
			"rawText": "chưa rõ kết quả",
			"originalText": "chưa rõ kết quả",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "1673739b",
			"type": "arrow",
			"x": 245,
			"y": 310.0,
			"width": 80,
			"height": 0.0,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 23541561,
			"version": 1,
			"versionNonce": 23541562,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0.0
				],
				[
					80,
					0.0
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "6c282cc3",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "e9c7c0ea",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "a164be0b",
			"type": "arrow",
			"x": 565,
			"y": 310.0,
			"width": 370,
			"height": 0.0,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 169233376,
			"version": 1,
			"versionNonce": 169233377,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0.0
				],
				[
					370,
					0.0
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "e9c7c0ea",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "10e6176c",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "add21bd2",
			"type": "text",
			"x": 600,
			"y": 284,
			"width": 139.2,
			"height": 18.75,
			"angle": 0,
			"strokeColor": "#0B1220",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 182264253,
			"version": 1,
			"versionNonce": 182264254,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "PayPal hoàn xong",
			"rawText": "PayPal hoàn xong",
			"originalText": "PayPal hoàn xong",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "c067aac5",
			"type": "arrow",
			"x": 445,
			"y": 265,
			"width": 490,
			"height": 95,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 201751212,
			"version": 1,
			"versionNonce": 201751213,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-95
				],
				[
					490,
					-95
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "e9c7c0ea",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "b4b2a99d",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "d9b51f9b",
			"type": "text",
			"x": 600,
			"y": 144,
			"width": 261.0,
			"height": 18.75,
			"angle": 0,
			"strokeColor": "#0B1220",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 228282873,
			"version": 1,
			"versionNonce": 228282874,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "PayPal nói không với khoản này",
			"rawText": "PayPal nói không với khoản này",
			"originalText": "PayPal nói không với khoản này",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "983fd105",
			"type": "arrow",
			"x": 445,
			"y": 355,
			"width": 490,
			"height": 125,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 159644944,
			"version": 1,
			"versionNonce": 159644945,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					125
				],
				[
					490,
					125
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "e9c7c0ea",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "c3706006",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "9684278d",
			"type": "text",
			"x": 600,
			"y": 454,
			"width": 191.4,
			"height": 18.75,
			"angle": 0,
			"strokeColor": "#0B1220",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 157827704,
			"version": 1,
			"versionNonce": 157827705,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "mất mạng, hoặc key sai",
			"rawText": "mất mạng, hoặc key sai",
			"originalText": "mất mạng, hoặc key sai",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "f69e99ce",
			"type": "arrow",
			"x": 1075,
			"y": 435,
			"width": 0,
			"height": 80,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 258599324,
			"version": 1,
			"versionNonce": 258599325,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					0,
					-80
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "c3706006",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "10e6176c",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "55b54f19",
			"type": "text",
			"x": 1090,
			"y": 384,
			"width": 243.59999999999997,
			"height": 18.75,
			"angle": 0,
			"strokeColor": "#1E7B45",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 89871601,
			"version": 1,
			"versionNonce": 89871602,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "key đã sửa, hoặc có mạng lại",
			"rawText": "key đã sửa, hoặc có mạng lại",
			"originalText": "key đã sửa, hoặc có mạng lại",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "81e79a7c",
			"type": "arrow",
			"x": 1215,
			"y": 480,
			"width": 215,
			"height": 90,
			"angle": 0,
			"strokeColor": "#B3261E",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 136214951,
			"version": 1,
			"versionNonce": 136214952,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"points": [
				[
					0,
					0
				],
				[
					75,
					0
				],
				[
					75,
					90
				],
				[
					-140,
					90
				],
				[
					-140,
					45
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "c3706006",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "c3706006",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "0ac36842",
			"type": "text",
			"x": 1306,
			"y": 506,
			"width": 147.89999999999998,
			"height": 37.5,
			"angle": 0,
			"strokeColor": "#B3261E",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 11286148,
			"version": 1,
			"versionNonce": 11286149,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "mỗi phút thử lại,\nkey vẫn sai",
			"rawText": "mỗi phút thử lại,\nkey vẫn sai",
			"originalText": "mỗi phút thử lại,\nkey vẫn sai",
			"fontSize": 15,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "7997c97d",
			"type": "text",
			"x": 60,
			"y": 610,
			"width": 847.9599999999999,
			"height": 21.25,
			"angle": 0,
			"strokeColor": "#0B1220",
			"backgroundColor": "transparent",
			"fillStyle": "solid",
			"strokeWidth": 1,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [],
			"frameId": null,
			"roundness": null,
			"seed": 127499415,
			"version": 1,
			"versionNonce": 127499416,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Mất mạng thì chờ một lát là xong. Key sai thì quay vòng mãi, cho tới khi có người sửa.",
			"rawText": "Mất mạng thì chờ một lát là xong. Key sai thì quay vòng mãi, cho tới khi có người sửa.",
			"originalText": "Mất mạng thì chờ một lát là xong. Key sai thì quay vòng mãi, cho tới khi có người sửa.",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		}
	],
	"appState": {
		"theme": "light",
		"viewBackgroundColor": "#ffffff",
		"gridSize": null
	},
	"files": {}
}
```
%%
