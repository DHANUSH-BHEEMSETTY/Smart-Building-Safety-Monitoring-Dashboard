# INTAKE AND AUDIT REPORT: SMART BUILDING SAFETY MONITORING DASHBOARD

**Document Version:** 1.0  
**Date of Audit:** October 23, 2026  
**Auditor:** Research-Writing Assistant (Capstone Pair Programming)  
**Project Team:** B. Mahitha (23BCE9076), B. Dhanush (23BCE9640), O. Mounika (23BCE20018), E. Veda Sree (23BCE7084)  
**Faculty Project Guide:** Mr. Kandru Lakshmi Sai Praneeth, VIT-AP University  
**Audit Purpose:** Stage 0 exhaustive repository audit to establish baseline truth across data, models, logs, and code prior to paper planning and authoring.

---

## 1. System Overview and Repository Inventory

The repository comprises an integrated multi-hazard indoor safety monitoring framework combining computer vision models (fire, smoke, weapons, human presence), rule-based spatial and temporal filters, graph-based evacuation pathfinding, an asynchronous FastAPI backend, a Telegram notification dispatcher, and a Streamlit dashboard.

### 1.1 Directory Structure and Key Artifacts

```
capstone/
├── backend/
│   ├── main.py                     # FastAPI REST service (POST /analyze-frame, POST /evacuation-route)
│   └── ...
├── dashboard/
│   └── app.py                      # Streamlit real-time monitoring console
├── data/
│   ├── fire_dataset/               # Local subset of Sayed Gamal fire/smoke data (train, val, test)
│   ├── test_distractors/           # 4 physical distractor images (bill, card, purse, smartphone)
│   └── test_weapons/               # 10 physical weapon images (5 guns, 5 knives)
├── docs/
│   ├── CLAIMS_REGISTER.md          # 167 numbered empirical claims mapped to main.tex
│   ├── LITERATURE_TABLE.md         # Matrix of 30 surveyed peer-reviewed studies
│   ├── PAPER_AUDIT.md              # Historical compliance audit
│   ├── REFERENCES.bib              # BibTeX database of verified literature
│   ├── RESULTS_LEDGER.md           # Master markdown ledger of 315 verified results
│   ├── results_ledger.csv          # Structured CSV representation (RES-001 to RES-315)
│   ├── Review_1_Presentation.md    # Initial scoping document
│   ├── Review_2_Progress_Report.md # Review 2 presentation notes and metrics
│   ├── Review_2_Presentation.md    # Review 2 slide deck content
│   └── WRITING_LOG.md              # Detailed research-writing audit log
├── models/
│   ├── yolo11n_fire_smoke_best.pt  # Fine-tuned 30-epoch YOLO11n fire/smoke weights (5.45 MB)
│   └── yolo11n_weapon_best.pt      # Fine-tuned 30-epoch YOLO11n weapon weights (5.47 MB)
├── modules/
│   ├── fire_detection/
│   │   └── inference.py            # Fire/smoke inference, FireAlertManager, chrominance/texture filters
│   ├── suspicious_activity/
│   │   ├── detection.py            # Person detection, weapon detection, WeaponAlertManager
│   │   └── rules.py                # Foot-point projection, Jordan curve ray-casting, curfew manager
│   ├── evacuation_routing/
│   │   └── floor_plan.py           # NetworkX topological graph, Dijkstra pathfinder, PNG renderer
│   └── notifications/
│       └── telegram_notifier.py    # Telegram Bot API client with 60 s rate-limit cooldown
├── runs/
│   ├── detect/
│   │   ├── fire_test_eval/         # Ultralytics validation run on local test split
│   │   └── weapon_detector/        # Local 30-epoch fine-tuning run for 6-class YOLOv8s
│   ├── yolo11n_30ep/               # Local training run outputs
│   └── yolo11n_weapon/             # Local weapon training outputs
├── scratch/
│   ├── ablate_false_alarm_filters.py # Ablation harness for video false-alarm filters
│   ├── benchmark_cpu_latency.py    # CPU latency profiler across 200 frames
│   ├── full_regression_pass.py     # End-to-end 12-test validation suite
│   ├── rerun_14_image_test.py      # Benchmark runner on 14 fixed test images
│   ├── rerun_test_eval.py          # Ultralytics re-evaluation harness for fire test split
│   └── test_video_2_pipeline.py    # Multi-event video timeline verification script
├── kaggle_notebook.ipynb           # 15-epoch 4-model screening on dual Tesla T4 GPUs
├── yolo-v11-fully-trained.ipynb    # 30-epoch production fire/smoke training on dual Tesla T4s
├── yolov11-weapon-detection.ipynb  # 30-epoch production weapon training on dual Tesla T4s
├── yolo-weapon-detection-training.ipynb # 70-epoch 6-class YOLOv8s weapon training on dual Tesla T4s
├── testing video.mp4               # Runway Gen-2 AI-generated fire video (5.17 s, 124 frames)
└── testing video 2.mp4             # Staged multi-event demonstration video (10.00 s, 240 frames)
```

---

## 2. What Exists (Empirical Evidence, Files, and Features)

### 2.1 Empirical Results and Datasets
1. **Architectural Screening Benchmark (15 Epochs, Dual Tesla T4 GPUs):**
   - Source: `kaggle_notebook.ipynb` Cells 3–6; `docs/results_ledger.csv` (`RES-001` through `RES-074`).
   - Evaluated on Sayed Gamal validation partition (3,094 images, 3,917 instances).
   - Models evaluated:
     - YOLOv8n: 3,006,038 params; 8.1 GFLOPs; 2.2 ms GPU latency; val mAP@50 = 0.7089; val mAP@50-95 = 0.4017; train time = 0.522 h.
     - YOLO11n: 2,582,542 params; 6.4 GFLOPs; 2.3 ms GPU latency; val mAP@50 = 0.7073; val mAP@50-95 = 0.3976; train time = 0.558 h.
     - YOLO26n: 2,375,226 params; 5.3 GFLOPs; 2.1 ms GPU latency; val mAP@50 = 0.6804; val mAP@50-95 = 0.3813; train time = 0.636 h.
     - RT-DETR-L: 31,987,850 params; 105.3 GFLOPs; 37.4 ms GPU latency; val mAP@50 = 0.7059; val mAP@50-95 = 0.3931; train time = 2.464 h.
2. **Production 30-Epoch Fire/Smoke Model (YOLO11n):**
   - Source: `yolo-v11-fully-trained.ipynb` Cells 5–6; `docs/results_ledger.csv` (`RES-075` through `RES-102`).
   - Trained on 14,122 images for 30 epochs (3,770.86 s = 1.047 h) on dual Tesla T4 GPUs.
   - Validation performance on `best.pt` (3,094 images, 3,917 instances): Precision = 0.7430, Recall = 0.6821, mAP@50 = 0.7478, mAP@50-95 = 0.4283.
   - Class-specific validation: `smoke` (1,751 instances) mAP@50 = 0.8070, mAP@50-95 = 0.4950; `fire` (2,166 instances) mAP@50 = 0.6890, mAP@50-95 = 0.3610.
3. **Production 30-Epoch Binary Weapon Model (YOLO11n):**
   - Source: `yolov11-weapon-detection.ipynb` Cells 4–5; `docs/results_ledger.csv` (`RES-103` through `RES-133`).
   - Trained on 16,840 images for 30 epochs (5,142.98 s = 1.428 h) on dual Tesla T4 GPUs.
   - Validation performance on `best.pt` (4,544 images, 5,935 instances): Precision = 0.8370, Recall = 0.6910, mAP@50 = 0.7743, mAP@50-95 = 0.4686. All 5,935 instances labeled exclusively under `gun`.
4. **Six-Class Anti-Distractor Models (YOLOv8s):**
   - Kaggle 70-epoch run (`yolo-weapon-detection-training.ipynb` Cell 6): trained on 11,747 images, validated on 2,383 images across 6 classes (`gun`, `knife`, `card`, `bill`, `smartphone`, `purse`). Validation mAP@50 = 0.8320, knife mAP@50 = 0.9740, gun mAP@50 = 0.5960.
   - Local 30-epoch fine-tuning run (`runs/detect/weapon_detector/`): trained on 36 images, validated on 20 instances across 19 files. Validation mAP@50 = 0.9747, mAP@50-95 = 0.8562; gun = 0.9550, knife = 0.9133, distractors = 0.9950.
5. **Fixed Real-World 14-Image Test Benchmark:**
   - Source: `scratch/fixed_test_results.json`, `scratch/rerun_14_image_test.py`, `docs/results_ledger.csv` (`RES-295` through `RES-315`).
   - Evaluated under threshold $\tau = 0.25$:
     - Guns (5 images): 5 of 5 detected by 6-class YOLOv8s (100.0%); solo YOLO11n detected 4 of 5 (80.0%, missed `gun_2.jpg`).
     - Knives (5 images): 5 of 5 detected by 6-class YOLOv8s (100.0%); solo YOLO11n detected 0 of 5 (0.0%, misclassified all knives as guns).
     - Distractors (4 images): 4 of 4 suppressed by ensemble (100.0% false-alarm elimination).
     - Overall weapon verification: 10 of 10 (95% Clopper-Pearson CI: [69.15%, 100.00%]).
     - Distractor suppression: 4 of 4 (95% Clopper-Pearson CI: [39.76%, 100.00%]).
6. **False-Alarm Video Filter Ablations:**
   - Source: `scratch/ablation_results.json`, `scratch/ablate_false_alarm_filters.py`, `docs/results_ledger.csv` (`RES-277` through `RES-294`).
   - In `testing video 2.mp4` (240 frames, 10.0 s):
     - Condition A (Raw detection, $\tau = 0.35$): 13 alert frames, first alert at 1.00 s (Frame 24), 1 premature false weapon alarm caused by actor reaching into pocket.
     - Condition B (Temporal persistence, $K = 3, N = 6$): 13 alert frames, first alert at 3.38 s (Frame 81), 0 false alarms (transient reach filtered).
     - Condition C (Full pipeline): 13 alert frames, first alert at 3.38 s, 0 false alarms.
   - In `testing video.mp4` (124 frames, 5.17 s):
     - Condition A (Raw): 6 alert frames, first alert at 3.75 s (Frame 90).
     - Condition C (Full pipeline): 2 alert frames, first alert at 4.79 s (Frame 115), introducing 1.04 s optical verification delay.
7. **Multi-Event Video Timeline Progression:**
   - Source: `scratch/test_video_2_pipeline.py`, `docs/results_ledger.csv` (`RES-224` through `RES-229`).
   - Frame 21 (00:00.8 s): Suspicious activity perimeter breach verified and dispatched.
   - Frame 24 (00:01.0 s): Transient pocket reach filtered by `WeaponAlertManager`.
   - Frame 84 (00:03.5 s): Firearm drawn and confirmed; verified weapon alert dispatched.
   - Notification count: Exactly 1 suspicious activity alert, exactly 1 weapon alert, 0 duplicate alert spam.
8. **Inference Latency and Edge CPU Profiling (Intel Core i5-12500H):**
   - Source: `scratch/cpu_latency_results.json`, `scratch/benchmark_cpu_latency.py`, `docs/results_ledger.csv` (`RES-260` through `RES-276`).
   - Measured across 200 consecutive frames:
     - Fire YOLO11n: Mean 46.58 ms (21.47 FPS), Median 44.48 ms, P95 51.15 ms.
     - Weapon YOLO11n: Mean 46.54 ms (21.49 FPS), Median 44.55 ms, P95 51.43 ms.
     - Weapon YOLOv8s (6-class): Mean 81.77 ms (12.23 FPS), Median 76.54 ms, P95 93.27 ms.
     - Person YOLOv8n: Mean 44.80 ms (22.32 FPS), Median 42.71 ms, P95 49.50 ms.
     - Optical chrominance filter: Mean 1.85 ms (> 500 FPS).
     - Zone ray-casting: Mean 0.12 ms (> 5,000 FPS).
     - Dynamic Dijkstra pathfinder: Mean 0.18 ms (> 5,000 FPS).
     - Full sequential pipeline (all 4 models + filters in single thread): Mean 268.44 ms (3.73 FPS), Median 253.12 ms, P95 300.57 ms, P99 329.80 ms.
9. **Full Automated Regression Pass:**
   - Source: `scratch/full_regression_pass.py`, `docs/results_ledger.csv` (`RES-223`, `RES-230`, `RES-231`).
   - 12 of 12 test assertions passed (100.0% pass rate).
   - Generates dynamic path avoiding fire in Room 102 (`['102', 'Lobby', 'Exit-2']`).
   - Renders annotated floor-plan PNG image (94,101 bytes).

### 2.2 Implemented Codebase Features
- **Fire & Smoke Guardians (`modules/fire_detection/inference.py`):**
  - `detect_fire_raw`: human clothing IoU overlap rejection ($\tau_{\text{clothing}} = 0.40$ IoA).
  - `validate_flame_chrominance`: RGB channel dominance ($R > G > B$), HSV bounds ($H \in [0^\circ, 60^\circ] \cup [340^\circ, 360^\circ]$, $S \ge 0.40$, $V \ge 0.50$), flame density $\Phi \ge 0.15$.
  - `validate_smoke_region`: grayscale Laplacian texture variance $\sigma_{\text{Laplace}}^2 < 100.0$.
  - `FireAlertManager`: sliding window $N = 10$, alert threshold $K = 4$, instant outbreak threshold $A_{\text{outbreak}} \ge 2.0\%$ screen area.
- **Suspicious Activity & Weapon Detection (`modules/suspicious_activity/`):**
  - `rules.py`: foot-point projection $P_{\text{foot}} = ((x_1 + x_2)/2, y_2)$; non-convex zone containment via `cv2.pointPolygonTest` (Jordan curve ray-casting); curfew schedule validation (`is_time_restricted`).
  - `detection.py`: `detect_weapon` ensembled with 6-class YOLOv8s head; handheld distractor suppression ($\text{IoU} \ge 0.30$, ratio 0.75); `WeaponAlertManager` sliding window $N = 6$, alert threshold $K = 3$.
- **Dynamic Evacuation Routing (`modules/evacuation_routing/floor_plan.py`):**
  - Undirected topological graph $G = (V, E, W)$ with 8 nodes (`101`, `102`, `103`, `Corridor-1`, `Corridor-2`, `Lobby`, `Exit-1`, `Exit-2`).
  - Edge pruning upon hazard detection ($E' = E \setminus \{(u,v) \mid u=v_{\text{hazard}} \lor v=v_{\text{hazard}}\}$); proximity penalty $\kappa_{\text{smoke}}$ applied to adjacent corridors.
  - Shortest safe path via NetworkX Dijkstra (`nx.dijkstra_path`); vector graphic rendering (`plot_floor_plan`).
- **Telemetry & Dispatcher (`modules/notifications/telegram_notifier.py`, `backend/main.py`):**
  - FastAPI REST service with endpoints `POST /analyze-frame` and `POST /evacuation-route`.
  - Telegram alert dispatcher (`send_telegram_alert`) transmitting threat level, camera ID, room location, timestamps, annotated frame snapshots, and rerouted evacuation maps.
  - Duplicate suppression cooldown enforced by `RATE_LIMIT_SECONDS = 60` s.

---

## 3. What is Missing or Untraceable

The following items were identified in slide decks, review reports, or user requests as either missing from repository code, untraceable in logs, or absent from local storage:

### 3.1 Cloud Datasets (Unmeasured Locally)
1. **Sayed Gamal Full Test Split (4,306 Images):**
   - The full 4,306 test split of the Sayed Gamal fire dataset resides exclusively on remote Kaggle cloud storage (`/kaggle/input/...`).
   - Only a local test directory with 2,422 evaluated images exists in `data/fire_dataset/fire_smoke/test/images`.
   - The remote 4,306 test split was never downloaded into the local repository and was **not measured locally**.
2. **Ali Noor Qureshi Weapon Test Split (2,272 Images):**
   - The test partition of `alinoorqureshi/weapon-detection-yolo-optimized` (2,272 images) resides exclusively on Kaggle cloud storage.
   - No local directory containing these 2,272 images exists. Evaluation on this split is **not measured locally**.

### 3.2 Features Claimed in Prior Presentations but Unimplemented
1. **WebSocket Real-Time Dispatch Server:**
   - Review 2 slides asserted a "WebSocket server with dispatch latency within 30 ms".
   - *Code Audit:* `backend/main.py` contains zero WebSocket endpoints. It implements purely standard HTTP REST endpoints (`POST /analyze-frame`, `POST /evacuation-route`). The WebSocket feature is **not implemented**.
2. **Facial Recognition / Biometric Authorization:**
   - The project brief states: "no face recognition (every person is treated as unknown)".
   - *Code Audit:* Fully confirmed. Human detection relies strictly on COCO class 0 (`person`). The system cannot distinguish authorized employees from unauthorized intruders except via curfew schedules.
3. **Multi-Story / 3D Non-Planar Evacuation Routing:**
   - Graph routing is strictly 2D on a simplified 8-node institutional layout. Vertical stairwell congestion, crowd stampede fluid dynamics, and 3D Building Information Models (BIM) are **not implemented**.

### 3.3 Unmeasured Performance Claims
1. **Telegram Network Latency ("within 1.2 s"):**
   - Claimed in early slides as "alerts dispatched within 1.2 s".
   - *Audit:* No benchmark script exists in the repository to measure Telegram Bot API network round-trip time. Network latency depends on external public internet routing and is **unmeasured**.
2. **Slide Deck CPU Latency Claims:**
   - Review 2 slides reported: YOLOv8n CPU latency = 18.50 ms; RT-DETR-L CPU latency = 184.60 ms; Evacuation route plotting = 45 ms; FastAPI REST endpoint latency < 25 ms.
   - *Audit:* No benchmark execution scripts or logs exist in the repository for these four numbers. They are **untraceable / not measured**. (Our empirical benchmark measured YOLOv8n person at 44.80 ms, Dijkstra pathfinding at 0.18 ms, and full sequential loop at 268.44 ms on an i5-12500H CPU).

---

## 4. Contradictions Between Sources

Our audit identified seven specific contradictions between different project artifacts, logs, and reports:

### Contradiction 1: Real-World Weapon Recall (4/5 vs 5/5; 0/5 vs 5/5 for Knives)
- **The Contradiction:** Early project notes and Review 2 slides reported weapon detection recall of 80% (4 of 5), while later test scripts (`scratch/fixed_test_results.json`) reported 100% (5 of 5 guns, 5 of 5 knives).
- **Resolution & Ground Truth:**
  - Solo binary YOLO11n evaluated on `data/test_weapons/` detects 4 of 5 guns (80.0%) because `gun_2.jpg` produces zero detections above threshold (`RES-179`).
  - Furthermore, solo YOLO11n achieves 0 of 5 knife recall (0.0%, `RES-307`) because all five knives are misclassified as firearms due to zero knife labels in the training dataset.
  - When ensembled with the secondary six-class YOLOv8s discriminator (`runs/detect/weapon_detector/`), `gun_2.jpg` is detected at 0.857 confidence, and all five knives are correctly classified as `knife`, yielding 5 of 5 gun recall (100.0%, `RES-308`) and 5 of 5 knife recall (100.0%, `RES-309`).
  - *Source of Confusion:* Earlier slides reported solo YOLO11n performance without distinguishing it from the ensembled pipeline.

### Contradiction 2: Fire/Smoke Test AP vs. Validation AP (0.0147 vs. 0.8070)
- **The Contradiction:** Validation mAP@50 for `smoke` on `best.pt` was 0.8070 (Cell 6 of `yolo-v11-fully-trained.ipynb`), whereas held-out test split evaluation (`scratch/fire_test_eval.json`) yielded a smoke test AP@50 of only 0.0147.
- **Resolution & Ground Truth:**
  - This is an authentic empirical result caused by two severe data distribution issues during local evaluation:
    1. 844 test images were ignored by Ultralytics because labels contained class index 2 (a 3-class format mismatch from an external Roboflow export).
    2. Local configuration files inverted class indexing (`names: ['fire', 'smoke']` in `data.yaml` vs. `{0: 'smoke', 1: 'fire'}` in model weights).
  - Rather than concealing this discrepancy, it must be reported openly as an empirical negative result and label distribution failure.

### Contradiction 3: Validation Image Count in Sayed Gamal Split (3,099 vs. 3,094)
- **The Contradiction:** The dataset split summary reports 3,099 validation images, but Ultralytics validation logs consistently report 3,094 images and 3,917 instances.
- **Resolution & Ground Truth:**
  - Both numbers are correct. Exactly 5 images in the validation partition contain zero bounding boxes (unlabeled background images). Ultralytics evaluates 3,094 images with positive annotations. Both figures are logged and explained.

### Contradiction 4: Weapon Training Setup (2-Class vs. 6-Class in Kaggle Run)
- **The Contradiction:** `docs/RESULTS_LEDGER.md` lines 201–206 previously described the 70-epoch Kaggle run as "Kaggle 2-Class Weapon", yet tripwire values specified mAP@50 = 0.832, knife = 0.974, gun = 0.596.
- **Resolution & Ground Truth:**
  - Inspection of `yolo-weapon-detection-training.ipynb` Cell 6 revealed that the notebook was actually trained across 70 epochs on 6 classes (`gun`, `knife`, `card`, `bill`, `smartphone`, `purse`). The ledger description was mislabeled and has been corrected.

### Contradiction 5: Parameter Threshold Divergence Across Modules
- **The Contradiction:** Different files specify divergent confidence and IoU thresholds for weapon detection:
  - Detection confidence: `modules/suspicious_activity/detection.py` uses 0.35; `WeaponAlertManager` uses 0.40; `scratch/run_fixed_weapons_and_distractors.py` benchmarked at 0.25.
  - Distractor suppression IoU: Table 2 lists $\text{IoU} \ge 0.30$; detection code contains `iou_threshold = 0.40`.
- **Resolution & Ground Truth:**
  - In `detection.py`, candidate proposals are filtered at 0.35, but the fixed 14-image benchmark explicitly swept down to 0.25 to evaluate sensitivity. All parameter tables in documentation must state the exact function and file where each threshold applies.

### Contradiction 6: In-Sample Overlap of Curated Weapon Test Images
- **The Contradiction:** Project reports described the 14 real test images as an "independent out-of-distribution real-world benchmark".
- **Resolution & Ground Truth:**
  - SHA-256 hash auditing revealed that the 10 weapon test images in `data/test_weapons/` have exact byte-for-byte duplicates in `scratch/merged_weapon_dataset/train/` and `val/` used to fine-tune the secondary six-class YOLOv8s discriminator.
  - While they are out-of-sample for the primary YOLO11n Kaggle model, they were seen during local fine-tuning of YOLOv8s. This must be disclosed honestly as in-sample verification.

### Contradiction 7: AI Diffusion vs. Real CCTV Video Feeds
- **The Contradiction:** Presentation slides showed screenshots from `testing video.mp4` labeled "CCTV Camera 01 - Fire Outbreak".
- **Resolution & Ground Truth:**
  - `testing video.mp4` was generated using Runway Gen-2 diffusion text-to-video AI (5.17 s duration). It is not real CCTV footage. It must be disclosed as AI-synthesized in all academic documentation.

---

## 5. Audit Summary and Baseline Inventory

| Category | Item Description | Verification Status | Source Artifact / Location |
|---|---|---|---|
| Dataset | Sayed Gamal Fire Split (14,122 train, 3,094 val) | VERIFIED | `kaggle_notebook.ipynb` Cell 2 |
| Dataset | Sayed Gamal Remote Test Split (4,306 images) | UNMEASURED LOCALLY | Remote Kaggle Storage |
| Dataset | Local Fire Test Split (2,422 evaluated, 844 corrupt) | VERIFIED | `scratch/fire_test_eval.json` (`RES-234`) |
| Dataset | Ali Noor Qureshi Weapon Split (16,840 train, 4,544 val) | VERIFIED | `yolov11-weapon-detection.ipynb` Cell 1 |
| Dataset | Ali Noor Qureshi Remote Test Split (2,272 images) | UNMEASURED LOCALLY | Remote Kaggle Storage |
| Dataset | Distractor Dataset (36 train, 20 val instances) | VERIFIED | `scratch/merged_weapon_dataset/` (`RES-144`) |
| Model | YOLO11n Fire (30 epochs, Tesla T4 GPUs) | VERIFIED | `yolo-v11-fully-trained.ipynb` Cell 6 (`RES-085`) |
| Model | YOLO11n Weapon (30 epochs, Tesla T4 GPUs) | VERIFIED | `yolov11-weapon-detection.ipynb` Cell 5 (`RES-113`) |
| Model | YOLOv8s Weapon 6-Class (70 epochs, Tesla T4 GPUs) | VERIFIED | `yolo-weapon-detection-training.ipynb` Cell 6 (`RES-172`) |
| Model | YOLOv8s Weapon 6-Class (30 epochs, local CPU/GPU) | VERIFIED | `runs/detect/weapon_detector/` (`RES-249`) |
| Benchmark | 14-Image Fixed Test (10/10 weapons, 4/4 distractors) | VERIFIED | `scratch/fixed_test_results.json` (`RES-310`) |
| Benchmark | Video Ablation (Fire 1.04 s delay; Weapon F24 glitch) | VERIFIED | `scratch/ablation_results.json` (`RES-277`) |
| Benchmark | CPU Latency (268.44 ms total, 0.18 ms Dijkstra) | VERIFIED | `scratch/cpu_latency_results.json` (`RES-261`) |
| Feature | Physical Optical Chrominance & Texture Filters | VERIFIED IN CODE | `modules/fire_detection/inference.py` |
| Feature | Clothing IoA Rejection Guardian (0.40 IoA) | VERIFIED IN CODE | `modules/fire_detection/inference.py` |
| Feature | Foot-point Projection & Jordan Ray-Casting | VERIFIED IN CODE | `modules/suspicious_activity/rules.py` |
| Feature | NetworkX Dynamic Dijkstra Pathfinding | VERIFIED IN CODE | `modules/evacuation_routing/floor_plan.py` |
| Feature | FastAPI REST Endpoints | VERIFIED IN CODE | `backend/main.py` |
| Feature | Telegram Bot Dispatcher with 60 s Cooldown | VERIFIED IN CODE | `modules/notifications/telegram_notifier.py` |
| Feature | WebSocket Server & Dispatch Latency (< 30 ms) | UNIMPLEMENTED / OMITTED | Absent from `backend/main.py` |
| Metric | Telegram Dispatch Latency (< 1.2 s) | UNMEASURED / OMITTED | External network round-trip unmeasured |
| Metric | Slide CPU Latencies (18.5 ms YOLOv8, 184.6 ms RT-DETR) | UNMEASURED / OMITTED | No script in repository |
