---
excalidraw-plugin: parsed
excalidraw-autoexport: png
id: HO-M2-29
tags: [excalidraw, handoffs, milestone-2, code-review, qna, pps]
aliases: ["qa-03-2-pack-the-key"]
---

# ✏️ Key được đóng gói thế nào trước khi gửi đi (QA-03)

> [!abstract] TL;DR
> Client ID và Secret nối lại, viết thành Base64, rồi gắn vào header Authorization. Đây là sơ đồ minh họa cho hỏi đáp, không phải sơ đồ C4 chính thức.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-paypal-login-flow|QA-03]]

## 🔗 Liên kết kiến thức

- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-paypal-login-flow|QA-03]]

%%
# Excalidraw Data

## Text Elements
Key được đóng gói thế nào trước khi gửi đi ^0be7f42b

Ví dụ với key giả: tên là id, mật khẩu là secret | QA-03 | HO-M2-29 | 2026-12-27 ^c0cde6dd

Key đúng ^9bf409d6

Key trên server ^37f3c6b4

id   và   secret ^6f592133

Nối bằng dấu hai chấm ^f9534491

id:secret ^32cf6f7b

Viết lại dạng Base64 ^37c1d16e

aWQ6c2VjcmV0 ^e9953955

Gắn vào header ^98f2a20d

Authorization: Basic aWQ6c2VjcmV0 ^a3376d0e

PayPal: 200 ^ed5d5c94

khớp, phát vé ^4efd2ea6

Dán thiếu chữ t ở cuối ^0c77e93a

Key trên server ^62a5c097

id   và   secre ^515e6638

Nối bằng dấu hai chấm ^84bb1dc0

id:secre ^d72bd0fc

Viết lại dạng Base64 ^63617f0b

aWQ6c2VjcmU= ^ca0665dc

Gắn vào header ^5f92765c

Authorization: Basic aWQ6c2VjcmU= ^be34f36b

PayPal: 401 ^c468ac87

không khớp ^8f5d5e3e

Thiếu một ký tự là chuỗi gửi đi đã khác. PayPal chỉ nói khớp hoặc không khớp, không nói sai ở chữ nào. ^cc0d1f69

Base64 không phải là mã hóa, ai có chuỗi này cũng đọc ngược ra được key. Thứ che key trên đường đi là HTTPS. ^9dbe721f

## Drawing
```json
{
	"type": "excalidraw",
	"version": 2,
	"source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
	"elements": [
		{
			"id": "0be7f42b",
			"type": "text",
			"x": 40,
			"y": 20,
			"width": 633.36,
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
			"seed": 12484418,
			"version": 1,
			"versionNonce": 12484419,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Key được đóng gói thế nào trước khi gửi đi",
			"rawText": "Key được đóng gói thế nào trước khi gửi đi",
			"originalText": "Key được đóng gói thế nào trước khi gửi đi",
			"fontSize": 26,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "c0cde6dd",
			"type": "text",
			"x": 40,
			"y": 60,
			"width": 649.6,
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
			"seed": 202169965,
			"version": 1,
			"versionNonce": 202169966,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Ví dụ với key giả: tên là id, mật khẩu là secret | QA-03 | HO-M2-29 | 2026-12-27",
			"rawText": "Ví dụ với key giả: tên là id, mật khẩu là secret | QA-03 | HO-M2-29 | 2026-12-27",
			"originalText": "Ví dụ với key giả: tên là id, mật khẩu là secret | QA-03 | HO-M2-29 | 2026-12-27",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "0769fe6e",
			"type": "rectangle",
			"x": 40,
			"y": 100,
			"width": 1610,
			"height": 170,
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
			"seed": 7774182,
			"version": 1,
			"versionNonce": 7774183,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "9bf409d6",
			"type": "text",
			"x": 60,
			"y": 114,
			"width": 83.52,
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
			"seed": 163528861,
			"version": 1,
			"versionNonce": 163528862,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Key đúng",
			"rawText": "Key đúng",
			"originalText": "Key đúng",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "e4dd4acc",
			"type": "rectangle",
			"x": 60,
			"y": 156,
			"width": 230,
			"height": 90,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "#EEF1F5",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"a33c2d5d"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 239981740,
			"version": 1,
			"versionNonce": 239981741,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "95ace1fc"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "37f3c6b4",
			"type": "text",
			"x": 68,
			"y": 179.125,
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
				"a33c2d5d"
			],
			"frameId": null,
			"roundness": null,
			"seed": 58670187,
			"version": 1,
			"versionNonce": 58670188,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Key trên server",
			"rawText": "Key trên server",
			"originalText": "Key trên server",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "6f592133",
			"type": "text",
			"x": 68,
			"y": 205.375,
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
				"a33c2d5d"
			],
			"frameId": null,
			"roundness": null,
			"seed": 116757011,
			"version": 1,
			"versionNonce": 116757012,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "id   và   secret",
			"rawText": "id   và   secret",
			"originalText": "id   và   secret",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "cb5f965c",
			"type": "rectangle",
			"x": 370,
			"y": 156,
			"width": 230,
			"height": 90,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "#EEF1F5",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"7215af20"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 213252453,
			"version": 1,
			"versionNonce": 213252454,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "95ace1fc"
				},
				{
					"type": "arrow",
					"id": "d7e69af3"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "f9534491",
			"type": "text",
			"x": 378,
			"y": 179.125,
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
				"7215af20"
			],
			"frameId": null,
			"roundness": null,
			"seed": 261436489,
			"version": 1,
			"versionNonce": 261436490,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Nối bằng dấu hai chấm",
			"rawText": "Nối bằng dấu hai chấm",
			"originalText": "Nối bằng dấu hai chấm",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "32cf6f7b",
			"type": "text",
			"x": 378,
			"y": 205.375,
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
				"7215af20"
			],
			"frameId": null,
			"roundness": null,
			"seed": 53278455,
			"version": 1,
			"versionNonce": 53278456,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "id:secret",
			"rawText": "id:secret",
			"originalText": "id:secret",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "053bf756",
			"type": "rectangle",
			"x": 680,
			"y": 156,
			"width": 230,
			"height": 90,
			"angle": 0,
			"strokeColor": "#1E7B45",
			"backgroundColor": "#E3F4E8",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"f1f0122f"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 5488501,
			"version": 1,
			"versionNonce": 5488502,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "d7e69af3"
				},
				{
					"type": "arrow",
					"id": "68ce5723"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "37c1d16e",
			"type": "text",
			"x": 688,
			"y": 179.125,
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
				"f1f0122f"
			],
			"frameId": null,
			"roundness": null,
			"seed": 58465558,
			"version": 1,
			"versionNonce": 58465559,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Viết lại dạng Base64",
			"rawText": "Viết lại dạng Base64",
			"originalText": "Viết lại dạng Base64",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "e9953955",
			"type": "text",
			"x": 688,
			"y": 205.375,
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
				"f1f0122f"
			],
			"frameId": null,
			"roundness": null,
			"seed": 244929429,
			"version": 1,
			"versionNonce": 244929430,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "aWQ6c2VjcmV0",
			"rawText": "aWQ6c2VjcmV0",
			"originalText": "aWQ6c2VjcmV0",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "03d9d157",
			"type": "rectangle",
			"x": 990,
			"y": 156,
			"width": 360,
			"height": 90,
			"angle": 0,
			"strokeColor": "#1E7B45",
			"backgroundColor": "#E3F4E8",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"22912784"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 4037909,
			"version": 1,
			"versionNonce": 4037910,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "68ce5723"
				},
				{
					"type": "arrow",
					"id": "7265d699"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "98f2a20d",
			"type": "text",
			"x": 998,
			"y": 179.125,
			"width": 344,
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
				"22912784"
			],
			"frameId": null,
			"roundness": null,
			"seed": 160377376,
			"version": 1,
			"versionNonce": 160377377,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Gắn vào header",
			"rawText": "Gắn vào header",
			"originalText": "Gắn vào header",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "a3376d0e",
			"type": "text",
			"x": 998,
			"y": 205.375,
			"width": 344,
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
				"22912784"
			],
			"frameId": null,
			"roundness": null,
			"seed": 171144912,
			"version": 1,
			"versionNonce": 171144913,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Authorization: Basic aWQ6c2VjcmV0",
			"rawText": "Authorization: Basic aWQ6c2VjcmV0",
			"originalText": "Authorization: Basic aWQ6c2VjcmV0",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "baf9af67",
			"type": "rectangle",
			"x": 1430,
			"y": 156,
			"width": 200,
			"height": 90,
			"angle": 0,
			"strokeColor": "#1E7B45",
			"backgroundColor": "#E3F4E8",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"5c8bd409"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 196057846,
			"version": 1,
			"versionNonce": 196057847,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "7265d699"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "ed5d5c94",
			"type": "text",
			"x": 1438,
			"y": 179.125,
			"width": 184,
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
				"5c8bd409"
			],
			"frameId": null,
			"roundness": null,
			"seed": 248894921,
			"version": 1,
			"versionNonce": 248894922,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "PayPal: 200",
			"rawText": "PayPal: 200",
			"originalText": "PayPal: 200",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "4efd2ea6",
			"type": "text",
			"x": 1438,
			"y": 205.375,
			"width": 184,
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
				"5c8bd409"
			],
			"frameId": null,
			"roundness": null,
			"seed": 82825962,
			"version": 1,
			"versionNonce": 82825963,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "khớp, phát vé",
			"rawText": "khớp, phát vé",
			"originalText": "khớp, phát vé",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "95ace1fc",
			"type": "arrow",
			"x": 295,
			"y": 201.0,
			"width": 70,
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
			"seed": 156945951,
			"version": 1,
			"versionNonce": 156945952,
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
					70,
					0.0
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "e4dd4acc",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "cb5f965c",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "d7e69af3",
			"type": "arrow",
			"x": 605,
			"y": 201.0,
			"width": 70,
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
			"seed": 226388399,
			"version": 1,
			"versionNonce": 226388400,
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
					70,
					0.0
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "cb5f965c",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "053bf756",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "68ce5723",
			"type": "arrow",
			"x": 915,
			"y": 201.0,
			"width": 70,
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
			"seed": 109897074,
			"version": 1,
			"versionNonce": 109897075,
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
					70,
					0.0
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "053bf756",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "03d9d157",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "7265d699",
			"type": "arrow",
			"x": 1355,
			"y": 201.0,
			"width": 70,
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
			"seed": 119954793,
			"version": 1,
			"versionNonce": 119954794,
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
					70,
					0.0
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "03d9d157",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "baf9af67",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "d6f2b0d8",
			"type": "rectangle",
			"x": 40,
			"y": 300,
			"width": 1610,
			"height": 170,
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
			"seed": 225389325,
			"version": 1,
			"versionNonce": 225389326,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "0c77e93a",
			"type": "text",
			"x": 60,
			"y": 314,
			"width": 229.68,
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
			"seed": 13074067,
			"version": 1,
			"versionNonce": 13074068,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Dán thiếu chữ t ở cuối",
			"rawText": "Dán thiếu chữ t ở cuối",
			"originalText": "Dán thiếu chữ t ở cuối",
			"fontSize": 18,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "223b7fea",
			"type": "rectangle",
			"x": 60,
			"y": 356,
			"width": 230,
			"height": 90,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "#EEF1F5",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"70e01d4e"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 35895294,
			"version": 1,
			"versionNonce": 35895295,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "4b58795b"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "62a5c097",
			"type": "text",
			"x": 68,
			"y": 379.125,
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
				"70e01d4e"
			],
			"frameId": null,
			"roundness": null,
			"seed": 103439369,
			"version": 1,
			"versionNonce": 103439370,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Key trên server",
			"rawText": "Key trên server",
			"originalText": "Key trên server",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "515e6638",
			"type": "text",
			"x": 68,
			"y": 405.375,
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
				"70e01d4e"
			],
			"frameId": null,
			"roundness": null,
			"seed": 85321315,
			"version": 1,
			"versionNonce": 85321316,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "id   và   secre",
			"rawText": "id   và   secre",
			"originalText": "id   và   secre",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "197266e1",
			"type": "rectangle",
			"x": 370,
			"y": 356,
			"width": 230,
			"height": 90,
			"angle": 0,
			"strokeColor": "#46526A",
			"backgroundColor": "#EEF1F5",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"126e6d29"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 26682990,
			"version": 1,
			"versionNonce": 26682991,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "4b58795b"
				},
				{
					"type": "arrow",
					"id": "8393c0c4"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "84bb1dc0",
			"type": "text",
			"x": 378,
			"y": 379.125,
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
				"126e6d29"
			],
			"frameId": null,
			"roundness": null,
			"seed": 139178460,
			"version": 1,
			"versionNonce": 139178461,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Nối bằng dấu hai chấm",
			"rawText": "Nối bằng dấu hai chấm",
			"originalText": "Nối bằng dấu hai chấm",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "d72bd0fc",
			"type": "text",
			"x": 378,
			"y": 405.375,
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
				"126e6d29"
			],
			"frameId": null,
			"roundness": null,
			"seed": 225623311,
			"version": 1,
			"versionNonce": 225623312,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "id:secre",
			"rawText": "id:secre",
			"originalText": "id:secre",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "08824046",
			"type": "rectangle",
			"x": 680,
			"y": 356,
			"width": 230,
			"height": 90,
			"angle": 0,
			"strokeColor": "#B3261E",
			"backgroundColor": "#FBE3E1",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"e1f536e9"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 8922116,
			"version": 1,
			"versionNonce": 8922117,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "8393c0c4"
				},
				{
					"type": "arrow",
					"id": "276f9c6e"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "63617f0b",
			"type": "text",
			"x": 688,
			"y": 379.125,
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
				"e1f536e9"
			],
			"frameId": null,
			"roundness": null,
			"seed": 104208368,
			"version": 1,
			"versionNonce": 104208369,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Viết lại dạng Base64",
			"rawText": "Viết lại dạng Base64",
			"originalText": "Viết lại dạng Base64",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "ca0665dc",
			"type": "text",
			"x": 688,
			"y": 405.375,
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
				"e1f536e9"
			],
			"frameId": null,
			"roundness": null,
			"seed": 211838557,
			"version": 1,
			"versionNonce": 211838558,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "aWQ6c2VjcmU=",
			"rawText": "aWQ6c2VjcmU=",
			"originalText": "aWQ6c2VjcmU=",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "b019a4cf",
			"type": "rectangle",
			"x": 990,
			"y": 356,
			"width": 360,
			"height": 90,
			"angle": 0,
			"strokeColor": "#B3261E",
			"backgroundColor": "#FBE3E1",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"12e26c05"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 184654412,
			"version": 1,
			"versionNonce": 184654413,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "276f9c6e"
				},
				{
					"type": "arrow",
					"id": "a4b6b925"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "5f92765c",
			"type": "text",
			"x": 998,
			"y": 379.125,
			"width": 344,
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
				"12e26c05"
			],
			"frameId": null,
			"roundness": null,
			"seed": 100214629,
			"version": 1,
			"versionNonce": 100214630,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Gắn vào header",
			"rawText": "Gắn vào header",
			"originalText": "Gắn vào header",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "be34f36b",
			"type": "text",
			"x": 998,
			"y": 405.375,
			"width": 344,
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
				"12e26c05"
			],
			"frameId": null,
			"roundness": null,
			"seed": 199446326,
			"version": 1,
			"versionNonce": 199446327,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Authorization: Basic aWQ6c2VjcmU=",
			"rawText": "Authorization: Basic aWQ6c2VjcmU=",
			"originalText": "Authorization: Basic aWQ6c2VjcmU=",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "31199ece",
			"type": "rectangle",
			"x": 1430,
			"y": 356,
			"width": 200,
			"height": 90,
			"angle": 0,
			"strokeColor": "#B3261E",
			"backgroundColor": "#FBE3E1",
			"fillStyle": "solid",
			"strokeWidth": 2,
			"strokeStyle": "solid",
			"roughness": 0,
			"opacity": 100,
			"groupIds": [
				"8f51be1c"
			],
			"frameId": null,
			"roundness": {
				"type": 3
			},
			"seed": 51485164,
			"version": 1,
			"versionNonce": 51485165,
			"isDeleted": false,
			"boundElements": [
				{
					"type": "arrow",
					"id": "a4b6b925"
				}
			],
			"updated": 1798329600000,
			"link": null,
			"locked": false
		},
		{
			"id": "c468ac87",
			"type": "text",
			"x": 1438,
			"y": 379.125,
			"width": 184,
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
				"8f51be1c"
			],
			"frameId": null,
			"roundness": null,
			"seed": 205949640,
			"version": 1,
			"versionNonce": 205949641,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "PayPal: 401",
			"rawText": "PayPal: 401",
			"originalText": "PayPal: 401",
			"fontSize": 17,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "8f5d5e3e",
			"type": "text",
			"x": 1438,
			"y": 405.375,
			"width": 184,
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
				"8f51be1c"
			],
			"frameId": null,
			"roundness": null,
			"seed": 150328803,
			"version": 1,
			"versionNonce": 150328804,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "không khớp",
			"rawText": "không khớp",
			"originalText": "không khớp",
			"fontSize": 14,
			"fontFamily": 2,
			"textAlign": "center",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": false
		},
		{
			"id": "4b58795b",
			"type": "arrow",
			"x": 295,
			"y": 401.0,
			"width": 70,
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
			"seed": 79005589,
			"version": 1,
			"versionNonce": 79005590,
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
					70,
					0.0
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "223b7fea",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "197266e1",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "8393c0c4",
			"type": "arrow",
			"x": 605,
			"y": 401.0,
			"width": 70,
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
			"seed": 137968652,
			"version": 1,
			"versionNonce": 137968653,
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
					70,
					0.0
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "197266e1",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "08824046",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "276f9c6e",
			"type": "arrow",
			"x": 915,
			"y": 401.0,
			"width": 70,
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
			"seed": 41351622,
			"version": 1,
			"versionNonce": 41351623,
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
					70,
					0.0
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "08824046",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "b019a4cf",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "a4b6b925",
			"type": "arrow",
			"x": 1355,
			"y": 401.0,
			"width": 70,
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
			"seed": 172714898,
			"version": 1,
			"versionNonce": 172714899,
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
					70,
					0.0
				]
			],
			"lastCommittedPoint": null,
			"startBinding": {
				"elementId": "b019a4cf",
				"focus": 0,
				"gap": 5
			},
			"endBinding": {
				"elementId": "31199ece",
				"focus": 0,
				"gap": 5
			},
			"startArrowhead": null,
			"endArrowhead": "arrow",
			"elbowed": false
		},
		{
			"id": "cc0d1f69",
			"type": "text",
			"x": 60,
			"y": 500,
			"width": 946.56,
			"height": 20.0,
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
			"seed": 213963254,
			"version": 1,
			"versionNonce": 213963255,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Thiếu một ký tự là chuỗi gửi đi đã khác. PayPal chỉ nói khớp hoặc không khớp, không nói sai ở chữ nào.",
			"rawText": "Thiếu một ký tự là chuỗi gửi đi đã khác. PayPal chỉ nói khớp hoặc không khớp, không nói sai ở chữ nào.",
			"originalText": "Thiếu một ký tự là chuỗi gửi đi đã khác. PayPal chỉ nói khớp hoặc không khớp, không nói sai ở chữ nào.",
			"fontSize": 16,
			"fontFamily": 2,
			"textAlign": "left",
			"verticalAlign": "top",
			"containerId": null,
			"lineHeight": 1.25,
			"autoResize": true
		},
		{
			"id": "9dbe721f",
			"type": "text",
			"x": 60,
			"y": 532,
			"width": 1002.2399999999999,
			"height": 20.0,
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
			"seed": 165406497,
			"version": 1,
			"versionNonce": 165406498,
			"isDeleted": false,
			"boundElements": [],
			"updated": 1798329600000,
			"link": null,
			"locked": false,
			"text": "Base64 không phải là mã hóa, ai có chuỗi này cũng đọc ngược ra được key. Thứ che key trên đường đi là HTTPS.",
			"rawText": "Base64 không phải là mã hóa, ai có chuỗi này cũng đọc ngược ra được key. Thứ che key trên đường đi là HTTPS.",
			"originalText": "Base64 không phải là mã hóa, ai có chuỗi này cũng đọc ngược ra được key. Thứ che key trên đường đi là HTTPS.",
			"fontSize": 16,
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
