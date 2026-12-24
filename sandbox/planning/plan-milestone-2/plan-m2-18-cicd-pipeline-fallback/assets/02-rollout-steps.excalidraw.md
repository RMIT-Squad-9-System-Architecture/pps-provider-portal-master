---

excalidraw-plugin: parsed
excalidraw-autoexport: svg
tags: [excalidraw, planning, milestone-2, cicd, rollout, pps]
aliases: [Các bước rollout runner]

---
==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'. For more info check in plugin settings under 'Saving'


# Excalidraw Data

## Text Elements
Rollout runner dự phòng: R0 đến R7 (mỗi bước có điểm Kiểm) ^d083b4b2

R0. Chuẩn bị (owner org)
Kiểm quota, runner group,
chốt PQ còn mở
Ai: Luong Chi Bach ^95b9a6cc

R1. Cài runner trên Máy 3
user ghrunner, git,
quyền docker
Ai: Luong Chi Bach ^916e11c5

R2. Đăng ký runner
token org, service systemd,
giới hạn RAM
Ai: Luong Chi Bach ^9403f946

R3. pps-deploy lên runner
biến PP_RUNNER, PR, deploy thử
Ai: Claude viết PR,
bạn review và merge ^28392b06

R4. 12 repo còn lại
account trước, rồi các repo khác
Ai: Claude viết PR,
bạn review và merge ^35a9f9a2

R5. Dọn ổ đĩa, cảnh báo
cron prune, monitor đĩa
Ai: Luong Chi Bach ^7cc38387

R6. Kiểm đầu cuối
merge, GHCR, deploy, rollback
Ai: Luong Chi Bach,
Claude ghi kết quả ^006624de

R7. Tài liệu, handoff
C4 D15, DevOps, HO-M2-18
Ai: Claude ^f8bfa7cb

chờ bạn đồng ý rồi mới sang bước sau ^652f5552

Cam: bạn làm trên GitHub hoặc Máy 3.   Xanh dương: Claude viết PR, bạn review và merge.   Xanh lá: kiểm và ghi lại. ^a4097e08

%%
## Drawing
```json
{
 "type": "excalidraw",
 "version": 2,
 "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
 "elements": [
  {
   "id": "d083b4b2",
   "type": "text",
   "x": 40,
   "y": -60,
   "width": 974.3999999999999,
   "height": 35.0,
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
   "seed": 1558405061,
   "version": 1,
   "versionNonce": 1576585103,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Rollout runner dự phòng: R0 đến R7 (mỗi bước có điểm Kiểm)",
   "originalText": "Rollout runner dự phòng: R0 đến R7 (mỗi bước có điểm Kiểm)",
   "fontSize": 28,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "middle",
   "baseline": 25,
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r0",
   "type": "rectangle",
   "x": 40,
   "y": 60,
   "width": 360,
   "height": 170,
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
    "type": 3
   },
   "seed": 981758942,
   "version": 1,
   "versionNonce": 182030388,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "95b9a6cc"
    },
    {
     "type": "arrow",
     "id": "a-r0"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "95b9a6cc",
   "type": "text",
   "x": 100.0,
   "y": 105.0,
   "width": 240.0,
   "height": 80.0,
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
   "seed": 1208044616,
   "version": 1,
   "versionNonce": 286484384,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "R0. Chuẩn bị (owner org)\nKiểm quota, runner group,\nchốt PQ còn mở\nAi: Luong Chi Bach",
   "originalText": "R0. Chuẩn bị (owner org)\nKiểm quota, runner group,\nchốt PQ còn mở\nAi: Luong Chi Bach",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "r0",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r1",
   "type": "rectangle",
   "x": 460,
   "y": 60,
   "width": 360,
   "height": 170,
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
    "type": 3
   },
   "seed": 856810809,
   "version": 1,
   "versionNonce": 1554539915,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "916e11c5"
    },
    {
     "type": "arrow",
     "id": "a-r0"
    },
    {
     "type": "arrow",
     "id": "a-r1"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "916e11c5",
   "type": "text",
   "x": 520.0,
   "y": 105.0,
   "width": 240.0,
   "height": 80.0,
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
   "seed": 1573793744,
   "version": 1,
   "versionNonce": 207118275,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "R1. Cài runner trên Máy 3\nuser ghrunner, git,\nquyền docker\nAi: Luong Chi Bach",
   "originalText": "R1. Cài runner trên Máy 3\nuser ghrunner, git,\nquyền docker\nAi: Luong Chi Bach",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "r1",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r2",
   "type": "rectangle",
   "x": 880,
   "y": 60,
   "width": 360,
   "height": 170,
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
    "type": 3
   },
   "seed": 134738273,
   "version": 1,
   "versionNonce": 62035746,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "9403f946"
    },
    {
     "type": "arrow",
     "id": "a-r1"
    },
    {
     "type": "arrow",
     "id": "a-r2"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "9403f946",
   "type": "text",
   "x": 930.4,
   "y": 105.0,
   "width": 259.2,
   "height": 80.0,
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
   "seed": 1043147688,
   "version": 1,
   "versionNonce": 1997445358,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "R2. Đăng ký runner\ntoken org, service systemd,\ngiới hạn RAM\nAi: Luong Chi Bach",
   "originalText": "R2. Đăng ký runner\ntoken org, service systemd,\ngiới hạn RAM\nAi: Luong Chi Bach",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "r2",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r3",
   "type": "rectangle",
   "x": 1300,
   "y": 60,
   "width": 360,
   "height": 170,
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
   "seed": 736701192,
   "version": 1,
   "versionNonce": 723629308,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "28392b06"
    },
    {
     "type": "arrow",
     "id": "a-r2"
    },
    {
     "type": "arrow",
     "id": "a-r3-r4"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "28392b06",
   "type": "text",
   "x": 1336.0,
   "y": 105.0,
   "width": 288.0,
   "height": 80.0,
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
   "seed": 330672981,
   "version": 1,
   "versionNonce": 616633463,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "R3. pps-deploy lên runner\nbiến PP_RUNNER, PR, deploy thử\nAi: Claude viết PR,\nbạn review và merge",
   "originalText": "R3. pps-deploy lên runner\nbiến PP_RUNNER, PR, deploy thử\nAi: Claude viết PR,\nbạn review và merge",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "r3",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r4",
   "type": "rectangle",
   "x": 40,
   "y": 340,
   "width": 360,
   "height": 170,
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
   "seed": 1074787345,
   "version": 1,
   "versionNonce": 157228902,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "35a9f9a2"
    },
    {
     "type": "arrow",
     "id": "a-r4"
    },
    {
     "type": "arrow",
     "id": "a-r3-r4"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "35a9f9a2",
   "type": "text",
   "x": 66.4,
   "y": 385.0,
   "width": 307.2,
   "height": 80.0,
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
   "seed": 1980204721,
   "version": 1,
   "versionNonce": 1583421169,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "R4. 12 repo còn lại\naccount trước, rồi các repo khác\nAi: Claude viết PR,\nbạn review và merge",
   "originalText": "R4. 12 repo còn lại\naccount trước, rồi các repo khác\nAi: Claude viết PR,\nbạn review và merge",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "r4",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r5",
   "type": "rectangle",
   "x": 460,
   "y": 340,
   "width": 360,
   "height": 170,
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
    "type": 3
   },
   "seed": 1622097806,
   "version": 1,
   "versionNonce": 1487115340,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "7cc38387"
    },
    {
     "type": "arrow",
     "id": "a-r4"
    },
    {
     "type": "arrow",
     "id": "a-r5"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "7cc38387",
   "type": "text",
   "x": 529.6,
   "y": 395.0,
   "width": 220.79999999999998,
   "height": 60.0,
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
   "seed": 785411053,
   "version": 1,
   "versionNonce": 923652397,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "R5. Dọn ổ đĩa, cảnh báo\ncron prune, monitor đĩa\nAi: Luong Chi Bach",
   "originalText": "R5. Dọn ổ đĩa, cảnh báo\ncron prune, monitor đĩa\nAi: Luong Chi Bach",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "r5",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r6",
   "type": "rectangle",
   "x": 880,
   "y": 340,
   "width": 360,
   "height": 170,
   "angle": 0,
   "strokeColor": "#27ae60",
   "backgroundColor": "#d5f5e3",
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
   "seed": 1802128268,
   "version": 1,
   "versionNonce": 783500753,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "006624de"
    },
    {
     "type": "arrow",
     "id": "a-r5"
    },
    {
     "type": "arrow",
     "id": "a-r6"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "006624de",
   "type": "text",
   "x": 920.8,
   "y": 385.0,
   "width": 278.4,
   "height": 80.0,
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
   "seed": 45599898,
   "version": 1,
   "versionNonce": 1477203288,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "R6. Kiểm đầu cuối\nmerge, GHCR, deploy, rollback\nAi: Luong Chi Bach,\nClaude ghi kết quả",
   "originalText": "R6. Kiểm đầu cuối\nmerge, GHCR, deploy, rollback\nAi: Luong Chi Bach,\nClaude ghi kết quả",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "r6",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "r7",
   "type": "rectangle",
   "x": 1300,
   "y": 340,
   "width": 360,
   "height": 170,
   "angle": 0,
   "strokeColor": "#27ae60",
   "backgroundColor": "#d5f5e3",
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
   "seed": 456522923,
   "version": 1,
   "versionNonce": 683588664,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "f8bfa7cb"
    },
    {
     "type": "arrow",
     "id": "a-r6"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "f8bfa7cb",
   "type": "text",
   "x": 1364.8,
   "y": 395.0,
   "width": 230.39999999999998,
   "height": 60.0,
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
   "seed": 984916722,
   "version": 1,
   "versionNonce": 207794937,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "R7. Tài liệu, handoff\nC4 D15, DevOps, HO-M2-18\nAi: Claude",
   "originalText": "R7. Tài liệu, handoff\nC4 D15, DevOps, HO-M2-18\nAi: Claude",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "r7",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "a-r0",
   "type": "arrow",
   "x": 400,
   "y": 145,
   "width": 60,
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
   "seed": 41145201,
   "version": 1,
   "versionNonce": 601165716,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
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
   "startBinding": {
    "elementId": "r0",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "r1",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a-r4",
   "type": "arrow",
   "x": 400,
   "y": 425,
   "width": 60,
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
   "seed": 322022115,
   "version": 1,
   "versionNonce": 894787674,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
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
   "startBinding": {
    "elementId": "r4",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "r5",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a-r1",
   "type": "arrow",
   "x": 820,
   "y": 145,
   "width": 60,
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
   "seed": 1814221763,
   "version": 1,
   "versionNonce": 260988445,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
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
   "startBinding": {
    "elementId": "r1",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "r2",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a-r5",
   "type": "arrow",
   "x": 820,
   "y": 425,
   "width": 60,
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
   "seed": 1471303377,
   "version": 1,
   "versionNonce": 973715157,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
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
   "startBinding": {
    "elementId": "r5",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "r6",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a-r2",
   "type": "arrow",
   "x": 1240,
   "y": 145,
   "width": 60,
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
   "seed": 1708330134,
   "version": 1,
   "versionNonce": 775407952,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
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
   "startBinding": {
    "elementId": "r2",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "r3",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a-r6",
   "type": "arrow",
   "x": 1240,
   "y": 425,
   "width": 60,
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
   "seed": 998686361,
   "version": 1,
   "versionNonce": 527495445,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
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
   "startBinding": {
    "elementId": "r6",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "r7",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a-r3-r4",
   "type": "arrow",
   "x": 1480.0,
   "y": 230,
   "width": 1260.0,
   "height": 110,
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
   "seed": 876187897,
   "version": 1,
   "versionNonce": 627008624,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0
    ],
    [
     0.0,
     55
    ],
    [
     -1260.0,
     55
    ],
    [
     -1260.0,
     110
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "r3",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "r4",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "652f5552",
   "type": "text",
   "x": 740,
   "y": 255,
   "width": 302.4,
   "height": 17.5,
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
   "seed": 1539601273,
   "version": 1,
   "versionNonce": 1825530716,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "chờ bạn đồng ý rồi mới sang bước sau",
   "originalText": "chờ bạn đồng ý rồi mới sang bước sau",
   "fontSize": 14,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "middle",
   "baseline": 12,
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "a4097e08",
   "type": "text",
   "x": 40,
   "y": 540,
   "width": 1104.0,
   "height": 20.0,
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
   "seed": 440997266,
   "version": 1,
   "versionNonce": 303727297,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Cam: bạn làm trên GitHub hoặc Máy 3.   Xanh dương: Claude viết PR, bạn review và merge.   Xanh lá: kiểm và ghi lại.",
   "originalText": "Cam: bạn làm trên GitHub hoặc Máy 3.   Xanh dương: Claude viết PR, bạn review và merge.   Xanh lá: kiểm và ghi lại.",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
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