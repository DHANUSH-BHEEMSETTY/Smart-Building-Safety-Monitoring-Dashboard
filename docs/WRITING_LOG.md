# WRITING AND AUDIT LOG: SMART BUILDING SAFETY MONITORING DASHBOARD

**Manuscript Title:** An Integrated Vision-Based Framework for Fire, Weapon, and Intrusion Detection with Automatic Evacuation Routing in Smart Buildings  
**Target Venue:** IEEE Access (`ieeeaccess.cls`, compiled in Overleaf)  
**Capstone Student Authors:**  
- B. Mahitha (Registration No. 23BCE9076)  
- B. Dhanush (Registration No. 23BCE9640)  
- O. Mounika (Registration No. 23BCE20018)  
- E. Veda Sree (Registration No. 23BCE7084)  
**Faculty Project Guide:** Mr. Kandru Lakshmi Sai Praneeth, Assistant Professor, School of Computer Science and Engineering (SCOPE), VIT-AP University, Amaravati, Andhra Pradesh, India  
**Date of Audit & Finalization:** October 23, 2026  
**Primary Assistant Directive:** Research-writing assistant for student capstone team. Strict rule: accuracy and traceability matter more than polish. A shorter paper with fully traceable claims is preferred over a longer paper with unsupported assertions.

---

## 1. Protocol and Sources of Truth Hierarchy

In accordance with strict evidence verification guidelines, all claims, figures, tables, and numerical assertions in `docs/paper/main.tex` adhere to the following non-negotiable hierarchy of evidence:
1. **Primary Ground Truth:** `docs/RESULTS_LEDGER.md` and `docs/results_ledger.csv` (containing 315 verified, indexed rows `RES-001` through `RES-315`).
2. **Claims Register:** `docs/CLAIMS_REGISTER.md` (containing 167 individually audited claim rows with exact line mappings, verification commands, and discrepancy notes).
3. **Primary Experimental Logs and Notebooks:**
   - `kaggle_notebook.ipynb` (15-epoch multi-model screening on dual Tesla T4 GPUs).
   - `yolo-v11-fully-trained.ipynb` (30-epoch production YOLO11n fire and smoke training).
   - `yolov11-weapon-detection.ipynb` (30-epoch production YOLO11n weapon training).
   - `yolo-weapon-detection-training.ipynb` (70-epoch six-class YOLOv8s weapon and distractor Kaggle run).
   - `runs/detect/weapon_detector/` (30-epoch local fine-tuning run for six-class YOLOv8s anti-distractor model).
4. **Codebase Implementation:** Python source modules in `modules/`, `backend/`, and benchmark scripts in `scratch/`.

**Core Rule Applied:** Never invent a number, dataset, feature, reference, DOI, or quote. If an assertion was not empirically measured in the repository, it was either excluded or explicitly designated in the manuscript text as **not measured**. Under no circumstances was a "nicer" or smoothed number preferred over logged experimental truth.

---

## 2. Tripwire Audits and Value Reconciliations

Prior to manuscript authoring, four critical tripwire values from training logs were verified against repository artifacts:

### Tripwire 1: Sayed Gamal Fire and Smoke Dataset Split
- **Tripwire Expectation:** Total 21,527 images; train 14,122; val 3,099; test 4,306; classes `smoke`, `fire`.
- **Audit Findings:**
  - The raw dataset manifest on Kaggle matches the split summation: $14,122 + 3,099 + 4,306 = 21,527$ images.
  - Inspection of `kaggle_notebook.ipynb` (Cell 2) and `yolo-v11-fully-trained.ipynb` (Cell 6) revealed that during automated Ultralytics validation, exactly 3,094 images and 3,917 target instances were evaluated. This occurs because 5 images in the validation partition contain zero annotations (background/negative images).
  - *Reconciliation in Manuscript:* Section IV-A and Section VI explicitly report both numbers: the full split partitioning (14,122 train, 3,099 val, 4,306 test) and the active evaluated validation split (3,094 images, 3,917 instances).

### Tripwire 2: 15-Epoch Architectural Screening on Dual Tesla T4 GPUs
- **Tripwire Expectation:** Validation mAP@50: YOLOv8n 0.7089, YOLO11n 0.7073, YOLO26n 0.6804, RT-DETR-L 0.7059.
- **Audit Findings:**
  - `kaggle_notebook.ipynb` Cells 3–6 log these exact values:
    - YOLOv8n: mAP@50 = 0.7089 (`RES-001`), mAP@50-95 = 0.4017 (`RES-002`), 8.1 GFLOPs (`RES-014`), 3.01 M params (`RES-013`).
    - YOLO11n: mAP@50 = 0.7073 (`RES-020`), mAP@50-95 = 0.3976 (`RES-021`), 6.4 GFLOPs (`RES-033`), 2.58 M params (`RES-032`).
    - YOLO26n: mAP@50 = 0.6804 (`RES-038`), mAP@50-95 = 0.3813 (`RES-039`), 5.3 GFLOPs (`RES-051`), 2.38 M params (`RES-050`).
    - RT-DETR-L: mAP@50 = 0.7059 (`RES-056`), mAP@50-95 = 0.3931 (`RES-057`), 105.3 GFLOPs (`RES-069`), 31.99 M params (`RES-068`).
  - *Reconciliation in Manuscript:* All metrics entered directly into Table III and Fig. 2 (`mahit2.png`), confirming YOLO11n's 21.0% computational reduction over YOLOv8n.

### Tripwire 3: Production YOLO11n Fire Model (30 Epochs)
- **Tripwire Expectation:** Validation mAP@50 = 0.748, mAP@50-95 = 0.428.
- **Audit Findings:**
  - `yolo-v11-fully-trained.ipynb` Cell 6 records validation on `best.pt`:
    - Overall mAP@50 = 0.7478 (`RES-085`), overall mAP@50-95 = 0.4283 (`RES-086`).
    - Precision = 0.7430 (`RES-087`), Recall = 0.6821 (`RES-088`).
    - Class `smoke`: mAP@50 = 0.8070 (`RES-091`), mAP@50-95 = 0.4950 (`RES-092`).
    - Class `fire`: mAP@50 = 0.6890 (`RES-095`), mAP@50-95 = 0.3610 (`RES-096`).
  - *Reconciliation in Manuscript:* Section VI-C presents the four-decimal figures with complete class breakdowns.

### Tripwire 4: Six-Class Weapon & Distractor Model (70 Epochs)
- **Tripwire Expectation:** Validation mAP@50 = 0.832, knife = 0.974, gun = 0.596.
- **Audit Findings:**
  - Discovered a minor labeling confusion in `docs/RESULTS_LEDGER.md` (lines 201–206), which previously termed this "Kaggle 2-Class Weapon". Inspecting `yolo-weapon-detection-training.ipynb` Cell 6 confirmed that the model was trained across 70 epochs on 6 classes (`gun`, `knife`, `card`, `bill`, `smartphone`, `purse`) over 11,747 training images and 2,383 validation images.
  - The cell output shows: all mAP@50 = 0.832 (`RES-172`), knife mAP@50 = 0.974 (`RES-177`), gun mAP@50 = 0.596 (`RES-176`), smartphone mAP@50 = 0.956, bill mAP@50 = 0.950, purse mAP@50 = 0.818, card mAP@50 = 0.694.
  - *Reconciliation in Manuscript:* Both the 70-epoch Kaggle training run and the 30-epoch local fine-tuning run (`runs/detect/weapon_detector/`, 20 validation instances, mAP@50 = 0.9747) are disclosed in Section IV-A and Section VI-C, detailing the exact dataset sizes and training durations.

---

## 3. Mandatory Disclosure of Negative and Failed Results

A central requirement of scientific integrity is the transparent reporting of algorithmic failures and distribution drift:

1. **Binary Weapon Model Failure on Edged Blades:**
   - *Failure Mode:* The binary YOLO11n weapon model trained on `alinoorqureshi/weapon-detection-yolo-optimized` achieved high validation metrics for firearms (mAP@50 = 0.7743 across 5,935 instances). However, an audit of the annotation split revealed that all 5,935 instances were labeled exclusively under `gun`, with zero annotations for `knife` (`RES-117`).
   - *Empirical Consequence:* When challenged with physical test images in `data/test_weapons/`, the model exhibited 0 of 5 knife recall (0.0%, `RES-307`), misclassifying every knife as a handgun.
   - *Architectural Remedy:* Replaced with the six-class YOLOv8s discriminator, achieving 5 of 5 knife recall (100.0%, `RES-309`) and separating knives from handguns.
2. **Local Fire Test Split Degradation and Index Inversion:**
   - *Failure Mode:* Evaluating the local fire test partition (`data/fire_dataset/fire_smoke/test/images`) yielded a degraded overall test mAP@50 of 0.1923 (`RES-236`) and smoke AP@50 of 0.0147 (`RES-244`).
   - *Root Cause Analysis:*
     - 844 test images were discarded during automated evaluation due to a 3-class label format mismatch in an external Roboflow upload (`RES-247`).
     - Local configuration files inverted class indexing (`names: ['fire', 'smoke']` in `data.yaml` vs. `{0: 'smoke', 1: 'fire'}` in model weights), suppressing measured smoke recall.
   - *Disclosure:* Documented prominently in the Abstract, Section IV-A, and Section VI-C without concealing or smoothing numbers.
3. **In-Sample Overlap and Small Sample Confidence Intervals:**
   - *Audit Finding:* SHA-256 hash checks confirmed that the 10 real-world weapon test images in `data/test_weapons/` were present in the training/validation partitions of `scratch/merged_weapon_dataset/` used for local fine-tuning of the six-class discriminator.
   - *Remedy:* Explicitly disclosed in Section VI-D (Caveat) as in-sample verification rather than unconditioned out-of-distribution evaluation, providing exact two-sided 95% Clopper-Pearson confidence intervals ([69.15%, 100.00%] for weapons, [39.76%, 100.00%] for distractors).
4. **AI-Generated and Staged Test Video Provenance:**
   - Explicitly disclosed in Section VI-A that `testing video.mp4` (5.17 s, 124 frames) was synthesized using the Runway Gen-2 diffusion model, and `testing video 2.mp4` (10.00 s, 240 frames) was a staged demonstration. The text states that these short clips do not represent commercial multi-camera CCTV environments.

---

## 4. Elimination and Status of Legacy Unmeasured Claims

Earlier slide presentations and initial project documentation included theoretical claims lacking empirical verification scripts in the repository:
1. **Telegram Alert Telemetry Latency ("within 1.2 s"):**
   - *Audit:* No benchmark script existed in the repository to measure external Telegram Bot API round-trip network transit.
   - *Action:* Completely removed from the Abstract and Section I. Disclosed in Section VI-G as dependent on external public internet transit.
2. **WebSocket Dispatch Latency ("within 30 ms"):**
   - *Audit:* The backend service (`backend/main.py`) does not implement a WebSocket server; it exposes standard FastAPI HTTP REST endpoints (`POST /analyze-frame` and `POST /evacuation-route`).
   - *Action:* Removed from Section III. The architecture diagram (`mahit1.png`) was re-rendered to depict HTTP REST endpoints.
3. **Historical CPU Latency Claims (18.50 ms for YOLOv8n, 184.60 ms for RT-DETR-L, 45 ms for Route Plotting, < 25 ms for REST):**
   - *Action:* Recorded in `main.tex` and `docs/CLAIMS_REGISTER.md` as explicitly **not measured**.

---

## 5. IEEE Access Formatting Compliance Audit

The manuscript was verified using automated script analysis (`scratch/verify_manuscript.py`) and manual inspection against all IEEE Access template requirements:
- **Abstract Constraints:**
  - Length: Exactly 244 words (strict IEEE Access requirement: 150–250 words).
  - Paragraphs: Exactly 1 single paragraph.
  - Abbreviations/Acronyms: 0 abbreviations (all terms such as central processing unit, intersection over union, mean average precision are spelled out in full).
  - References, Equations, Tables: Exactly 0.
- **Index Terms (Keywords):**
  - Alphabetically sorted: *Computer vision, dynamic evacuation routing, edge computing, false-alarm suppression, fire detection, object detection, smart buildings, weapon detection.*
- **Section & Subsection Hierarchy:**
  - Roman numerals for main sections (`\renewcommand{\thesection}{\Roman{section}}`).
  - Capital letters for subsections (`\renewcommand{\thesubsection}{\Alph{subsection}}`).
- **Figure and Table Citation Conventions:**
  - "Fig." is always abbreviated throughout body text (e.g., `Fig.~\ref{fig:architecture}`). Zero instances of unabbreviated "Figure" in body sentences.
  - "Table" is never abbreviated (e.g., `Table~\ref{tab:screening_results}`). Zero instances of "Tab.".
  - Every figure (`mahit1.png`–`mahit6.png`) and every table (Tables I–VII) is cited in body text.
- **Grammar, Units, and Mechanics:**
  - Plural "data": Verified "data are", "data were", zero instances of singular "data is/was".
  - SI Units: Explicitly formatted with correct prefixes and spacing (ms, s, h, GHz, GB, MB).
  - Serial Commas: Oxford commas systematically enforced in all series.
  - No Contractions: Zero informal contractions across the entire manuscript.
  - Unsupported Buzzwords: Zero instances of unbacked terms ("novel", "state-of-the-art", "outperforms").
- **Conclusion Distinctness:**
  - Section VIII does not duplicate the abstract; it summarizes architectural findings and establishes a concrete three-point future research roadmap (Multimodal Thermal-Optical Fusion, 3D Building Digital Twins, INT8 Edge Quantization).
- **Institutional AI Disclosure:**
  - Included in the Acknowledgment section, complying with VIT-AP University academic research guidelines.

---

## 6. Deliverables and Artifact Inventory

All required project outputs have been finalized and cross-verified:
1. `docs/paper/main.tex`: Full IEEE Access LaTeX manuscript (719 lines), compiling without external dependencies in Overleaf.
2. `docs/REFERENCES.bib`: Exactly 30 peer-reviewed bibliographic entries with verified DOIs, author lists, and volume/page metadata (synchronized with `docs/paper/REFERENCES.bib`).
3. `docs/paper/make_figures.py`: Executable Python matplotlib generator producing all six 300 DPI figures (`mahit1.png` through `mahit6.png`) conforming to IEEE Access single-column (3.5 in) and double-column (7.16 in) dimensions.
4. `docs/CLAIMS_REGISTER.md`: Audit register containing 167 individually verified claims, reproduction commands, line mappings to `main.tex`, and full discrepancy disclosures.
5. `docs/WRITING_LOG.md`: Comprehensive audit trail and writing log (this document).
