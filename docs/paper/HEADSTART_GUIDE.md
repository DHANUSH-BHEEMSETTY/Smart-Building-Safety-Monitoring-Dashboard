# CAPSTONE TEAM HEADSTART GUIDE: SMART BUILDING SAFETY MONITORING DASHBOARD

**Target Manuscript:** *An Integrated Vision-Based Framework for Fire, Weapon, and Intrusion Detection with Automatic Evacuation Routing in Smart Buildings*  
**Target Publication Venue:** **IEEE Access** (Official `ieeeaccess.cls` Template)  
**Capstone Student Authors:**  
- **B. Mahitha** (Reg. No. 23BCE9076)  
- **B. Dhanush** (Reg. No. 23BCE9640)  
- **O. Mounika** (Reg. No. 23BCE20018)  
- **E. Veda Sree** (Reg. No. 23BCE7084)  
**Faculty Project Guide:** **Mr. Kandru Lakshmi Sai Praneeth**, Assistant Professor, School of Computer Science and Engineering (SCOPE), VIT-AP University, Amaravati, Andhra Pradesh, India  

---

## 1. Quick Start: How to Open & Compile in Overleaf

This directory (`research_paper_package/`) is a **100% self-contained, Overleaf-ready bundle**. It includes the LaTeX source (`main.tex`), verified BibTeX bibliography (`REFERENCES.bib`), all 6 high-resolution 300 DPI figures (`mahit1.png`–`mahit6.png`), and official IEEE Access template dependencies (`ieeeaccess.cls`, `IEEEtran.bst`, `spotcolor.sty`, logos, and font metrics).

### Step-by-Step Overleaf Setup:
1. **Compress the Folder:** Compress the entire contents of `research_paper_package/` into a single `.zip` file (e.g., `research_paper_package.zip`).
2. **Open Overleaf:** Go to [Overleaf](https://www.overleaf.com) and log in.
3. **Upload Project:** Click **New Project** $\rightarrow$ **Upload Project** $\rightarrow$ select `research_paper_package.zip`.
4. **Compiler Settings:**
   - Under Overleaf **Menu** (top-left):
     - **Compiler:** Set to `pdfLaTeX` (recommended default for `ieeeaccess.cls`).
     - **Main Document:** Ensure `main.tex` is selected.
5. **Recompile:** Click **Recompile**. The manuscript will compile into a clean, 2-column, publication-grade IEEE Access PDF.

---

## 2. Core Philosophy and Non-Negotiable Evidence Rules

Our faculty guide and academic reviewers evaluate research papers on **accuracy and traceability**, not cosmetic polish. A shorter paper with fully traceable claims is superior to a longer paper with unsupported assertions.

### The 7 Golden Rules of This Paper:
1. **Hierarchy of Ground Truth:**
   - The sources of truth, strictly in order, are:
     1. `RESULTS_LEDGER.md` / `results_ledger.csv` (Primary ground truth: 315 verified rows).
     2. `CLAIMS_REGISTER.md` (167 numbered claims mapped directly to `main.tex` lines).
     3. Jupyter training notebooks (`kaggle_notebook.ipynb`, `yolo-v11-fully-trained.ipynb`, `yolov11-weapon-detection.ipynb`, `yolo-weapon-detection-training.ipynb`).
     4. Empirical code implementation (`modules/`, `backend/`, `scratch/`).
   - If sources disagree, **never pick the nicer number**. Always report the verified empirical value.
2. **In-Line LaTeX Traceability:**
   - Every single number in the text, tables, and figures must have an in-line LaTeX comment referencing its ledger ID:
     ```latex
     requiring 6.4 GFLOPs % ledger: RES-033
     and delivering validation mAP@50 of 0.7073 % ledger: RES-020.
     ```
3. **Never Invent Data or Features:**
   - If a feature or latency was not benchmarked in our repository scripts, it is **unmeasured**. Label it openly as `"not measured"` (e.g., historical slide claims of 18.50 ms for YOLOv8n or < 25 ms for REST).
4. **Report Negative and Failed Results Openly:**
   - Reviewers respect scientific honesty. We explicitly disclose:
     - **Binary Weapon Model Failure:** Trained on 5,935 gun instances and 0 knife instances. When tested on real images, it achieved 0/5 knife recall (0.0%), misclassifying all knives as guns. This justified introducing our 6-class YOLOv8s discriminator.
     - **Local Fire Test Split Degradation:** Reached 0.1923 test mAP@50 (smoke AP 0.0147) because 844 test labels were corrupt Roboflow class 2 labels and local YAML inverted class names.
     - **Weapon Test In-Sample Overlap:** The 10 real weapon test images were seen during local fine-tuning of the 6-class discriminator.
5. **State Test Video Limitations Honestly:**
   - Our test videos are short demonstrations: `testing video.mp4` (5.17 s, Runway Gen-2 AI-synthesized) and `testing video 2.mp4` (10.00 s, staged). State clearly that results on them do not reflect commercial CCTV operational conditions.
6. **Small Sample Confidence Intervals:**
   - For sample sizes $N < 100$ (e.g., our 14 physical test images), report exact two-sided 95% Clopper-Pearson confidence intervals (e.g., 10/10 weapons: [69.15%, 100.00%]; 4/4 distractors: [39.76%, 100.00%]). Never claim "100% accurate" without $N$ and confidence intervals.
7. **Forbidden Buzzwords:**
   - Do **NOT** use words like `"novel"`, `"state-of-the-art"`, `"outperforms"`, `"real-time"`, `"robust"`, or `"eliminates"` unless accompanied by a verified comparative number from the ledger.

---

## 3. Verified Tripwire Cheat-Sheet

These are the exact verified numbers that reviewers, guides, and teammates must cross-reference:

| Metric / Parameter | Value | Ledger ID | Source Location |
|---|---|---|---|
| Sayed Gamal Split Total | 21,527 images | Manifest | 14,122 train, 3,099 val, 4,306 test (cloud) |
| Sayed Gamal Val Evaluated | 3,094 images, 3,917 instances | `RES-003` | 5 val images are unlabeled background |
| 15-Epoch Val mAP@50: YOLOv8n | 0.7089 (8.1 GFLOPs, 3.01M params) | `RES-001`, `RES-014` | `kaggle_notebook.ipynb` Cell 3 |
| 15-Epoch Val mAP@50: YOLO11n | 0.7073 (6.4 GFLOPs, 2.58M params) | `RES-020`, `RES-033` | `kaggle_notebook.ipynb` Cell 4 |
| 15-Epoch Val mAP@50: YOLO26n | 0.6804 (5.3 GFLOPs, 2.38M params) | `RES-038`, `RES-051` | `kaggle_notebook.ipynb` Cell 5 |
| 15-Epoch Val mAP@50: RT-DETR-L | 0.7059 (105.3 GFLOPs, 31.99M params) | `RES-056`, `RES-069` | `kaggle_notebook.ipynb` Cell 6 |
| YOLO11n Fire (30 ep) Val mAP@50 | 0.7478 (mAP50-95: 0.4283) | `RES-085`, `RES-086` | `yolo-v11-fully-trained.ipynb` Cell 6 |
| YOLO11n Fire Smoke Val mAP@50 | 0.8070 (mAP50-95: 0.4950) | `RES-091`, `RES-092` | `yolo-v11-fully-trained.ipynb` Cell 6 |
| YOLO11n Fire Flame Val mAP@50 | 0.6890 (mAP50-95: 0.3610) | `RES-095`, `RES-096` | `yolo-v11-fully-trained.ipynb` Cell 6 |
| Local Fire Test Split Evaluated | 2,422 images (3,101 instances) | `RES-234` | `scratch/fire_test_eval.json` (844 discarded) |
| Local Fire Test Split Overall mAP@50 | 0.1923 (mAP50-95: 0.0824) | `RES-236`, `RES-237` | Inverted YAML indexing + label mismatch |
| Local Fire Test Split Flame / Smoke AP | Flame: 0.3700 / Smoke: 0.0147 | `RES-240`, `RES-244` | Inverted YAML indexing degraded smoke |
| YOLO11n Weapon (30 ep) Val mAP@50 | 0.7743 (P=0.837, R=0.691) | `RES-113`, `RES-114` | `yolov11-weapon-detection.ipynb` Cell 5 |
| YOLO11n Weapon Training Defect | 5,935 gun instances, 0 knife labels | `RES-117` | Binary dataset had zero knife annotations |
| Solo YOLO11n Real-Image Recall | Guns: 4/5 (80.0%) / Knives: 0/5 (0.0%) | `RES-306`, `RES-307` | Missed `gun_2.jpg`; knives labeled guns |
| Six-Class YOLOv8s (70 ep, Kaggle) | Val mAP@50: 0.832 (Knife: 0.974, Gun: 0.596) | `RES-172`, `RES-177` | `yolo-weapon-detection-training.ipynb` Cell 6 |
| Six-Class YOLOv8s (30 ep, Local) | Val mAP@50: 0.9747 (20 instances) | `RES-249` | `runs/detect/weapon_detector/` |
| Ensembled 14-Image Weapon Test | Weapons: 10/10 verified (69.15%–100%) | `RES-310` | `scratch/fixed_test_results.json` |
| Ensembled Distractor Suppression | Distractors: 4/4 suppressed (39.76%–100%)| `RES-315` | `scratch/fixed_test_results.json` |
| CPU Latency: Fire YOLO11n | 46.58 ms (21.47 FPS) on i5-12500H | `RES-265` | `scratch/cpu_latency_results.json` |
| CPU Latency: Dynamic Dijkstra | 0.18 ms (> 5,000 FPS) | `RES-261` | `scratch/cpu_latency_results.json` |
| CPU Latency: Full Sequential Loop | 268.44 ms (3.73 FPS) across all 4 models| `RES-261` | `scratch/cpu_latency_results.json` |
| Telegram Rate-Limit Cooldown | 60 s duplicate alert suppression | `RES-222` | `modules/notifications/telegram_notifier.py` |

---

## 4. Key Technical Innovations and Code Locations

When writing or discussing the technical modules, always refer to the actual implementing files:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        INCOMING VIDEO STREAM                           │
│                      640 x 640 x 3 Frame (CPU)                         │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │
       ┌────────────────────────────┼────────────────────────────┐
       ▼                            ▼                            ▼
┌──────────────────────┐  ┌──────────────────────┐  ┌──────────────────────┐
│  FIRE & SMOKE HEAD   │  │  PERSON DETECTOR     │  │  WEAPON DETECTOR     │
│  YOLO11n (C2PSA)     │  │  YOLOv8n (COCO c0)   │  │  YOLO11n + YOLOv8s   │
│  modules/fire_...    │  │  modules/suspicious_ │  │  modules/suspicious_ │
└──────────┬───────────┘  └──────────┬───────────┘  └──────────┬───────────┘
           │                         │                         │
           ▼                         ▼                         ▼
┌──────────────────────┐  ┌──────────────────────┐  ┌──────────────────────┐
│  PHYSICAL GUARDIANS  │  │  SPATIAL RULE ENGINE │  │  ANTI-DISTRACTOR     │
│  - Clothing IoA 0.40 │  │  - Foot-point proj.  │  │  - 6-Class YOLOv8s   │
│  - R > G > B & HSV   │  │  - Jordan Curve Ray  │  │  - Distractor IoU    │
│  - Laplacian < 100.0 │  │  - Curfew Timetable  │  │  - 3/6 Frame State   │
│  - 4/10 Frame State  │  │    (rules.py)        │  │    (detection.py)    │
└──────────┬───────────┘  └──────────┬───────────┘  └──────────┬───────────┘
           │                         │                         │
           └─────────────────────────┼─────────────────────────┘
                                     ▼
                      ┌──────────────────────────────┐
                      │  DYNAMIC EVACUATION ROUTING  │
                      │  - Floor-plan graph G=(V,E,W)│
                      │  - Block room: E' = E \ e    │
                      │  - Smoke penalty: w + kappa  │
                      │  - Dijkstra path in 0.18 ms  │
                      │    (floor_plan.py)           │
                      └──────────────┬───────────────┘
                                     │
                                     ▼
                      ┌──────────────────────────────┐
                      │  TELEMETRY & DISPATCH        │
                      │  - FastAPI REST Endpoints    │
                      │  - Telegram 60s Rate-Limit   │
                      │  - Streamlit Dashboard       │
                      │    (backend/ & dashboard/)   │
                      └──────────────────────────────┘
```

### Module Reference Map:
1. **Fire & Smoke Verification (`modules/fire_detection/inference.py`):**
   - `detect_fire_raw`: Calculates bounding box IoA against human detections; rejects candidate if $\text{IoA} > 0.40$ (clothing suppression).
   - `validate_flame_chrominance`: Gating requires $R > G > B$, HSV Hue $[0^\circ, 60^\circ] \cup [340^\circ, 360^\circ]$, Saturation $\ge 0.40$, Value $\ge 0.50$, and pixel density $\Phi \ge 0.15$.
   - `validate_smoke_region`: Calculates grayscale Laplacian variance $\sigma_{\text{Laplace}}^2 = \text{Var}(\nabla^2 Y)$; rejects solid textures if variance $\ge 100.0$.
   - `FireAlertManager`: Sliding window $N=10$, threshold $K=4$, or instant alert if flame coverage $\ge 2.0\%$ screen area.
2. **Suspicious Activity & Restricted Zones (`modules/suspicious_activity/rules.py`):**
   - Ground Foot-Point Projection: $P_{\text{foot}} = ((x_1 + x_2)/2, y_2)$ eliminates camera perspective parallax.
   - Point-in-Polygon: Jordan curve ray-casting via `cv2.pointPolygonTest` validates non-convex restricted zones.
   - Access Schedule: Curfew timetable (`is_time_restricted`) triggers alerts after-hours or on dwell-time exceedance.
   - **No Face Recognition:** All individuals are treated as unknown by design.
3. **Weapon Detection & Distractor Suppression (`modules/suspicious_activity/detection.py`):**
   - Candidate proposals from primary YOLO11n are checked against the fine-tuned 6-class YOLOv8s discriminator.
   - Threat score $S_{\text{weapon}} = \max(P_{\text{gun}}, P_{\text{knife}})$ must exceed distractor score $S_{\text{distractor}} = \max(P_{\text{phone}}, P_{\text{card}}, P_{\text{bill}}, P_{\text{purse}})$.
   - Rejects weapon bounding boxes overlapping distractors with $\text{IoU} \ge 0.30$.
   - `WeaponAlertManager`: Sliding window $N=6$, persistence threshold $K=3$ frames.
4. **Dynamic Evacuation Pathfinding (`modules/evacuation_routing/floor_plan.py`):**
   - Topological graph $G = (V, E, W)$ with 8 nodes: Rooms `101`, `102`, `103`, Corridors `Corridor-1`, `Corridor-2`, `Lobby`, Exits `Exit-1`, `Exit-2`.
   - Confirmed hazard severs incident edges; adjacent nodes receive a smoke proximity penalty $\kappa_{\text{smoke}}$.
   - Computes safe route $\mathcal{P}^*$ using Dijkstra in 0.18 ms CPU latency.
   - Overlays route on vector floor plan and saves annotated PNG (94,101 bytes).
5. **Backend & Telemetry Dispatcher (`backend/main.py`, `modules/notifications/telegram_notifier.py`):**
   - FastAPI endpoints: `POST /analyze-frame` and `POST /evacuation-route`.
   - Telegram Bot API client dispatches severity, camera ID, room location, timestamps, annotated frame snapshots, and evacuation map.
   - Deduplication cooldown: `RATE_LIMIT_SECONDS = 60` enforces exactly 1 alert per incident.
   - **No WebSockets:** WebSockets were not implemented in the codebase; the system relies on HTTP REST.

---

## 5. Section-by-Section Manuscript Blueprint

Use this section-by-section outline when reviewing or editing `main.tex`:

- **Title & Metadata:** Title clearly states vision-based fire, weapon, and intrusion detection with automatic evacuation routing. Authors: Mahitha, Dhanush, Mounika, Veda Sree; Corresponding author: Mr. Kandru Lakshmi Sai Praneeth.
- **Abstract (Lines 44–46):**
  - Exactly 244 words (strict IEEE Access rule: 150–250 words).
  - Exactly 1 paragraph.
  - Zero abbreviations/acronyms (all terms like CPU, IoU, mAP spelled out in full).
  - Zero citations, equations, or tables.
- **Keywords (Lines 48–50):**
  - 8 terms arranged in strict alphabetical order: *Computer vision, dynamic evacuation routing, edge computing, false-alarm suppression, fire detection, object detection, smart buildings, weapon detection.*
- **Section I. Introduction (Lines 56–79):**
  - Paragraphs 1–2: Motivation in high-occupancy commercial/industrial facilities.
  - Paragraphs 3–5: Three systemic architectural bottlenecks (Handheld distractor problem, garment/reflection confusion, vision-to-graph disconnect).
  - Paragraphs 6–10: Four primary contributions, each tied directly to an experiment in Section VI.
  - Line 77: Reference to results ledger containing 315 verified entries (`RES-001` through `RES-315`).
- **Section II. Related Work (Lines 81–149):**
  - Subsections A–E: Fire/smoke detection, surveillance weapons, spatial restricted zones, dynamic evacuation pathfinding, evolution of YOLO detection backbones.
  - Table I: Systematic literature survey comparing 30 peer-reviewed papers.
  - Gap statement: Highlights that existing systems either focus on single hazards, require heavy 3D BIM, or operate on static graphs decoupled from live video feeds.
- **Section III. System Architecture (Lines 151–241):**
  - Fig. 1 (`mahit1.png`): End-to-end framework diagram showing REST endpoints (double-column, 7.16 in).
  - Subsections A–D: Mathematical formulations (CIoU loss, C2PSA spatial attention, foot-point projection, Jordan curve ray-casting, dynamic Dijkstra edge pruning, relaxation).
  - Fig. 6 (`mahit6.png`): Dynamic 2D floor-plan graph with Room 102 blocked.
- **Section IV. Datasets and Training Setup (Lines 243–263):**
  - Subsections A–B: Dataset partitions, split breakdowns (Sayed Gamal, Ali Noor Qureshi, distractor dataset, COCO class 0).
  - Discloses unequal training budgets: 30 epochs (1.047 h) for YOLO11n fire, 30 epochs (1.428 h) for YOLO11n weapon, 70 epochs Kaggle run vs. 30 epochs local fine-tuning for YOLOv8s.
  - Compute specs: Dual Tesla T4 GPUs (training) vs. Intel Core i5-12500H CPU @ 2.50 GHz (inference).
  - Discloses that remote 4,306 fire and 2,272 weapon cloud test splits were unmeasured locally.
- **Section V. Alert Logic and False-Alarm Control (Lines 264–353):**
  - Table II: Complete parameter configuration table listing symbol, value, source file, and function.
  - Subsections A–C: Equations and operational rules for clothing IoA, optical flame chrominance, smoke Laplacian variance, distractor suppression, and temporal persistence.
- **Section VI. Experiments and Results (Lines 354–676):**
  - Subsection A: Test data provenance (Runway Gen-2 AI video 5.17 s; staged multi-event video 10.00 s).
  - Subsection B (Exp 1 - Screening): Table III & Fig. 2 (`mahit2.png`) comparing YOLOv8n, YOLO11n, YOLO26n, RT-DETR-L. YOLO11n selected for 21.0% GFLOP reduction.
  - Subsection C (Exp 2 - Production): 30-epoch training curves, validation metrics, local fire test degradation (0.1923 mAP@50), binary weapon knife failure (0/5 recall), 6-class YOLOv8s validation, confusion matrices in Fig. 3 (`mahit3.png`).
  - Subsection D (Exp 3 - Real Test Images): Table V benchmark on 14 fixed images (10/10 weapons, 4/4 distractors). Discloses in-sample overlap and 95% Clopper-Pearson intervals.
  - Subsection E (Exp 4 - Video Ablation): Table VI & Fig. 4 (`mahit4.png`) comparing Conditions A, B, C across video timeline. Frame 24 pocket reach false alarm eliminated; fire delay 1.04 s.
  - Subsection F (Exp 5 - Multi-Event Timeline): Timeline breakdown (Frames 21, 24, 84). Exactly 1 alert per incident, 0 duplicate spam.
  - Subsection G (Exp 6 - CPU Latency): Table VII & Fig. 5 (`mahit5.png`) profiling all components across 200 frames on CPU (268.44 ms sequential pipeline, 0.18 ms Dijkstra). 12/12 regression test pass.
- **Section VII. Discussion and Limitations (Lines 677–695):**
  - Operational feasibility across the 3 core literature gaps.
  - 4 honest limitations: (1) No facial recognition, (2) Mock 2D floor plan, (3) Short synthetic/staged video test data, (4) Lighting gap between datasets and CCTV.
- **Section VIII. Conclusion and Future Work (Lines 696–707):**
  - Non-repetitive synthesis of results and contributions.
  - Concrete 3-point research roadmap: (1) Multimodal Thermal-Optical Fusion, (2) 3D Building Digital Twins, (3) INT8 Edge Quantization.
- **Acknowledgment (Lines 709–713):**
  - SCOPE, VIT-AP University infrastructure acknowledgment.
  - Mandatory institutional AI-assistance disclosure statement.
- **References (Lines 714–716):**
  - 30 verified peer-reviewed studies compiled via IEEEtran style.

---

## 6. IEEE Access Formatting & Mechanics Checklist

Before submitting or revising, verify these formatting rules:
- [x] **Abstract:** 150–250 words, 1 paragraph, zero abbreviations/acronyms, zero math, zero citations.
- [x] **Keywords:** Sorted alphabetically.
- [x] **Headings:** Roman numerals (`\renewcommand{\thesection}{\Roman{section}}`), lettered subsections (`\Alph{subsection}`).
- [x] **Figure Citations:** "Fig." is **always** abbreviated in text (e.g., `Fig.~\ref{fig:architecture}`). Never write `"Figure \ref"`.
- [x] **Table Citations:** "Table" is **never** abbreviated (e.g., `Table~\ref{tab:screening_results}`). Never write `"Tab."`.
- [x] **Grammar:** Plural "data" (*"data are"*, *"data were"*). Never write *"data is"* or *"data was"*.
- [x] **Serial Commas:** Always use Oxford commas in series (*"fire, weapon, and intrusion"*).
- [x] **No Contractions:** Never use *"don't"*, *"can't"*, *"won't"*, *"it's"*. Always write out in full.
- [x] **SI Units:** Standard SI abbreviations (*ms, s, h, GHz, GB, MB*).
- [x] **Figures:** 300 DPI, single-column 3.5 in or double-column 7.16 in.

---

## 7. Package Inventory

Every file in this `research_paper_package/` bundle serves a dedicated role:

| Filename | Purpose |
|---|---|
| `HEADSTART_GUIDE.md` | This master guide for the capstone team and faculty supervisor. |
| `main.tex` | Full LaTeX manuscript (719 lines) formatted for IEEE Access. |
| `REFERENCES.bib` | 30 verified peer-reviewed references with DOIs and complete metadata. |
| `make_figures.py` | Python script to regenerate all 6 figures (`mahit1.png`–`mahit6.png`). |
| `mahit1.png` | Architecture block diagram (double-column, 7.16 in, 300 DPI). |
| `mahit2.png` | 15-epoch screening trade-off chart (single-column, 3.5 in, 300 DPI). |
| `mahit3.png` | Confusion matrices for fire and weapon models (double-column, 7.16 in, 300 DPI). |
| `mahit4.png` | Video false-alarm filter ablation timeline (double-column, 7.16 in, 300 DPI). |
| `mahit5.png` | CPU latency and P95 confidence intervals (single-column, 3.5 in, 300 DPI). |
| `mahit6.png` | Topological 2D floor-plan graph evacuation route (single-column, 3.5 in, 300 DPI). |
| `CLAIMS_REGISTER.md` | 167-row audit register tying every paper claim to exact line numbers and logs. |
| `RESULTS_LEDGER.md` | Master empirical results ledger containing 315 verified results (`RES-001`–`RES-315`). |
| `LITERATURE_TABLE.md` | Comparative matrix of 30 surveyed peer-reviewed studies. |
| `INTAKE_AUDIT.md` | Stage 0 intake audit report documenting files, features, and resolved contradictions. |
| `ieeeaccess.cls` | Official IEEE Access LaTeX document class file. |
| `IEEEtran.bst` | Official IEEEtran BibTeX bibliography style file. |
| `spotcolor.sty` | LaTeX package for IEEE Access color definitions. |
| `logo.png` / `notaglinelogo.png` | Official IEEE Access logo assets required by the class file. |
| `t1-*.pfb`, `*.tfm`, `*.fd`, `*.map` | Official font metric assets required by `ieeeaccess.cls`. |

---
*Created for the Student Capstone Team: B. Mahitha, B. Dhanush, O. Mounika, E. Veda Sree.*  
*Faculty Project Guide: Mr. Kandru Lakshmi Sai Praneeth, VIT-AP University.*
