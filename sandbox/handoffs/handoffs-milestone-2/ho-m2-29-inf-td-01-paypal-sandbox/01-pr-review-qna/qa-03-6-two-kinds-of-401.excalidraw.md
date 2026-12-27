---
excalidraw-plugin: parsed
excalidraw-autoexport: png
id: HO-M2-29
tags: [excalidraw, handoffs, milestone-2, code-review, qna, pps]
aliases: ["qa-03-6-two-kinds-of-401"]
---

# ✏️ Cùng là 401 nhưng hai chuyện khác nhau (QA-03)

> [!abstract] TL;DR
> 401 lúc hoàn tiền là vé hỏng và tự khỏi. 401 lúc đăng nhập là key sai và phải có người sửa. Đây là sơ đồ minh họa cho hỏi đáp, không phải sơ đồ C4 chính thức.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-paypal-login-flow|QA-03]]

## 🔗 Liên kết kiến thức

- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-paypal-login-flow|QA-03]]

%%
# Excalidraw Data

## Text Elements
Cùng là 401 nhưng hai chuyện khác nhau ^1dce4f7a

Vé hỏng thì tự khỏi, key sai thì không | QA-03 | HO-M2-29 | 2026-12-27 ^9917221b

401 khi hoàn tiền: vé hỏng ^f05a146b

Đưa vé, xin hoàn tiền ^f1e90fdc

HttpPayPalClient dòng 46 ^c8bdc9e0

PayPal: 401, vé này không dùng được ^259b13b0

ví dụ vé bị thu hồi ^8d6551f1

Dòng 59: token = null ^0866d936

bỏ vé cũ đi ^a35a1a8d

Lần thử sau: đưa key, xin vé mới ^df8bcf5c

key vẫn đúng nên được phát vé ^46658e27

Tự khỏi, không cần ai làm gì ^079c2594

401 khi đăng nhập: key sai ^03fddefb

Đưa key, xin vé ^388aad2c

HttpPayPalClient dòng 80 ^368439ef

PayPal: 401, invalid_client ^a742415e

không nhận ra key này ^29db723c

Không có dòng code nào xử lý riêng ^a7507ea4

lỗi đi thẳng ra ngoài ^a641937f

Lần thử sau: vẫn đưa key sai đó ^c10c9dab

lại 401 ^f50d2473

Lặp mãi, phải có người sửa key ^6ff87794

## Drawing
```json
{
	"type": "excalidraw",
	"version": 2,
	"source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
	"elements": [
		{
			"id": "1dce4f7a",
			"type": "text",
			"x": 40,
			"y": 20,
			"width": 573.04,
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
			"seed": 31253751,
			"version": 1,
			"versionNonce": 31253752,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Cùng là 401 nhưng hai chuyện khác nhau",
			"rawText": "Cùng là 401 nhưng hai chuyện khác nhau",
			"originalText": "Cùng là 401 nhưng hai chuyện khác nhau",
			"fontSize": 26,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "9917221b",
			"type": "text",
			"x": 40,
			"y": 60,
			"width": 568.3999999999999,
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
			"seed": 160526881,
			"version": 1,
			"versionNonce": 160526882,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Vé hỏng thì tự khỏi, key sai thì không | QA-03 | HO-M2-29 | 2026-12-27",
			"rawText": "Vé hỏng thì tự khỏi, key sai thì không | QA-03 | HO-M2-29 | 2026-12-27",
			"originalText": "Vé hỏng thì tự khỏi, key sai thì không | QA-03 | HO-M2-29 | 2026-12-27",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "8ee63730",
			"type": "rectangle",
			"x": 40,
			"y": 100,
			"width": 640,
			"height": 560,
			"angle": 0,
			"strokeColor": "#AEB8C7",
			"backgroundColor": "#F8FAFC",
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
			"seed": 149840755,
			"version": 1,
			"versionNonce": 149840756,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "f05a146b",
			"type": "text",
			"x": 60,
			"y": 114,
			"width": 271.43999999999994,
			"height": 22.5,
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
			"seed": 252027206,
			"version": 1,
			"versionNonce": 252027207,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "401 khi hoàn tiền: vé hỏng",
			"rawText": "401 khi hoàn tiền: vé hỏng",
			"originalText": "401 khi hoàn tiền: vé hỏng",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "b5ed67cd",
			"type": "rectangle",
			"x": 100,
			"y": 156,
			"width": 520,
			"height": 84,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "#EEF1F5",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"cbc88407"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 190764668,
			"version": 1,
			"versionNonce": 190764669,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "ad62e499"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "f1e90fdc",
			"type": "text",
			"x": 108,
			"y": 176.125,
			"width": 504,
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
				"cbc88407"
			],
			"frameId": null,
			"roundness": null,
			"seed": 253661437,
			"version": 1,
			"versionNonce": 253661438,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Đưa vé, xin hoàn tiền",
			"rawText": "Đưa vé, xin hoàn tiền",
			"originalText": "Đưa vé, xin hoàn tiền",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "c8bdc9e0",
			"type": "text",
			"x": 108,
			"y": 202.375,
			"width": 504,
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
				"cbc88407"
			],
			"frameId": null,
			"roundness": null,
			"seed": 210492574,
			"version": 1,
			"versionNonce": 210492575,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "HttpPayPalClient dòng 46",
			"rawText": "HttpPayPalClient dòng 46",
			"originalText": "HttpPayPalClient dòng 46",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "0efb30a5",
			"type": "rectangle",
			"x": 100,
			"y": 274,
			"width": 520,
			"height": 84,
			"angle": 0,
			"strokeColor": "#B9770E",
			"backgroundColor": "#FDEBD0",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"4838d054"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 15708938,
			"version": 1,
			"versionNonce": 15708939,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "ad62e499"
				},
				{
					"type": "arrow",
					"id": "da3c99db"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "259b13b0",
			"type": "text",
			"x": 108,
			"y": 294.125,
			"width": 504,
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
				"4838d054"
			],
			"frameId": null,
			"roundness": null,
			"seed": 39432507,
			"version": 1,
			"versionNonce": 39432508,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "PayPal: 401, vé này không dùng được",
			"rawText": "PayPal: 401, vé này không dùng được",
			"originalText": "PayPal: 401, vé này không dùng được",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "8d6551f1",
			"type": "text",
			"x": 108,
			"y": 320.375,
			"width": 504,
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
				"4838d054"
			],
			"frameId": null,
			"roundness": null,
			"seed": 148264223,
			"version": 1,
			"versionNonce": 148264224,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "ví dụ vé bị thu hồi",
			"rawText": "ví dụ vé bị thu hồi",
			"originalText": "ví dụ vé bị thu hồi",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "ad62e499",
			"type": "arrow",
			"x": 360.0,
			"y": 245,
			"width": 0.0,
			"height": 24,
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
			"seed": 181808713,
			"version": 1,
			"versionNonce": 181808714,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"points": [
				[
					0.0,
					0
				],
				[
					0.0,
					24
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "b5ed67cd",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "0efb30a5",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "5e9f77c8",
			"type": "rectangle",
			"x": 100,
			"y": 392,
			"width": 520,
			"height": 84,
			"angle": 0,
			"strokeColor": "#1F618D",
			"backgroundColor": "#DCEBFA",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"174c0e6f"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 99219324,
			"version": 1,
			"versionNonce": 99219325,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "da3c99db"
				},
				{
					"type": "arrow",
					"id": "b48c3f17"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "0866d936",
			"type": "text",
			"x": 108,
			"y": 412.125,
			"width": 504,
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
				"174c0e6f"
			],
			"frameId": null,
			"roundness": null,
			"seed": 8809875,
			"version": 1,
			"versionNonce": 8809876,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Dòng 59: token = null",
			"rawText": "Dòng 59: token = null",
			"originalText": "Dòng 59: token = null",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "a35a1a8d",
			"type": "text",
			"x": 108,
			"y": 438.375,
			"width": 504,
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
				"174c0e6f"
			],
			"frameId": null,
			"roundness": null,
			"seed": 171286952,
			"version": 1,
			"versionNonce": 171286953,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "bỏ vé cũ đi",
			"rawText": "bỏ vé cũ đi",
			"originalText": "bỏ vé cũ đi",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "da3c99db",
			"type": "arrow",
			"x": 360.0,
			"y": 363,
			"width": 0.0,
			"height": 24,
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
			"seed": 228837789,
			"version": 1,
			"versionNonce": 228837790,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"points": [
				[
					0.0,
					0
				],
				[
					0.0,
					24
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "0efb30a5",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "5e9f77c8",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "134d2ce5",
			"type": "rectangle",
			"x": 100,
			"y": 510,
			"width": 520,
			"height": 84,
			"angle": 0,
			"strokeColor": "#1E7B45",
			"backgroundColor": "#E3F4E8",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"0b637fb6"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 20239054,
			"version": 1,
			"versionNonce": 20239055,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "b48c3f17"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "df8bcf5c",
			"type": "text",
			"x": 108,
			"y": 530.125,
			"width": 504,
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
				"0b637fb6"
			],
			"frameId": null,
			"roundness": null,
			"seed": 234405109,
			"version": 1,
			"versionNonce": 234405110,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Lần thử sau: đưa key, xin vé mới",
			"rawText": "Lần thử sau: đưa key, xin vé mới",
			"originalText": "Lần thử sau: đưa key, xin vé mới",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "46658e27",
			"type": "text",
			"x": 108,
			"y": 556.375,
			"width": 504,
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
				"0b637fb6"
			],
			"frameId": null,
			"roundness": null,
			"seed": 73816290,
			"version": 1,
			"versionNonce": 73816291,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "key vẫn đúng nên được phát vé",
			"rawText": "key vẫn đúng nên được phát vé",
			"originalText": "key vẫn đúng nên được phát vé",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "b48c3f17",
			"type": "arrow",
			"x": 360.0,
			"y": 481,
			"width": 0.0,
			"height": 24,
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
			"seed": 189318129,
			"version": 1,
			"versionNonce": 189318130,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"points": [
				[
					0.0,
					0
				],
				[
					0.0,
					24
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "5e9f77c8",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "134d2ce5",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "079c2594",
			"type": "text",
			"x": 100,
			"y": 612,
			"width": 292.32,
			"height": 22.5,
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
			"seed": 7979609,
			"version": 1,
			"versionNonce": 7979610,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Tự khỏi, không cần ai làm gì",
			"rawText": "Tự khỏi, không cần ai làm gì",
			"originalText": "Tự khỏi, không cần ai làm gì",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "3582011d",
			"type": "rectangle",
			"x": 710,
			"y": 100,
			"width": 640,
			"height": 560,
			"angle": 0,
			"strokeColor": "#AEB8C7",
			"backgroundColor": "#F8FAFC",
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
			"seed": 56107025,
			"version": 1,
			"versionNonce": 56107026,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "03fddefb",
			"type": "text",
			"x": 730,
			"y": 114,
			"width": 271.43999999999994,
			"height": 22.5,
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
			"seed": 4185583,
			"version": 1,
			"versionNonce": 4185584,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "401 khi đăng nhập: key sai",
			"rawText": "401 khi đăng nhập: key sai",
			"originalText": "401 khi đăng nhập: key sai",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "59a5d5c5",
			"type": "rectangle",
			"x": 770,
			"y": 156,
			"width": 520,
			"height": 84,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "#EEF1F5",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"619622c4"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 94002524,
			"version": 1,
			"versionNonce": 94002525,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "e096c0f7"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "388aad2c",
			"type": "text",
			"x": 778,
			"y": 176.125,
			"width": 504,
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
				"619622c4"
			],
			"frameId": null,
			"roundness": null,
			"seed": 59288274,
			"version": 1,
			"versionNonce": 59288275,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Đưa key, xin vé",
			"rawText": "Đưa key, xin vé",
			"originalText": "Đưa key, xin vé",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "368439ef",
			"type": "text",
			"x": 778,
			"y": 202.375,
			"width": 504,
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
				"619622c4"
			],
			"frameId": null,
			"roundness": null,
			"seed": 57164702,
			"version": 1,
			"versionNonce": 57164703,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "HttpPayPalClient dòng 80",
			"rawText": "HttpPayPalClient dòng 80",
			"originalText": "HttpPayPalClient dòng 80",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "d423ec53",
			"type": "rectangle",
			"x": 770,
			"y": 274,
			"width": 520,
			"height": 84,
			"angle": 0,
			"strokeColor": "#B3261E",
			"backgroundColor": "#FBE3E1",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"d113226b"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 222445253,
			"version": 1,
			"versionNonce": 222445254,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "e096c0f7"
				},
				{
					"type": "arrow",
					"id": "07101c5e"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "a742415e",
			"type": "text",
			"x": 778,
			"y": 294.125,
			"width": 504,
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
				"d113226b"
			],
			"frameId": null,
			"roundness": null,
			"seed": 175383573,
			"version": 1,
			"versionNonce": 175383574,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "PayPal: 401, invalid_client",
			"rawText": "PayPal: 401, invalid_client",
			"originalText": "PayPal: 401, invalid_client",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "29db723c",
			"type": "text",
			"x": 778,
			"y": 320.375,
			"width": 504,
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
				"d113226b"
			],
			"frameId": null,
			"roundness": null,
			"seed": 43890467,
			"version": 1,
			"versionNonce": 43890468,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "không nhận ra key này",
			"rawText": "không nhận ra key này",
			"originalText": "không nhận ra key này",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "e096c0f7",
			"type": "arrow",
			"x": 1030.0,
			"y": 245,
			"width": 0.0,
			"height": 24,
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
			"seed": 235498511,
			"version": 1,
			"versionNonce": 235498512,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"points": [
				[
					0.0,
					0
				],
				[
					0.0,
					24
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "59a5d5c5",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "d423ec53",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "341fda58",
			"type": "rectangle",
			"x": 770,
			"y": 392,
			"width": 520,
			"height": 84,
			"angle": 0,
			"strokeColor": "#B3261E",
			"backgroundColor": "#FBE3E1",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"61f545d8"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 54656421,
			"version": 1,
			"versionNonce": 54656422,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "07101c5e"
				},
				{
					"type": "arrow",
					"id": "45cae44f"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "a7507ea4",
			"type": "text",
			"x": 778,
			"y": 412.125,
			"width": 504,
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
				"61f545d8"
			],
			"frameId": null,
			"roundness": null,
			"seed": 175441898,
			"version": 1,
			"versionNonce": 175441899,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Không có dòng code nào xử lý riêng",
			"rawText": "Không có dòng code nào xử lý riêng",
			"originalText": "Không có dòng code nào xử lý riêng",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "a641937f",
			"type": "text",
			"x": 778,
			"y": 438.375,
			"width": 504,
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
				"61f545d8"
			],
			"frameId": null,
			"roundness": null,
			"seed": 174332215,
			"version": 1,
			"versionNonce": 174332216,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "lỗi đi thẳng ra ngoài",
			"rawText": "lỗi đi thẳng ra ngoài",
			"originalText": "lỗi đi thẳng ra ngoài",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "07101c5e",
			"type": "arrow",
			"x": 1030.0,
			"y": 363,
			"width": 0.0,
			"height": 24,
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
			"seed": 7406021,
			"version": 1,
			"versionNonce": 7406022,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"points": [
				[
					0.0,
					0
				],
				[
					0.0,
					24
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "d423ec53",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "341fda58",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "163434aa",
			"type": "rectangle",
			"x": 770,
			"y": 510,
			"width": 520,
			"height": 84,
			"angle": 0,
			"strokeColor": "#B3261E",
			"backgroundColor": "#FBE3E1",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"f291c7e9"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 23282506,
			"version": 1,
			"versionNonce": 23282507,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "45cae44f"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "c10c9dab",
			"type": "text",
			"x": 778,
			"y": 530.125,
			"width": 504,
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
				"f291c7e9"
			],
			"frameId": null,
			"roundness": null,
			"seed": 202426842,
			"version": 1,
			"versionNonce": 202426843,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Lần thử sau: vẫn đưa key sai đó",
			"rawText": "Lần thử sau: vẫn đưa key sai đó",
			"originalText": "Lần thử sau: vẫn đưa key sai đó",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "f50d2473",
			"type": "text",
			"x": 778,
			"y": 556.375,
			"width": 504,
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
				"f291c7e9"
			],
			"frameId": null,
			"roundness": null,
			"seed": 256954951,
			"version": 1,
			"versionNonce": 256954952,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "lại 401",
			"rawText": "lại 401",
			"originalText": "lại 401",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "45cae44f",
			"type": "arrow",
			"x": 1030.0,
			"y": 481,
			"width": 0.0,
			"height": 24,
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
			"seed": 73182788,
			"version": 1,
			"versionNonce": 73182789,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"points": [
				[
					0.0,
					0
				],
				[
					0.0,
					24
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "341fda58",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "163434aa",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "6ff87794",
			"type": "text",
			"x": 770,
			"y": 612,
			"width": 313.2,
			"height": 22.5,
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
			"seed": 117409657,
			"version": 1,
			"versionNonce": 117409658,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Lặp mãi, phải có người sửa key",
			"rawText": "Lặp mãi, phải có người sửa key",
			"originalText": "Lặp mãi, phải có người sửa key",
			"fontSize": 18,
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
