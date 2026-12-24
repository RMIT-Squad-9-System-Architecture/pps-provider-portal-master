---

excalidraw-plugin: parsed
excalidraw-autoexport: svg
tags: [excalidraw, planning, milestone-2, cicd, pps]
aliases: [Luồng CI/CD runner dự phòng]

---
==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'. For more info check in plugin settings under 'Saving'


# Excalidraw Data

## Text Elements
CI/CD của PP với runner dự phòng (PLAN-M2-18) ^e652314b

Biến PP_RUNNER của từng repo quyết định job chạy ở đâu; mọi bước sau đó giữ nguyên như PLAN-M2-07 ^70794a2c

PR hoặc merge
vào main
(13 repo PP) ^a9aec3e1

Biến repo
PP_RUNNER ^c3e9059a

Máy 3 (pp-m3-frontend) ^805d3531

Self-hosted runner
pp-m3-runner
[ARM64, mặc định] ^2f8773ad

provider-client, Caddy
(đang chạy như cũ) ^1d39fffe

GitHub-hosted
ubuntu-latest
[dự phòng] ^6bd5e6c4

CI: verify, test,
build image arm64 ^dc98afd6

GHCR
image :sha-xxxxxxx ^2c3099c8

pps-deploy
deploy.yml
(cùng runner) ^8f2cf207

Máy 1: services (trước) ^3329d954

Máy 2: services (sau Máy 1) ^2d12974d

Máy 3: provider-client ^1d70019b

Máy 4: gateway, discovery ^82e77b70

Máy 5: PMS (tag pms-v*) ^d6fd850f

Máy 6 (database), Kafka, Edge Proxy:
chạy tay theo guide, không qua CI ^39a2f918

mặc định ^a0e27e77

Máy 3 hỏng ^a3b2b2d3

merge main ^e242d729

dispatch ^8bb057d0

Nét liền: đường mặc định qua runner Máy 3.   Nét đứt: dự phòng, đổi PP_RUNNER về ubuntu-latest khi Máy 3 hỏng và quota GitHub còn. ^a4097e08

Runner trên Máy 3 build image ARM64 trực tiếp, không cần QEMU; job xếp hàng vì máy chỉ có 1 lõi. ^ce3f7d4c

%%
## Drawing
```json
{
 "type": "excalidraw",
 "version": 2,
 "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
 "elements": [
  {
   "id": "e652314b",
   "type": "text",
   "x": 40,
   "y": -90,
   "width": 756.0,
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
   "seed": 353568948,
   "version": 1,
   "versionNonce": 1670694930,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "CI/CD của PP với runner dự phòng (PLAN-M2-18)",
   "originalText": "CI/CD của PP với runner dự phòng (PLAN-M2-18)",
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
   "id": "70794a2c",
   "type": "text",
   "x": 40,
   "y": -45,
   "width": 931.1999999999999,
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
   "seed": 2055372597,
   "version": 1,
   "versionNonce": 735990609,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Biến PP_RUNNER của từng repo quyết định job chạy ở đâu; mọi bước sau đó giữ nguyên như PLAN-M2-07",
   "originalText": "Biến PP_RUNNER của từng repo quyết định job chạy ở đâu; mọi bước sau đó giữ nguyên như PLAN-M2-07",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "src",
   "type": "rectangle",
   "x": 40,
   "y": 60,
   "width": 240,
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
   "seed": 1104095697,
   "version": 1,
   "versionNonce": 1165149626,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "a9aec3e1"
    },
    {
     "type": "arrow",
     "id": "a-src-var"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "a9aec3e1",
   "type": "text",
   "x": 97.6,
   "y": 85.0,
   "width": 124.8,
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
   "seed": 435350475,
   "version": 1,
   "versionNonce": 330806098,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "PR hoặc merge\nvào main\n(13 repo PP)",
   "originalText": "PR hoặc merge\nvào main\n(13 repo PP)",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "src",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "var",
   "type": "diamond",
   "x": 340,
   "y": 45,
   "width": 220,
   "height": 140,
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
   "seed": 1669553973,
   "version": 1,
   "versionNonce": 476603496,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "c3e9059a"
    },
    {
     "type": "arrow",
     "id": "a-src-var"
    },
    {
     "type": "arrow",
     "id": "a-var-run"
    },
    {
     "type": "arrow",
     "id": "a-var-host"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "c3e9059a",
   "type": "text",
   "x": 406.8,
   "y": 95.0,
   "width": 86.39999999999999,
   "height": 40.0,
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
   "seed": 331067789,
   "version": 1,
   "versionNonce": 1663938514,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Biến repo\nPP_RUNNER",
   "originalText": "Biến repo\nPP_RUNNER",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "var",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "m3frame",
   "type": "rectangle",
   "x": 620,
   "y": 10,
   "width": 320,
   "height": 300,
   "angle": 0,
   "strokeColor": "#7f8c8d",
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
   "seed": 1110632593,
   "version": 1,
   "versionNonce": 1209116947,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "805d3531",
   "type": "text",
   "x": 640,
   "y": 20,
   "width": 211.2,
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
   "seed": 2000587305,
   "version": 1,
   "versionNonce": 211210478,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Máy 3 (pp-m3-frontend)",
   "originalText": "Máy 3 (pp-m3-frontend)",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "runner",
   "type": "rectangle",
   "x": 640,
   "y": 60,
   "width": 280,
   "height": 110,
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
   "seed": 1842999930,
   "version": 1,
   "versionNonce": 767496825,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "2f8773ad"
    },
    {
     "type": "arrow",
     "id": "a-var-run"
    },
    {
     "type": "arrow",
     "id": "a-run-ci"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "2f8773ad",
   "type": "text",
   "x": 693.6,
   "y": 85.0,
   "width": 172.79999999999998,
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
   "seed": 827172660,
   "version": 1,
   "versionNonce": 1728084459,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Self-hosted runner\npp-m3-runner\n[ARM64, mặc định]",
   "originalText": "Self-hosted runner\npp-m3-runner\n[ARM64, mặc định]",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "runner",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "fe",
   "type": "rectangle",
   "x": 640,
   "y": 200,
   "width": 280,
   "height": 80,
   "angle": 0,
   "strokeColor": "#7f8c8d",
   "backgroundColor": "#ecf0f1",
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
   "seed": 1873450030,
   "version": 1,
   "versionNonce": 1422299031,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "1d39fffe"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "1d39fffe",
   "type": "text",
   "x": 674.4,
   "y": 220.0,
   "width": 211.2,
   "height": 40.0,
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
   "seed": 1039135714,
   "version": 1,
   "versionNonce": 706043058,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "provider-client, Caddy\n(đang chạy như cũ)",
   "originalText": "provider-client, Caddy\n(đang chạy như cũ)",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "fe",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "hosted",
   "type": "rectangle",
   "x": 640,
   "y": 360,
   "width": 280,
   "height": 100,
   "angle": 0,
   "strokeColor": "#7f8c8d",
   "backgroundColor": "#ecf0f1",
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
   "seed": 2022181840,
   "version": 1,
   "versionNonce": 881772169,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "6bd5e6c4"
    },
    {
     "type": "arrow",
     "id": "a-var-host"
    },
    {
     "type": "arrow",
     "id": "a-host-ci"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "6bd5e6c4",
   "type": "text",
   "x": 717.6,
   "y": 380.0,
   "width": 124.8,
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
   "seed": 2038729945,
   "version": 1,
   "versionNonce": 947630004,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "GitHub-hosted\nubuntu-latest\n[dự phòng]",
   "originalText": "GitHub-hosted\nubuntu-latest\n[dự phòng]",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "hosted",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ci",
   "type": "rectangle",
   "x": 1000,
   "y": 60,
   "width": 280,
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
   "seed": 716306184,
   "version": 1,
   "versionNonce": 70033559,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "dc98afd6"
    },
    {
     "type": "arrow",
     "id": "a-run-ci"
    },
    {
     "type": "arrow",
     "id": "a-host-ci"
    },
    {
     "type": "arrow",
     "id": "a-ci-ghcr"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "dc98afd6",
   "type": "text",
   "x": 1058.4,
   "y": 95.0,
   "width": 163.2,
   "height": 40.0,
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
   "seed": 1123150416,
   "version": 1,
   "versionNonce": 1722997715,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "CI: verify, test,\nbuild image arm64",
   "originalText": "CI: verify, test,\nbuild image arm64",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "ci",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ghcr",
   "type": "rectangle",
   "x": 1380,
   "y": 60,
   "width": 240,
   "height": 110,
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
   "seed": 121218535,
   "version": 1,
   "versionNonce": 404806362,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "2c3099c8"
    },
    {
     "type": "arrow",
     "id": "a-ci-ghcr"
    },
    {
     "type": "arrow",
     "id": "a-ghcr-dep"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "2c3099c8",
   "type": "text",
   "x": 1413.6,
   "y": 95.0,
   "width": 172.79999999999998,
   "height": 40.0,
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
   "seed": 1344341472,
   "version": 1,
   "versionNonce": 1103889317,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "GHCR\nimage :sha-xxxxxxx",
   "originalText": "GHCR\nimage :sha-xxxxxxx",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "ghcr",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "deploy",
   "type": "rectangle",
   "x": 1720,
   "y": 60,
   "width": 280,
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
   "seed": 1443999300,
   "version": 1,
   "versionNonce": 308441727,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "8f2cf207"
    },
    {
     "type": "arrow",
     "id": "a-ghcr-dep"
    },
    {
     "type": "arrow",
     "id": "a-dep-m1"
    },
    {
     "type": "arrow",
     "id": "a-dep-m2"
    },
    {
     "type": "arrow",
     "id": "a-dep-m3"
    },
    {
     "type": "arrow",
     "id": "a-dep-m4"
    },
    {
     "type": "arrow",
     "id": "a-dep-m5"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "8f2cf207",
   "type": "text",
   "x": 1797.6,
   "y": 85.0,
   "width": 124.8,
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
   "seed": 194847589,
   "version": 1,
   "versionNonce": 1126400630,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "pps-deploy\ndeploy.yml\n(cùng runner)",
   "originalText": "pps-deploy\ndeploy.yml\n(cùng runner)",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "deploy",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "m1",
   "type": "rectangle",
   "x": 2100,
   "y": 20,
   "width": 300,
   "height": 64,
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
   "seed": 179858041,
   "version": 1,
   "versionNonce": 66847376,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "3329d954"
    },
    {
     "type": "arrow",
     "id": "a-dep-m1"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "3329d954",
   "type": "text",
   "x": 2139.6,
   "y": 42.0,
   "width": 220.79999999999998,
   "height": 20.0,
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
   "seed": 383563237,
   "version": 1,
   "versionNonce": 672731737,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Máy 1: services (trước)",
   "originalText": "Máy 1: services (trước)",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "m1",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "m2",
   "type": "rectangle",
   "x": 2100,
   "y": 104,
   "width": 300,
   "height": 64,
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
   "seed": 1946827172,
   "version": 1,
   "versionNonce": 766292914,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "2d12974d"
    },
    {
     "type": "arrow",
     "id": "a-dep-m2"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "2d12974d",
   "type": "text",
   "x": 2120.4,
   "y": 126.0,
   "width": 259.2,
   "height": 20.0,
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
   "seed": 798168158,
   "version": 1,
   "versionNonce": 2030032207,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Máy 2: services (sau Máy 1)",
   "originalText": "Máy 2: services (sau Máy 1)",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "m2",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "m3",
   "type": "rectangle",
   "x": 2100,
   "y": 188,
   "width": 300,
   "height": 64,
   "angle": 0,
   "strokeColor": "#27ae60",
   "backgroundColor": "#abebc6",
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
   "seed": 267259921,
   "version": 1,
   "versionNonce": 1619134641,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "1d70019b"
    },
    {
     "type": "arrow",
     "id": "a-dep-m3"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "1d70019b",
   "type": "text",
   "x": 2144.4,
   "y": 210.0,
   "width": 211.2,
   "height": 20.0,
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
   "seed": 1937185221,
   "version": 1,
   "versionNonce": 79939376,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Máy 3: provider-client",
   "originalText": "Máy 3: provider-client",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "m3",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "m4",
   "type": "rectangle",
   "x": 2100,
   "y": 272,
   "width": 300,
   "height": 64,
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
   "seed": 340715463,
   "version": 1,
   "versionNonce": 304197248,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "82e77b70"
    },
    {
     "type": "arrow",
     "id": "a-dep-m4"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "82e77b70",
   "type": "text",
   "x": 2130.0,
   "y": 294.0,
   "width": 240.0,
   "height": 20.0,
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
   "seed": 1436054172,
   "version": 1,
   "versionNonce": 2070479167,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Máy 4: gateway, discovery",
   "originalText": "Máy 4: gateway, discovery",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "m4",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "m5",
   "type": "rectangle",
   "x": 2100,
   "y": 356,
   "width": 300,
   "height": 64,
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
   "seed": 1651350611,
   "version": 1,
   "versionNonce": 582044777,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "d6fd850f"
    },
    {
     "type": "arrow",
     "id": "a-dep-m5"
    }
   ],
   "updated": 1766448000000,
   "link": null,
   "locked": false
  },
  {
   "id": "d6fd850f",
   "type": "text",
   "x": 2139.6,
   "y": 378.0,
   "width": 220.79999999999998,
   "height": 20.0,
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
   "seed": 1407314052,
   "version": 1,
   "versionNonce": 223495102,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Máy 5: PMS (tag pms-v*)",
   "originalText": "Máy 5: PMS (tag pms-v*)",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": "m5",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "39a2f918",
   "type": "text",
   "x": 2100,
   "y": 450,
   "width": 323.99999999999994,
   "height": 37.5,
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
   "seed": 582349147,
   "version": 1,
   "versionNonce": 1508709875,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Máy 6 (database), Kafka, Edge Proxy:\nchạy tay theo guide, không qua CI",
   "originalText": "Máy 6 (database), Kafka, Edge Proxy:\nchạy tay theo guide, không qua CI",
   "fontSize": 15,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "middle",
   "baseline": 13,
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "a-src-var",
   "type": "arrow",
   "x": 280,
   "y": 115,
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
   "seed": 300736317,
   "version": 1,
   "versionNonce": 895498315,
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
    "elementId": "src",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "var",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a-var-run",
   "type": "arrow",
   "x": 560,
   "y": 115,
   "width": 80,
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
   "seed": 1623029601,
   "version": 1,
   "versionNonce": 316290998,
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
     80,
     0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "var",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "runner",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a0e27e77",
   "type": "text",
   "x": 566,
   "y": 86,
   "width": 67.2,
   "height": 17.5,
   "angle": 0,
   "strokeColor": "#1E8449",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1646911377,
   "version": 1,
   "versionNonce": 1830742131,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "mặc định",
   "originalText": "mặc định",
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
   "id": "a-var-host",
   "type": "arrow",
   "x": 450,
   "y": 185,
   "width": 190,
   "height": 225,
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
   "seed": 193970570,
   "version": 1,
   "versionNonce": 219192730,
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
     0,
     225
    ],
    [
     190,
     225
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "var",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "hosted",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a3b2b2d3",
   "type": "text",
   "x": 462,
   "y": 380,
   "width": 84.0,
   "height": 17.5,
   "angle": 0,
   "strokeColor": "#922B21",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1442061195,
   "version": 1,
   "versionNonce": 65253867,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Máy 3 hỏng",
   "originalText": "Máy 3 hỏng",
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
   "id": "a-run-ci",
   "type": "arrow",
   "x": 920,
   "y": 115,
   "width": 80,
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
   "seed": 397100751,
   "version": 1,
   "versionNonce": 1667562212,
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
     80,
     0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "runner",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "ci",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a-host-ci",
   "type": "arrow",
   "x": 920,
   "y": 410,
   "width": 80,
   "height": 265,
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
   "seed": 621360627,
   "version": 1,
   "versionNonce": 1034907912,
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
     45,
     0
    ],
    [
     45,
     -265
    ],
    [
     80,
     -265
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "hosted",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "ci",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a-ci-ghcr",
   "type": "arrow",
   "x": 1280,
   "y": 115,
   "width": 100,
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
   "seed": 242492779,
   "version": 1,
   "versionNonce": 640100592,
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
     100,
     0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "ci",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "ghcr",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "e242d729",
   "type": "text",
   "x": 1290,
   "y": 86,
   "width": 84.0,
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
   "seed": 1928742958,
   "version": 1,
   "versionNonce": 82463463,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "merge main",
   "originalText": "merge main",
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
   "id": "a-ghcr-dep",
   "type": "arrow",
   "x": 1620,
   "y": 115,
   "width": 100,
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
   "seed": 1622980546,
   "version": 1,
   "versionNonce": 544874875,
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
     100,
     0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "ghcr",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "deploy",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "8bb057d0",
   "type": "text",
   "x": 1636,
   "y": 86,
   "width": 67.2,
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
   "seed": 483598422,
   "version": 1,
   "versionNonce": 933348369,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "dispatch",
   "originalText": "dispatch",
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
   "id": "a-dep-m1",
   "type": "arrow",
   "x": 2000,
   "y": 115,
   "width": 100,
   "height": 63,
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
   "seed": 597068692,
   "version": 1,
   "versionNonce": 1109425825,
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
     50,
     0
    ],
    [
     50,
     -63
    ],
    [
     100,
     -63
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "deploy",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "m1",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a-dep-m2",
   "type": "arrow",
   "x": 2000,
   "y": 115,
   "width": 100,
   "height": 21,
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
   "seed": 234077015,
   "version": 1,
   "versionNonce": 671068446,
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
     50,
     0
    ],
    [
     50,
     21
    ],
    [
     100,
     21
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "deploy",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "m2",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a-dep-m3",
   "type": "arrow",
   "x": 2000,
   "y": 115,
   "width": 100,
   "height": 105,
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
   "seed": 1834324361,
   "version": 1,
   "versionNonce": 335295908,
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
     50,
     0
    ],
    [
     50,
     105
    ],
    [
     100,
     105
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "deploy",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "m3",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a-dep-m4",
   "type": "arrow",
   "x": 2000,
   "y": 115,
   "width": 100,
   "height": 189,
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
   "seed": 721987601,
   "version": 1,
   "versionNonce": 2124336103,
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
     50,
     0
    ],
    [
     50,
     189
    ],
    [
     100,
     189
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "deploy",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "m4",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a-dep-m5",
   "type": "arrow",
   "x": 2000,
   "y": 115,
   "width": 100,
   "height": 273,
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
   "seed": 918785119,
   "version": 1,
   "versionNonce": 434884603,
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
     50,
     0
    ],
    [
     50,
     273
    ],
    [
     100,
     273
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "deploy",
    "focus": 0,
    "gap": 2
   },
   "endBinding": {
    "elementId": "m5",
    "focus": 0,
    "gap": 2
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "a4097e08",
   "type": "text",
   "x": 40,
   "y": 520,
   "width": 1248.0,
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
   "seed": 793414340,
   "version": 1,
   "versionNonce": 2123697691,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Nét liền: đường mặc định qua runner Máy 3.   Nét đứt: dự phòng, đổi PP_RUNNER về ubuntu-latest khi Máy 3 hỏng và quota GitHub còn.",
   "originalText": "Nét liền: đường mặc định qua runner Máy 3.   Nét đứt: dự phòng, đổi PP_RUNNER về ubuntu-latest khi Máy 3 hỏng và quota GitHub còn.",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "middle",
   "baseline": 14,
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ce3f7d4c",
   "type": "text",
   "x": 40,
   "y": 552,
   "width": 921.5999999999999,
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
   "seed": 1285388786,
   "version": 1,
   "versionNonce": 850681996,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1766448000000,
   "link": null,
   "locked": false,
   "text": "Runner trên Máy 3 build image ARM64 trực tiếp, không cần QEMU; job xếp hàng vì máy chỉ có 1 lõi.",
   "originalText": "Runner trên Máy 3 build image ARM64 trực tiếp, không cần QEMU; job xếp hàng vì máy chỉ có 1 lõi.",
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