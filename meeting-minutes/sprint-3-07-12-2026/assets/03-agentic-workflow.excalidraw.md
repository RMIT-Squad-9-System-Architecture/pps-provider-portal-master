---

excalidraw-plugin: parsed
excalidraw-autoexport: svg
tags: [excalidraw, meeting-minutes, squad-4, pps, agents, workflow]
aliases: [Agentic Workflow - Squad 4 Onboarding]

---
==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'. For more info check in plugin settings under 'Saving'


# Excalidraw Data

## Text Elements
Agentic workflow trong repo master ^d5402e24

Áp dụng cho mọi agent (Claude Code, Codex, ...) làm việc trong api-contract, cps-master, pps-master, pms-master ^aff1227c

1. Prompt: tag @AGENTS.md + @obsidian-skills ^e902d317

2. Agent đọc AGENTS.md của repo: trạng thái,
bảng cấu trúc folder, quy tắc bắt buộc ^ef46ee1a

Biết phải
làm gì? ^86ec6d67

Trace từ AGENTS.md của repo đó
-> 00-index.md của folder liên quan
-> note nguồn, rationale, PQ ^0117eb45

3. Làm việc theo rule của folder,
viết note theo obsidian-skills ^0c3503b6

Thêm folder /
đổi cấu trúc? ^231b2a7a

Cập nhật AGENTS.md:
bảng cấu trúc + rule mới
+ tạo 00-index.md cho folder ^06bdbebb

4. Cập nhật 00-index, commit, mở PR ^644c8385

Chưa ^ab020d9c

đọc lại ^e1577d7a

Rồi ^09b0a21c

Có ^e6ba2078

Không ^cfc153c8

%%
## Drawing
```json
{
 "type": "excalidraw",
 "version": 2,
 "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
 "elements": [
  {
   "id": "d5402e24",
   "type": "text",
   "x": 20.0,
   "y": 0.0,
   "width": 612.0,
   "height": 37.5,
   "angle": 0,
   "strokeColor": "#1a1a1a",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1392239676,
   "version": 1,
   "versionNonce": 2098545542,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "Agentic workflow trong repo master",
   "originalText": "Agentic workflow trong repo master",
   "fontSize": 30,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "middle",
   "baseline": 27,
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "aff1227c",
   "type": "text",
   "x": 20.0,
   "y": 48.0,
   "width": 1198.8,
   "height": 22.5,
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
   "seed": 83651971,
   "version": 1,
   "versionNonce": 480468220,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "Áp dụng cho mọi agent (Claude Code, Codex, ...) làm việc trong api-contract, cps-master, pps-master, pms-master",
   "originalText": "Áp dụng cho mọi agent (Claude Code, Codex, ...) làm việc trong api-contract, cps-master, pps-master, pms-master",
   "fontSize": 18,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "middle",
   "baseline": 16,
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "b1",
   "type": "rectangle",
   "x": 180.0,
   "y": 120,
   "width": 680,
   "height": 90,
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
   "seed": 1558990518,
   "version": 1,
   "versionNonce": 1320763136,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "e902d317"
    },
    {
     "type": "arrow",
     "id": "a12"
    }
   ],
   "updated": 1765238400000,
   "link": null,
   "locked": false
  },
  {
   "id": "e902d317",
   "type": "text",
   "x": 229.60000000000002,
   "y": 151.25,
   "width": 580.8,
   "height": 27.5,
   "angle": 0,
   "strokeColor": "#ffffff",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1028439864,
   "version": 1,
   "versionNonce": 248786715,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "1. Prompt: tag @AGENTS.md + @obsidian-skills",
   "originalText": "1. Prompt: tag @AGENTS.md + @obsidian-skills",
   "fontSize": 22,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 19,
   "containerId": "b1",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "b2",
   "type": "rectangle",
   "x": 180.0,
   "y": 280,
   "width": 680,
   "height": 110,
   "angle": 0,
   "strokeColor": "#2980b9",
   "backgroundColor": "#d6eaf8",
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
   "seed": 1034535594,
   "version": 1,
   "versionNonce": 338258952,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "ef46ee1a"
    },
    {
     "type": "arrow",
     "id": "a12"
    },
    {
     "type": "arrow",
     "id": "a2q"
    },
    {
     "type": "arrow",
     "id": "atb"
    }
   ],
   "updated": 1765238400000,
   "link": null,
   "locked": false
  },
  {
   "id": "ef46ee1a",
   "type": "text",
   "x": 256.0,
   "y": 310.0,
   "width": 528.0,
   "height": 50.0,
   "angle": 0,
   "strokeColor": "#1a1a1a",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 367878762,
   "version": 1,
   "versionNonce": 2087313122,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "2. Agent đọc AGENTS.md của repo: trạng thái,\nbảng cấu trúc folder, quy tắc bắt buộc",
   "originalText": "2. Agent đọc AGENTS.md của repo: trạng thái,\nbảng cấu trúc folder, quy tắc bắt buộc",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 18,
   "containerId": "b2",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "q1",
   "type": "diamond",
   "x": 340,
   "y": 460,
   "width": 360,
   "height": 210,
   "angle": 0,
   "strokeColor": "#e67e22",
   "backgroundColor": "#fdebd0",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 297265481,
   "version": 1,
   "versionNonce": 540137297,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "86ec6d67"
    },
    {
     "type": "arrow",
     "id": "a2q"
    },
    {
     "type": "arrow",
     "id": "aqt"
    },
    {
     "type": "arrow",
     "id": "aq3"
    }
   ],
   "updated": 1765238400000,
   "link": null,
   "locked": false
  },
  {
   "id": "86ec6d67",
   "type": "text",
   "x": 460.6,
   "y": 537.5,
   "width": 118.8,
   "height": 55.0,
   "angle": 0,
   "strokeColor": "#1a1a1a",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 551437150,
   "version": 1,
   "versionNonce": 2041322271,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "Biết phải\nlàm gì?",
   "originalText": "Biết phải\nlàm gì?",
   "fontSize": 22,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 19,
   "containerId": "q1",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "tr",
   "type": "rectangle",
   "x": 1000,
   "y": 490,
   "width": 560,
   "height": 150,
   "angle": 0,
   "strokeColor": "#8e44ad",
   "backgroundColor": "#ebdef0",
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
   "seed": 709214892,
   "version": 1,
   "versionNonce": 1138409540,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "0117eb45"
    },
    {
     "type": "arrow",
     "id": "aqt"
    },
    {
     "type": "arrow",
     "id": "atb"
    }
   ],
   "updated": 1765238400000,
   "link": null,
   "locked": false
  },
  {
   "id": "0117eb45",
   "type": "text",
   "x": 1070.0,
   "y": 527.5,
   "width": 420.0,
   "height": 75.0,
   "angle": 0,
   "strokeColor": "#1a1a1a",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1817363616,
   "version": 1,
   "versionNonce": 909666338,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "Trace từ AGENTS.md của repo đó\n-> 00-index.md của folder liên quan\n-> note nguồn, rationale, PQ",
   "originalText": "Trace từ AGENTS.md của repo đó\n-> 00-index.md của folder liên quan\n-> note nguồn, rationale, PQ",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 18,
   "containerId": "tr",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "b3",
   "type": "rectangle",
   "x": 180.0,
   "y": 750,
   "width": 680,
   "height": 110,
   "angle": 0,
   "strokeColor": "#2980b9",
   "backgroundColor": "#d6eaf8",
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
   "seed": 863937248,
   "version": 1,
   "versionNonce": 1338811291,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "0c3503b6"
    },
    {
     "type": "arrow",
     "id": "aq3"
    },
    {
     "type": "arrow",
     "id": "a3q"
    }
   ],
   "updated": 1765238400000,
   "link": null,
   "locked": false
  },
  {
   "id": "0c3503b6",
   "type": "text",
   "x": 322.0,
   "y": 780.0,
   "width": 396.0,
   "height": 50.0,
   "angle": 0,
   "strokeColor": "#1a1a1a",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1713658875,
   "version": 1,
   "versionNonce": 1603828850,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "3. Làm việc theo rule của folder,\nviết note theo obsidian-skills",
   "originalText": "3. Làm việc theo rule của folder,\nviết note theo obsidian-skills",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 18,
   "containerId": "b3",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "q2",
   "type": "diamond",
   "x": 340,
   "y": 930,
   "width": 360,
   "height": 210,
   "angle": 0,
   "strokeColor": "#e67e22",
   "backgroundColor": "#fdebd0",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1881625506,
   "version": 1,
   "versionNonce": 1939118224,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "231b2a7a"
    },
    {
     "type": "arrow",
     "id": "a3q"
    },
    {
     "type": "arrow",
     "id": "aqu"
    },
    {
     "type": "arrow",
     "id": "aq4"
    }
   ],
   "updated": 1765238400000,
   "link": null,
   "locked": false
  },
  {
   "id": "231b2a7a",
   "type": "text",
   "x": 434.2,
   "y": 1007.5,
   "width": 171.6,
   "height": 55.0,
   "angle": 0,
   "strokeColor": "#1a1a1a",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 519709080,
   "version": 1,
   "versionNonce": 1064746526,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "Thêm folder /\nđổi cấu trúc?",
   "originalText": "Thêm folder /\nđổi cấu trúc?",
   "fontSize": 22,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 19,
   "containerId": "q2",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "up",
   "type": "rectangle",
   "x": 1000,
   "y": 960,
   "width": 560,
   "height": 150,
   "angle": 0,
   "strokeColor": "#c0392b",
   "backgroundColor": "#fadbd8",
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
   "seed": 965067728,
   "version": 1,
   "versionNonce": 274989149,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "06bdbebb"
    },
    {
     "type": "arrow",
     "id": "aqu"
    },
    {
     "type": "arrow",
     "id": "au4"
    }
   ],
   "updated": 1765238400000,
   "link": null,
   "locked": false
  },
  {
   "id": "06bdbebb",
   "type": "text",
   "x": 1112.0,
   "y": 997.5,
   "width": 336.0,
   "height": 75.0,
   "angle": 0,
   "strokeColor": "#1a1a1a",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1452066460,
   "version": 1,
   "versionNonce": 90341466,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "Cập nhật AGENTS.md:\nbảng cấu trúc + rule mới\n+ tạo 00-index.md cho folder",
   "originalText": "Cập nhật AGENTS.md:\nbảng cấu trúc + rule mới\n+ tạo 00-index.md cho folder",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 18,
   "containerId": "up",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "b4",
   "type": "rectangle",
   "x": 180.0,
   "y": 1220,
   "width": 680,
   "height": 100,
   "angle": 0,
   "strokeColor": "#27ae60",
   "backgroundColor": "#e9f7ef",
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
   "seed": 988335252,
   "version": 1,
   "versionNonce": 945826487,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "644c8385"
    },
    {
     "type": "arrow",
     "id": "aq4"
    },
    {
     "type": "arrow",
     "id": "au4"
    }
   ],
   "updated": 1765238400000,
   "link": null,
   "locked": false
  },
  {
   "id": "644c8385",
   "type": "text",
   "x": 289.0,
   "y": 1256.25,
   "width": 462.0,
   "height": 27.5,
   "angle": 0,
   "strokeColor": "#1a1a1a",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 30884439,
   "version": 1,
   "versionNonce": 304912983,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "4. Cập nhật 00-index, commit, mở PR",
   "originalText": "4. Cập nhật 00-index, commit, mở PR",
   "fontSize": 22,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 19,
   "containerId": "b4",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "a12",
   "type": "arrow",
   "x": 520,
   "y": 214,
   "width": 0,
   "height": 62,
   "angle": 0,
   "strokeColor": "#34495e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 252860897,
   "version": 1,
   "versionNonce": 983297493,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0,
     62
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "b1",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "b2",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a2q",
   "type": "arrow",
   "x": 520,
   "y": 394,
   "width": 0,
   "height": 62,
   "angle": 0,
   "strokeColor": "#34495e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 289482183,
   "version": 1,
   "versionNonce": 134917628,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0,
     62
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "b2",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "q1",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "aqt",
   "type": "arrow",
   "x": 700,
   "y": 565,
   "width": 296,
   "height": 0,
   "angle": 0,
   "strokeColor": "#34495e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1419179581,
   "version": 1,
   "versionNonce": 304330004,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "ab020d9c"
    }
   ],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     296,
     0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "q1",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "tr",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "ab020d9c",
   "type": "text",
   "x": 828.8,
   "y": 555.0,
   "width": 38.4,
   "height": 20.0,
   "angle": 0,
   "strokeColor": "#34495e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1022222126,
   "version": 1,
   "versionNonce": 1196050748,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "Chưa",
   "originalText": "Chưa",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "aqt",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "atb",
   "type": "arrow",
   "x": 1280.0,
   "y": 486,
   "width": 416.0,
   "height": 151,
   "angle": 0,
   "strokeColor": "#34495e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "dashed",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 2084839400,
   "version": 1,
   "versionNonce": 920140091,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "e1577d7a"
    }
   ],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     0.0,
     -151
    ],
    [
     -416.0,
     -151
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "tr",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "b2",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "e1577d7a",
   "type": "text",
   "x": 1246.4,
   "y": 325.0,
   "width": 67.2,
   "height": 20.0,
   "angle": 0,
   "strokeColor": "#34495e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 568275056,
   "version": 1,
   "versionNonce": 2030106618,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "đọc lại",
   "originalText": "đọc lại",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "atb",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "aq3",
   "type": "arrow",
   "x": 520,
   "y": 670,
   "width": 0,
   "height": 76,
   "angle": 0,
   "strokeColor": "#34495e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1043665193,
   "version": 1,
   "versionNonce": 2031403297,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "09b0a21c"
    }
   ],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0,
     76
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "q1",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "b3",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "09b0a21c",
   "type": "text",
   "x": 505.6,
   "y": 698.0,
   "width": 28.799999999999997,
   "height": 20.0,
   "angle": 0,
   "strokeColor": "#34495e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1748309235,
   "version": 1,
   "versionNonce": 817804384,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "Rồi",
   "originalText": "Rồi",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "aq3",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "a3q",
   "type": "arrow",
   "x": 520,
   "y": 864,
   "width": 0,
   "height": 62,
   "angle": 0,
   "strokeColor": "#34495e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 405126229,
   "version": 1,
   "versionNonce": 416314668,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0,
     62
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "b3",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "q2",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "aqu",
   "type": "arrow",
   "x": 700,
   "y": 1035,
   "width": 296,
   "height": 0,
   "angle": 0,
   "strokeColor": "#34495e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1851350740,
   "version": 1,
   "versionNonce": 1521696480,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "e6ba2078"
    }
   ],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     296,
     0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "q2",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "up",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "e6ba2078",
   "type": "text",
   "x": 838.4,
   "y": 1025.0,
   "width": 19.2,
   "height": 20.0,
   "angle": 0,
   "strokeColor": "#34495e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1819256338,
   "version": 1,
   "versionNonce": 1765670845,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "Có",
   "originalText": "Có",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "aqu",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "aq4",
   "type": "arrow",
   "x": 520,
   "y": 1140,
   "width": 0,
   "height": 76,
   "angle": 0,
   "strokeColor": "#34495e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 2005855668,
   "version": 1,
   "versionNonce": 232663463,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "cfc153c8"
    }
   ],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0,
     76
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "q2",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "b4",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "cfc153c8",
   "type": "text",
   "x": 496.0,
   "y": 1168.0,
   "width": 48.0,
   "height": 20.0,
   "angle": 0,
   "strokeColor": "#34495e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 422701551,
   "version": 1,
   "versionNonce": 260329456,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "text": "Không",
   "originalText": "Không",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "aq4",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "au4",
   "type": "arrow",
   "x": 1280.0,
   "y": 1114,
   "width": 416.0,
   "height": 156,
   "angle": 0,
   "strokeColor": "#34495e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1729245243,
   "version": 1,
   "versionNonce": 1457293576,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1765238400000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     0.0,
     156
    ],
    [
     -416.0,
     156
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "up",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "b4",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  }
 ],
 "appState": {
  "gridSize": null,
  "viewBackgroundColor": "#ffffff"
 },
 "files": {}
}
```
%%