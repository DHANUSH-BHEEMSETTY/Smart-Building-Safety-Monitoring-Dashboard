<div align="center">

# SmartBuildAI — Smart Building Safety Monitoring & Evacuation System

**A unified, real-time AI safety pipeline integrating fire/smoke detection, weapon & restricted-zone intrusion monitoring, Telegram alerting, and dynamic evacuation routing.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![YOLOv11](https://img.shields.io/badge/YOLOv11%20%7C%20YOLOv8-Ultralytics-00FFFF?style=for-the-badge)](https://docs.ultralytics.com/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![NetworkX](https://img.shields.io/badge/NetworkX-Dynamic%20Routing-2C3E50?style=for-the-badge)](https://networkx.org/)
[![Status](https://img.shields.io/badge/Status-Working%20Prototype-2EA44F?style=for-the-badge)](#-project-status)
[![Paper](https://img.shields.io/badge/Research%20Paper-In%20Preparation-F59E0B?style=for-the-badge)](#-research-paper)

[Overview](#-overview) · [Architecture](#-system-architecture) · [Key Features](#-key-features) · [Benchmarks](#-model-benchmarks) · [Quick Start](#-quick-start) · [API](#-api-reference) · [Repository Structure](#-repository-structure) · [Research Paper](#-research-paper)

</div>

---

## 📌 Project Status

- **Problem Statement:** Solved — End-to-end working prototype integrating multi-hazard computer vision, temporal false-alarm suppression, real-time alerting, and dynamic graph-based evacuation planning.
- **Prototype:** Fully runnable locally via FastAPI + Streamlit with trained weights included in `models/`.
- **Research Paper:** Manuscript drafted in IEEE Access format (`docs/paper/`), currently **in preparation / unpublished**.

---

## 🎯 Overview

Conventional building safety systems operate in isolated silos — fire alarms, CCTV feeds, and static exit signs do not communicate with each other. During emergencies, delayed verification and blocked exits cost critical response time.

**SmartBuildAI** unifies these layers into a single automated pipeline:

1. **Detects** fire/smoke hazards, visible weapons (`gun`, `knife`), and after-hours restricted-zone intrusions in real time.
2. **Filters** false alarms using multi-frame temporal persistence (`FireAlertManager`) and a 6-class distractor-aware weapon detector (`card`, `bill`, `smartphone`, `purse` vs. `gun`, `knife`).
3. **Dispatches** instant, rate-limited incident alerts to security personnel via the **Telegram Bot API**.
4. **Reroutes** occupants around confirmed hazard zones using **NetworkX** weighted graph pathfinding (Dijkstra / A*) with visual floor-plan overlays.

---

## 🏗 System Architecture

```mermaid
flowchart LR
    subgraph Input["🎥 Video Input Layer"]
        A1[Live Webcam / CCTV]
        A2[Uploaded Video File]
        A3[Preset Demo Feeds]
    end

    subgraph API["⚡ FastAPI Backend (backend/main.py)"]
        B1["/analyze-frame"]
        B2["/evacuation-route"]
        B3["/health & /reset"]
    end

    subgraph Vision["🧠 Detection & Reasoning Modules"]
        C1["Fire / Smoke Detection\n(YOLOv11n + FireAlertManager)"]
        C2["Weapon Detection\n(YOLOv8s 6-Class + YOLOv11n)"]
        C3["Intrusion Detection\n(YOLOv8n COCO + Zone Rules)"]
    end

    subgraph Response["🚨 Automated Response Layer"]
        D1["Telegram Bot Alerts\n(Rate-Limited Dispatch)"]
        D2["NetworkX Graph Routing\n(Hazard Node Blocking)"]
    end

    subgraph UI["🖥️ Streamlit Dashboard (dashboard/app.py)"]
        E1[Live Annotated Stream]
        E2[Alert Feed & Status]
        E3[Dynamic Floor-Plan Map]
    end

    Input --> B1
    B1 --> C1
    B1 --> C2
    B1 --> C3
    C1 & C2 & C3 --> D1
    C1 --> B2 --> D2
    D1 & D2 & Vision --> UI
```

---

## ✨ Key Features

| Module | Capability | Core Technology |
|---|---|---|
| 🔥 **Fire & Smoke Detection** | Detects `smoke` and `fire` with multi-frame temporal persistence to suppress flicker/glare false alarms | Fine-tuned YOLOv11n (`yolo11n_fire_smoke_best.pt`) |
| 🔫 **Weapon Detection** | Identifies `gun` and `knife` while distinguishing everyday handheld distractors (`card`, `bill`, `smartphone`, `purse`) | YOLOv8s 6-class (`yolov8s_weapon_detector_best.pt`) + YOLOv11n (`yolo11n_weapon_best.pt`) |
| 🚧 **Restricted-Zone Rules** | Flags unauthorized persons inside configured polygon zones during restricted hours | YOLOv8n (`yolov8n.pt`) + `zone_config.json` |
| 🗺️ **Dynamic Evacuation Routing** | Models floor plan as a graph, blocks active hazard nodes, and computes shortest safe escape routes | `NetworkX` + `Matplotlib` |
| 📲 **Real-Time Alert Dispatch** | Sends structured, rate-limited emergency alerts directly to Telegram | Telegram Bot API + `python-dotenv` |
| 📊 **Interactive Dashboard** | Supports webcam, video upload, presets, live alert cards, and route visualization | `Streamlit` + `FastAPI` |

<details>
<summary><b>🔬 Deep Dive: Temporal False-Alarm Suppression (FireAlertManager)</b></summary>

Instead of triggering emergency evacuation on a single noisy frame (e.g., lighter flicker or warm glare), `modules/fire_detection/inference.py` classifies detections across three severity tiers:
- **`NORMAL`**: No sustained hazard detected.
- **`MINOR_LOW_SEVERITY`**: Transient or small-area detection — logged for review without raising an alarm.
- **`FULL_ALERT`**: Escalates to Telegram dispatch and evacuation rerouting when either:
  - Large flame coverage is detected immediately (instant outbreak threshold), **or**
  - Detections persist across consecutive frames in the sliding window.

Run the automated 4-scenario verification suite anytime:
```bash
python modules/fire_detection/test_filter.py
```
</details>

<details>
<summary><b>🛡️ Deep Dive: Restricted Zones & After-Hours Policy</b></summary>

Zones are defined using normalized polygon coordinates in [`modules/suspicious_activity/zone_config.json`](modules/suspicious_activity/zone_config.json), making them resolution-independent:

- **Zone A — Server Room:** Restricted `21:00 – 06:00`
- **Zone B — Lobby After Hours:** Restricted `23:00 – 05:00`

Person bounding boxes detected by COCO-pretrained `yolov8n.pt` are checked against active zone polygons and timestamps by `modules/suspicious_activity/rules.py`.
</details>

---

## 📈 Model Benchmarks

Both primary YOLOv11n models were trained on Kaggle (dual NVIDIA Tesla T4 GPUs, 30 epochs, 640×640 resolution). Detailed screening comparisons are available in [`docs/MODEL_COMPARISON.md`](docs/MODEL_COMPARISON.md) and [`models/README.md`](models/README.md).

| Task | Architecture | Dataset | mAP@50 | mAP@50-95 | Precision | Recall | Latency |
|---|---|---|---|---|---|---|---|
| **Smoke & Fire** | YOLOv11n | `sayedgamal99/smoke-fire-detection-yolo` | **74.78%** | **42.83%** | **74.30%** | **68.21%** | **19.24 ms** (~52 FPS) |
| **Weapon Detection** | YOLOv11n | `alinoorqureshi/weapon-detection-yolo-optimized` | **77.43%** | **46.86%** | **83.67%** | **69.12%** | **19.40 ms** (~51.5 FPS) |

> **Datasets:** Raw datasets are excluded from the repository to keep it lightweight. You can download them from Kaggle:
> - Fire & Smoke: [smoke-fire-detection-yolo](https://www.kaggle.com/datasets/sayedgamal99/smoke-fire-detection-yolo)
> - Weapon Detection: [weapon-detection-yolo-optimized](https://www.kaggle.com/datasets/alinoorqureshi/weapon-detection-yolo-optimized)

---

## 🚀 Quick Start

### 1. Clone & Install Dependencies
```bash
git clone https://github.com/DHANUSH-BHEEMSETTY/Smart-Building-Safety-Monitoring-Dashboard.git
cd Smart-Building-Safety-Monitoring-Dashboard
python -m venv venv

# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Configure Telegram Alerts (Optional)
Copy `.env.example` to `.env` and add your credentials:
```env
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here
```

### 3. Launch the Backend & Dashboard

**Terminal 1 — FastAPI Backend**
```bash
uvicorn backend.main:app --reload --port 8000
```
Interactive Swagger API docs: `http://localhost:8000/docs`

**Terminal 2 — Streamlit Dashboard**
```bash
streamlit run dashboard/app.py
```
Dashboard UI: `http://localhost:8501`

### 4. Verify Core Logic
```bash
python modules/fire_detection/test_filter.py
```

---

## 🔌 API Reference

<details>
<summary><b>Click to expand FastAPI endpoints (<code>backend/main.py</code>)</b></summary>

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Service welcome & metadata |
| `GET` | `/health` | Backend health check |
| `POST` | `/reset` | Resets temporal alert managers & Telegram rate limits |
| `POST` | `/analyze-frame` | Runs fire/smoke, weapon, and restricted-zone intrusion inference on an image frame |
| `POST` | `/evacuation-route` | Computes & returns a hazard-avoiding evacuation route diagram |

</details>

---

## 📂 Repository Structure

```text
capstone/
├── backend/
│   └── main.py                         # FastAPI orchestration server
├── dashboard/
│   ├── app.py                          # Streamlit real-time monitoring UI
│   └── .streamlit/config.toml          # Dashboard theme configuration
├── modules/
│   ├── fire_detection/                 # YOLOv11n fire/smoke inference, filter & tests
│   ├── suspicious_activity/            # Weapon detector, person detection & zone rules
│   ├── evacuation_routing/             # NetworkX floor-plan graph & route visuals
│   └── notifications/                  # Rate-limited Telegram alert dispatcher
├── models/
│   ├── yolo11n_fire_smoke_best.pt      # Fine-tuned YOLOv11n fire/smoke weights
│   ├── yolo11n_weapon_best.pt          # Fine-tuned YOLOv11n weapon weights
│   ├── yolov8s_weapon_detector_best.pt # Fine-tuned YOLOv8s 6-class weapon/distractor weights
│   └── README.md                       # Model card & benchmark details
├── docs/
│   ├── paper/                          # Research paper (LaTeX source, figures, draft PDF — unpublished)
│   ├── reports/                        # Final capstone report & scoping document
│   ├── MODEL_COMPARISON.md             # Screening vs. fine-tuning benchmarks
│   ├── RESULTS_LEDGER.md               # Verified experimental ledger
│   ├── LITERATURE_TABLE.md             # Related work synthesis
│   └── ...                             # Reviews, progress reports & audit logs
├── yolov8n.pt                          # COCO pretrained weights for person detection
├── yolo-v11-fully-trained.ipynb        # 30-epoch Fire/Smoke training notebook
├── yolov11-weapon-detection.ipynb      # 30-epoch Weapon training notebook
├── yolo-weapon-detection-training.ipynb# 6-class weapon + distractor training notebook
├── kaggle_notebook.ipynb               # Kaggle benchmarking notebook
├── data.yaml / weapon_data.yaml        # Dataset configuration manifests
├── .env.example                        # Environment variable template
└── requirements.txt                    # Python dependencies
```

---

## 📄 Research Paper

A companion research manuscript describing the SmartBuildAI architecture, multi-frame false-alarm suppression, distractor-aware weapon detection, and dynamic evacuation routing is **currently in preparation (not yet published)**.

All manuscript sources, IEEE Access templates, figures, bibliography, and draft artifacts are maintained in [`docs/paper/`](docs/paper/).

---

## 👤 Author

**Dhanush Bheemsetty**  
GitHub: [@DHANUSH-BHEEMSETTY](https://github.com/DHANUSH-BHEEMSETTY)

---

<div align="center">
  <sub>Built as a Final-Year Capstone Project · SmartBuildAI Prototype</sub>
</div>
