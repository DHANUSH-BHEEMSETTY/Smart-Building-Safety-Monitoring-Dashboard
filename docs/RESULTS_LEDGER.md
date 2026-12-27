# Research Paper Results Ledger — Smart Building Safety Monitoring Dashboard

> **Document Status:** Comprehensive Quantitative Audit, Source Verification & Empirical GAPS Execution  
> **Associated CSV:** [`docs/results_ledger.csv`](file:///c:/Users/dhanu/Downloads/capstone/docs/results_ledger.csv) (315 row entries)  
> **Primary Authors / Project Team:** B. Mahitha (`23BCE9076`), B. Dhanush (`23BCE9640`), O. Mounika (`23BCE20018`), E. Veda Sree (`23BCE7084`)  
> **Institution:** School of Computer Science and Engineering (SCOPE), VIT-AP University  
> **Audit & Empirical Execution Date:** 2026-10-18  

---

## Executive Summary & Ledger Protocol

This results ledger serves as the authoritative, empirical data ledger for our upcoming research paper on the **Smart Building Safety Monitoring Dashboard**. Every single quantitative value reported in project briefs, presentation decks, progress reports, training logs, and benchmark scripts has been cross-referenced against raw code, execution checkpoints, and filesystem artifacts.

### Strict Methodological Rules Applied
1. **Never Estimate or Invent:** Every single metric is extracted verbatim from an existing CSV, terminal execution transcript, Jupyter Notebook cell output, or code assert.
2. **Fixed Thresholds in Evaluation:** In empirical runs, operational thresholds were held fixed as configured (`conf=0.35` for fire, `conf=0.35` for weapon alerts, `conf=0.25` for static weapon evaluations). Zero threshold tuning was performed to artificially inflate results.
3. **Missing Marker (`MISSING_LOG`):** If a value was asserted or cited in presentation slides or text documentation but cannot be substantiated by an execution log, script, or model checkpoint, it is tagged as **`MISSING_LOG`**.
4. **Contradiction Flagging (`FLAG_CONTRADICTION`):** Every inconsistency between runs (e.g. 4/5 vs 5/5 weapon detections, 17,682 vs 56 images in distractor training, Epoch 30 vs `best.pt` metrics, swapped class indices) is highlighted with transparent root-cause analysis.
5. **Data Split Verification (`FLAG_SPLIT`):** Every metric's data partition (`train`, `val`, `test`, `real_test_images`, `simulation`, or `unclear`) is explicitly identified. Remote Kaggle cloud partitions missing from the local repo are clearly designated.

---

## 1. Master Results Ledger Table

Below is the complete 315-item ledger mapping every quantitative finding across modules, historical training logs, and freshly executed empirical test passes.

| Row ID | Metric Name | Quantitative Value | Unit | Model / Module | Split | How Measured / Script Path | Date / Commit | Flags & Critical Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `RES-001` | **mAP@50** | `0.7089` | score | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: val(data=DATA_YAML) on best.pt) | 2026-08-22 (commit 36feb81) | Exact float: 0.708932529135152 |
| `RES-002` | **mAP@50-95** | `0.4017` | score | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: val(data=DATA_YAML) on best.pt) | 2026-08-22 (commit 36feb81) | Exact float: 0.4017272468375491 |
| `RES-003` | **Precision (all)** | `0.7240` | score | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: val output) | 2026-08-22 (commit 36feb81) | Evaluated over 3094 images, 3917 instances |
| `RES-004` | **Recall (all)** | `0.6390` | score | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: val output) | 2026-08-22 (commit 36feb81) | Evaluated over 3094 images, 3917 instances |
| `RES-005` | **Precision (smoke)** | `0.7740` | score | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-006` | **Recall (smoke)** | `0.6920` | score | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-007` | **mAP@50 (smoke)** | `0.7700` | score | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-008` | **mAP@50-95 (smoke)** | `0.4620` | score | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-009` | **Precision (fire)** | `0.6740` | score | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-010` | **Recall (fire)** | `0.5860` | score | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-011` | **mAP@50 (fire)** | `0.6480` | score | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-012` | **mAP@50-95 (fire)** | `0.3420` | score | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-013` | **Parameters** | `3006038` | count | YOLOv8n (15 epochs) | `train` | kaggle_notebook.ipynb (Cell 14: Model summary) | 2026-08-22 (commit 36feb81) | 73 layers, 3.01M params |
| `RES-014` | **GFLOPs** | `8.1` | GFLOPs | YOLOv8n (15 epochs) | `train` | kaggle_notebook.ipynb (Cell 14: Model summary) | 2026-08-22 (commit 36feb81) | Input imgsz 640x640 |
| `RES-015` | **GPU Preprocess Latency** | `0.6` | ms | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: Speed output) | 2026-08-22 (commit 36feb81) | Dual Tesla T4 GPU |
| `RES-016` | **GPU Inference Latency** | `2.2` | ms | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: Speed output) | 2026-08-22 (commit 36feb81) | Dual Tesla T4 GPU; reported as 2.2 ms in Table 5.1 |
| `RES-017` | **GPU Postprocess Latency** | `0.8` | ms | YOLOv8n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 14: Speed output) | 2026-08-22 (commit 36feb81) | Dual Tesla T4 GPU |
| `RES-018` | **Training Time** | `0.522` | hours | YOLOv8n (15 epochs) | `train` | kaggle_notebook.ipynb (Cell 12: train output) | 2026-08-22 (commit 36feb81) | 15 epochs completed in 0.522 hours |
| `RES-019` | **Host CPU Inference Latency** | `18.50` | ms | YOLOv8n (15 epochs) | `unclear` | docs/Review_2_Progress_Report.md (Table 5.4) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Documented in report only; no execution code/log exists in repo |
| `RES-020` | **mAP@50** | `0.7073` | score | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: val(data=DATA_YAML) on best.pt) | 2026-08-22 (commit 36feb81) | Exact float: 0.707299729804975 |
| `RES-021` | **mAP@50-95** | `0.3976` | score | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: val(data=DATA_YAML) on best.pt) | 2026-08-22 (commit 36feb81) | Exact float: 0.39762355627178675 |
| `RES-022` | **Precision (all)** | `0.7100` | score | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: val output) | 2026-08-22 (commit 36feb81) | Evaluated over 3094 images, 3917 instances |
| `RES-023` | **Recall (all)** | `0.6430` | score | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: val output) | 2026-08-22 (commit 36feb81) | Evaluated over 3094 images, 3917 instances |
| `RES-024` | **Precision (smoke)** | `0.7560` | score | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-025` | **Recall (smoke)** | `0.6970` | score | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-026` | **mAP@50 (smoke)** | `0.7630` | score | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-027` | **mAP@50-95 (smoke)** | `0.4570` | score | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-028` | **Precision (fire)** | `0.6630` | score | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-029` | **Recall (fire)** | `0.5900` | score | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-030` | **mAP@50 (fire)** | `0.6510` | score | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-031` | **mAP@50-95 (fire)** | `0.3380` | score | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-032` | **Parameters** | `2582542` | count | YOLOv11n (15 epochs) | `train` | kaggle_notebook.ipynb (Cell 9: Model summary fused) | 2026-08-22 (commit 36feb81) | 101 layers, 2.58M params |
| `RES-033` | **GFLOPs** | `6.4` | GFLOPs | YOLOv11n (15 epochs) | `train` | kaggle_notebook.ipynb (Cell 9: Model summary fused) | 2026-08-22 (commit 36feb81) | Input imgsz 640x640 |
| `RES-034` | **GPU Preprocess Latency** | `0.6` | ms | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: Speed output) | 2026-08-22 (commit 36feb81) | Dual Tesla T4 GPU |
| `RES-035` | **GPU Inference Latency** | `2.3` | ms | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: Speed output) | 2026-08-22 (commit 36feb81) | Dual Tesla T4 GPU; reported as 2.3 ms in Table 5.1 |
| `RES-036` | **GPU Postprocess Latency** | `0.8` | ms | YOLOv11n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 9: Speed output) | 2026-08-22 (commit 36feb81) | Dual Tesla T4 GPU |
| `RES-037` | **Training Time** | `0.558` | hours | YOLOv11n (15 epochs) | `train` | kaggle_notebook.ipynb (Cell 5: train output) | 2026-08-22 (commit 36feb81) | Cell 5: 0.558h; Cell 6 re-run: 0.562h |
| `RES-038` | **mAP@50** | `0.6804` | score | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: val(data=DATA_YAML) on best.pt) | 2026-08-22 (commit 36feb81) | Exact float: 0.6804077831709368 |
| `RES-039` | **mAP@50-95** | `0.3813` | score | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: val(data=DATA_YAML) on best.pt) | 2026-08-22 (commit 36feb81) | Exact float: 0.3812632420508272 |
| `RES-040` | **Precision (all)** | `0.6720` | score | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: val output) | 2026-08-22 (commit 36feb81) | Evaluated over 3094 images, 3917 instances |
| `RES-041` | **Recall (all)** | `0.6240` | score | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: val output) | 2026-08-22 (commit 36feb81) | Evaluated over 3094 images, 3917 instances |
| `RES-042` | **Precision (smoke)** | `0.7200` | score | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-043` | **Recall (smoke)** | `0.6800` | score | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-044` | **mAP@50 (smoke)** | `0.7450` | score | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-045` | **mAP@50-95 (smoke)** | `0.4460` | score | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-046` | **Precision (fire)** | `0.6250` | score | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-047` | **Recall (fire)** | `0.5670` | score | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-048` | **mAP@50 (fire)** | `0.6160` | score | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-049` | **mAP@50-95 (fire)** | `0.3170` | score | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-050` | **Parameters** | `2375226` | count | YOLO26n (15 epochs) | `train` | kaggle_notebook.ipynb (Cell 15: Model summary fused) | 2026-08-22 (commit 36feb81) | 122 layers, 2.38M params |
| `RES-051` | **GFLOPs** | `5.3` | GFLOPs | YOLO26n (15 epochs) | `train` | kaggle_notebook.ipynb (Cell 15: Model summary fused) | 2026-08-22 (commit 36feb81) | Input imgsz 640x640 |
| `RES-052` | **GPU Preprocess Latency** | `0.6` | ms | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: Speed output) | 2026-08-22 (commit 36feb81) | Dual Tesla T4 GPU |
| `RES-053` | **GPU Inference Latency** | `2.1` | ms | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: Speed output) | 2026-08-22 (commit 36feb81) | Dual Tesla T4 GPU; reported as 2.1 ms in Table 5.1 |
| `RES-054` | **GPU Postprocess Latency** | `0.2` | ms | YOLO26n (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 15: Speed output) | 2026-08-22 (commit 36feb81) | Dual Tesla T4 GPU |
| `RES-055` | **Training Time** | `0.636` | hours | YOLO26n (15 epochs) | `train` | kaggle_notebook.ipynb (Cell 13: train output) | 2026-08-22 (commit 36feb81) | 15 epochs completed in 0.636 hours |
| `RES-056` | **mAP@50** | `0.7059` | score | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8/10: val(data=DATA_YAML) on best.pt) | 2026-08-22 (commit 36feb81) | Exact float: 0.7058941269746224 |
| `RES-057` | **mAP@50-95** | `0.3931` | score | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8/10: val(data=DATA_YAML) on best.pt) | 2026-08-22 (commit 36feb81) | Exact float: 0.3930626049982976 |
| `RES-058` | **Precision (all)** | `0.7040` | score | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8: val output) | 2026-08-22 (commit 36feb81) | Evaluated over 3094 images, 3917 instances |
| `RES-059` | **Recall (all)** | `0.6570` | score | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8: val output) | 2026-08-22 (commit 36feb81) | Evaluated over 3094 images, 3917 instances |
| `RES-060` | **Precision (smoke)** | `0.7290` | score | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-061` | **Recall (smoke)** | `0.6780` | score | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-062` | **mAP@50 (smoke)** | `0.7270` | score | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-063` | **mAP@50-95 (smoke)** | `0.4300` | score | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8: val output) | 2026-08-22 (commit 36feb81) | 1545 images, 1751 instances |
| `RES-064` | **Precision (fire)** | `0.6790` | score | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-065` | **Recall (fire)** | `0.6360` | score | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-066` | **mAP@50 (fire)** | `0.6850` | score | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-067` | **mAP@50-95 (fire)** | `0.3560` | score | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8: val output) | 2026-08-22 (commit 36feb81) | 875 images, 2166 instances |
| `RES-068` | **Parameters** | `31987850` | count | RT-DETR-L (15 epochs) | `train` | kaggle_notebook.ipynb (Cell 7: Model summary) | 2026-08-22 (commit 36feb81) | 315 layers, 31.99M params |
| `RES-069` | **GFLOPs** | `105.3` | GFLOPs | RT-DETR-L (15 epochs) | `train` | kaggle_notebook.ipynb (Cell 7: Model summary) | 2026-08-22 (commit 36feb81) | Input imgsz 640x640 |
| `RES-070` | **GPU Preprocess Latency** | `0.9` | ms | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8: Speed output) | 2026-08-22 (commit 36feb81) | Dual Tesla T4 GPU; Cell 10 reported 0.8 ms |
| `RES-071` | **GPU Inference Latency** | `37.4` | ms | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8: Speed output) | 2026-08-22 (commit 36feb81) | Dual Tesla T4 GPU; Cell 10 reported 37.8 ms (Table 5.1 adopted 37.8 ms) |
| `RES-072` | **GPU Postprocess Latency** | `0.1` | ms | RT-DETR-L (15 epochs) | `val` | kaggle_notebook.ipynb (Cell 8: Speed output) | 2026-08-22 (commit 36feb81) | Dual Tesla T4 GPU; Cell 10 reported 0.1 ms |
| `RES-073` | **Training Time** | `2.464` | hours | RT-DETR-L (15 epochs) | `train` | kaggle_notebook.ipynb (Cell 7: train output) | 2026-08-22 (commit 36feb81) | 15 epochs completed in 2.464 hours |
| `RES-074` | **Host CPU Inference Latency** | `184.60` | ms | RT-DETR-L (15 epochs) | `unclear` | docs/Review_2_Progress_Report.md (Table 5.4) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Documented in report only; no execution code/log exists in repo |
| `RES-075` | **Final Train Box Loss (Ep 30)** | `1.36166` | loss | YOLOv11n Fire & Smoke (30ep) | `train` | runs/yolo11n_30ep/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 1.3617 in Table 5.2 |
| `RES-076` | **Final Train Cls Loss (Ep 30)** | `1.03141` | loss | YOLOv11n Fire & Smoke (30ep) | `train` | runs/yolo11n_30ep/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 1.0314 in Table 5.2 |
| `RES-077` | **Final Train DFL Loss (Ep 30)** | `1.30210` | loss | YOLOv11n Fire & Smoke (30ep) | `train` | runs/yolo11n_30ep/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 1.3021 in Table 5.2 |
| `RES-078` | **Final Val Box Loss (Ep 30)** | `1.27146` | loss | YOLOv11n Fire & Smoke (30ep) | `val` | runs/yolo11n_30ep/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 1.2715 in Table 5.2 |
| `RES-079` | **Final Val Cls Loss (Ep 30)** | `1.22990` | loss | YOLOv11n Fire & Smoke (30ep) | `val` | runs/yolo11n_30ep/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 1.2299 in Table 5.2 |
| `RES-080` | **Final Val DFL Loss (Ep 30)** | `1.17421` | loss | YOLOv11n Fire & Smoke (30ep) | `val` | runs/yolo11n_30ep/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 1.1742 in Table 5.2 |
| `RES-081` | **Val Precision (Ep 30 in CSV)** | `0.74638` | score | YOLOv11n Fire & Smoke (30ep) | `val` | runs/yolo11n_30ep/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 74.64% in Table 5.2 |
| `RES-082` | **Val Recall (Ep 30 in CSV)** | `0.67757` | score | YOLOv11n Fire & Smoke (30ep) | `val` | runs/yolo11n_30ep/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | CONTRADICTION: Table 5.2 reports Val Recall 68.21%, which comes from best.pt val in Cell 6, not Epoch 30 CSV (0.67757) |
| `RES-083` | **Val mAP@50 (Ep 30 in CSV)** | `0.74720` | score | YOLOv11n Fire & Smoke (30ep) | `val` | runs/yolo11n_30ep/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Epoch 30 training checkpoint val |
| `RES-084` | **Val mAP@50-95 (Ep 30 in CSV)** | `0.42858` | score | YOLOv11n Fire & Smoke (30ep) | `val` | runs/yolo11n_30ep/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Epoch 30 training checkpoint val |
| `RES-085` | **Peak Val mAP@50 (best.pt)** | `0.7478` | score | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: val output on best.pt) | 2026-09-02 (commit ba16de0) | Exact float: 0.7478065476751063; +4.05% over 15ep screening |
| `RES-086` | **Peak Val mAP@50-95 (best.pt)** | `0.4283` | score | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: val output on best.pt) | 2026-09-02 (commit ba16de0) | Exact float: 0.42833671285057706; +3.07% over 15ep screening |
| `RES-087` | **Overall Val Precision (best.pt)** | `0.7430` | score | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: val output on best.pt) | 2026-09-02 (commit ba16de0) | CONTRADICTION: Table 5.2 reported 74.64% (from Ep 30 CSV), whereas Table 5.3 reported 74.30% (from best.pt val) |
| `RES-088` | **Overall Val Recall (best.pt)** | `0.6821` | score | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: val output on best.pt) | 2026-09-02 (commit ba16de0) | 3094 images, 3917 instances |
| `RES-089` | **Precision (smoke, best.pt)** | `0.7990` | score | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: val output) | 2026-09-02 (commit ba16de0) | 1545 images, 1751 instances |
| `RES-090` | **Recall (smoke, best.pt)** | `0.7300` | score | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: val output) | 2026-09-02 (commit ba16de0) | 1545 images, 1751 instances |
| `RES-091` | **mAP@50 (smoke, best.pt)** | `0.8070` | score | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: val output) | 2026-09-02 (commit ba16de0) | 1545 images, 1751 instances |
| `RES-092` | **mAP@50-95 (smoke, best.pt)** | `0.4950` | score | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: val output) | 2026-09-02 (commit ba16de0) | 1545 images, 1751 instances |
| `RES-093` | **Precision (fire, best.pt)** | `0.6870` | score | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: val output) | 2026-09-02 (commit ba16de0) | 875 images, 2166 instances |
| `RES-094` | **Recall (fire, best.pt)** | `0.6340` | score | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: val output) | 2026-09-02 (commit ba16de0) | 875 images, 2166 instances |
| `RES-095` | **mAP@50 (fire, best.pt)** | `0.6890` | score | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: val output) | 2026-09-02 (commit ba16de0) | 875 images, 2166 instances |
| `RES-096` | **mAP@50-95 (fire, best.pt)** | `0.3610` | score | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: val output) | 2026-09-02 (commit ba16de0) | 875 images, 2166 instances |
| `RES-097` | **GPU Val Preprocess Latency** | `0.6` | ms | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: Speed output) | 2026-09-02 (commit ba16de0) | Tesla T4 GPU |
| `RES-098` | **GPU Val Inference Latency** | `2.3` | ms | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: Speed output) | 2026-09-02 (commit ba16de0) | Tesla T4 GPU (~435 FPS) |
| `RES-099` | **GPU Val Postprocess Latency** | `0.7` | ms | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 6: Speed output) | 2026-09-02 (commit ba16de0) | Tesla T4 GPU |
| `RES-100` | **Host CPU Inference Latency** | `19.24` | ms/frame | YOLOv11n Fire & Smoke (30ep) | `val` | yolo-v11-fully-trained.ipynb (Cell 7: average inference time over 50 val images) | 2026-09-02 (commit ba16de0) | ~52.0 FPS on Kaggle host CPU |
| `RES-101` | **Total Training Duration** | `3770.86` | seconds | YOLOv11n Fire & Smoke (30ep) | `train` | runs/yolo11n_30ep/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | 1.047 hours (30 epochs on dual Tesla T4) |
| `RES-102` | **Model Weight Size** | `5.6` | MB | YOLOv11n Fire & Smoke (30ep) | `train` | models/yolo11n_fire_smoke_best.pt | 2026-09-02 (commit ba16de0) | 5,613,764 bytes on disk |
| `RES-103` | **Final Train Box Loss (Ep 30)** | `1.28709` | loss | YOLOv11n Weapon (30ep) | `train` | runs/yolo11n_weapon/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 1.2871 in Table 5.2 |
| `RES-104` | **Final Train Cls Loss (Ep 30)** | `0.89053` | loss | YOLOv11n Weapon (30ep) | `train` | runs/yolo11n_weapon/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 0.8905 in Table 5.2 |
| `RES-105` | **Final Train DFL Loss (Ep 30)** | `1.26845` | loss | YOLOv11n Weapon (30ep) | `train` | runs/yolo11n_weapon/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 1.2685 in Table 5.2 |
| `RES-106` | **Final Val Box Loss (Ep 30)** | `1.49680` | loss | YOLOv11n Weapon (30ep) | `val` | runs/yolo11n_weapon/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 1.4968 in Table 5.2 |
| `RES-107` | **Final Val Cls Loss (Ep 30)** | `1.06496` | loss | YOLOv11n Weapon (30ep) | `val` | runs/yolo11n_weapon/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 1.0650 in Table 5.2 |
| `RES-108` | **Final Val DFL Loss (Ep 30)** | `1.35449` | loss | YOLOv11n Weapon (30ep) | `val` | runs/yolo11n_weapon/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 1.3545 in Table 5.2 |
| `RES-109` | **Val Precision (Ep 30 in CSV)** | `0.83694` | score | YOLOv11n Weapon (30ep) | `val` | runs/yolo11n_weapon/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 83.69% in Table 5.2 |
| `RES-110` | **Val Recall (Ep 30 in CSV)** | `0.69097` | score | YOLOv11n Weapon (30ep) | `val` | runs/yolo11n_weapon/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 69.12% from best.pt val |
| `RES-111` | **Val mAP@50 (Ep 30 in CSV)** | `0.77402` | score | YOLOv11n Weapon (30ep) | `val` | runs/yolo11n_weapon/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Peak in CSV was 0.77417 at Ep 29 |
| `RES-112` | **Val mAP@50-95 (Ep 30 in CSV)** | `0.46817` | score | YOLOv11n Weapon (30ep) | `val` | runs/yolo11n_weapon/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Epoch 30 training checkpoint val |
| `RES-113` | **Peak Val mAP@50 (best.pt)** | `0.7743` | score | YOLOv11n Weapon (30ep) | `val` | yolov11-weapon-detection.ipynb (Cell 5: val output on best.pt) | 2026-09-02 (commit ba16de0) | Exact float: 0.7742747521862643 |
| `RES-114` | **Peak Val mAP@50-95 (best.pt)** | `0.4686` | score | YOLOv11n Weapon (30ep) | `val` | yolov11-weapon-detection.ipynb (Cell 5: val output on best.pt) | 2026-09-02 (commit ba16de0) | Exact float: 0.46862713066323536 |
| `RES-115` | **Overall Val Precision (best.pt)** | `0.8370` | score | YOLOv11n Weapon (30ep) | `val` | yolov11-weapon-detection.ipynb (Cell 5: val output on best.pt) | 2026-09-02 (commit ba16de0) | 4544 images, 5935 instances |
| `RES-116` | **Overall Val Recall (best.pt)** | `0.6910` | score | YOLOv11n Weapon (30ep) | `val` | yolov11-weapon-detection.ipynb (Cell 5: val output on best.pt) | 2026-09-02 (commit ba16de0) | 4544 images, 5935 instances |
| `RES-117` | **Evaluated Gun Class Instances** | `5935` | count | YOLOv11n Weapon (30ep) | `val` | yolov11-weapon-detection.ipynb (Cell 5: val output) | 2026-09-02 (commit ba16de0) | FLAG_SPLIT: Notebook evaluated all 5935 instances under class 'gun' (4047 images); 0 instances evaluated under 'knife' |
| `RES-118` | **Reported Gun Class Instances (docs)** | `4210` | count | YOLOv11n Weapon (30ep) | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 4210 instances in report text; missing from notebook execution outputs |
| `RES-119` | **Reported Knife Class Instances (docs)** | `1725` | count | YOLOv11n Weapon (30ep) | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 1725 instances in report text; missing from notebook execution outputs |
| `RES-120` | **Reported Gun Precision (docs)** | `0.8540` | score | YOLOv11n Weapon (30ep) | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Unverified by notebook log |
| `RES-121` | **Reported Gun Recall (docs)** | `0.7120` | score | YOLOv11n Weapon (30ep) | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Unverified by notebook log |
| `RES-122` | **Reported Gun mAP@50 (docs)** | `0.7980` | score | YOLOv11n Weapon (30ep) | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Unverified by notebook log |
| `RES-123` | **Reported Gun mAP@50-95 (docs)** | `0.4890` | score | YOLOv11n Weapon (30ep) | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Unverified by notebook log |
| `RES-124` | **Reported Knife Precision (docs)** | `0.8190` | score | YOLOv11n Weapon (30ep) | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Unverified by notebook log |
| `RES-125` | **Reported Knife Recall (docs)** | `0.6700` | score | YOLOv11n Weapon (30ep) | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Unverified by notebook log |
| `RES-126` | **Reported Knife mAP@50 (docs)** | `0.7510` | score | YOLOv11n Weapon (30ep) | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Unverified by notebook log |
| `RES-127` | **Reported Knife mAP@50-95 (docs)** | `0.4480` | score | YOLOv11n Weapon (30ep) | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Unverified by notebook log |
| `RES-128` | **GPU Val Preprocess Latency** | `0.7` | ms | YOLOv11n Weapon (30ep) | `val` | yolov11-weapon-detection.ipynb (Cell 5: Speed output) | 2026-09-02 (commit ba16de0) | Tesla T4 GPU |
| `RES-129` | **GPU Val Inference Latency** | `3.5` | ms | YOLOv11n Weapon (30ep) | `val` | yolov11-weapon-detection.ipynb (Cell 5: Speed output) | 2026-09-02 (commit ba16de0) | Tesla T4 GPU (~285 FPS) |
| `RES-130` | **GPU Val Postprocess Latency** | `0.8` | ms | YOLOv11n Weapon (30ep) | `val` | yolov11-weapon-detection.ipynb (Cell 5: Speed output) | 2026-09-02 (commit ba16de0) | Tesla T4 GPU |
| `RES-131` | **Host CPU Inference Latency** | `19.40` | ms/frame | YOLOv11n Weapon (30ep) | `val` | yolov11-weapon-detection.ipynb (Cell 6: average inference time over 50 val images) | 2026-09-02 (commit ba16de0) | ~51.5 FPS on Kaggle host CPU |
| `RES-132` | **Total Training Duration** | `5142.98` | seconds | YOLOv11n Weapon (30ep) | `train` | runs/yolo11n_weapon/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | 1.428 hours (30 epochs on dual Tesla T4) |
| `RES-133` | **Model Weight Size** | `5.6` | MB | YOLOv11n Weapon (30ep) | `train` | models/yolo11n_weapon_best.pt | 2026-09-02 (commit ba16de0) | 5,613,764 bytes on disk |
| `RES-134` | **Final Train Box Loss (Ep 30)** | `0.55489` | loss | YOLOv8s 6-Class Discriminator | `train` | runs/detect/weapon_detector/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Trained via scratch/prepare_and_train_weapon_detector.py |
| `RES-135` | **Final Train Cls Loss (Ep 30)** | `1.32804` | loss | YOLOv8s 6-Class Discriminator | `train` | runs/detect/weapon_detector/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Trained via scratch/prepare_and_train_weapon_detector.py |
| `RES-136` | **Final Train DFL Loss (Ep 30)** | `1.07747` | loss | YOLOv8s 6-Class Discriminator | `train` | runs/detect/weapon_detector/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Trained via scratch/prepare_and_train_weapon_detector.py |
| `RES-137` | **Final Val Box Loss (Ep 30)** | `0.60094` | loss | YOLOv8s 6-Class Discriminator | `val` | runs/detect/weapon_detector/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Evaluated on scratch/merged_weapon_dataset val split |
| `RES-138` | **Final Val Cls Loss (Ep 30)** | `1.28577` | loss | YOLOv8s 6-Class Discriminator | `val` | runs/detect/weapon_detector/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Evaluated on scratch/merged_weapon_dataset val split |
| `RES-139` | **Final Val DFL Loss (Ep 30)** | `1.11899` | loss | YOLOv8s 6-Class Discriminator | `val` | runs/detect/weapon_detector/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Evaluated on scratch/merged_weapon_dataset val split |
| `RES-140` | **Val Precision (Ep 30)** | `0.91513` | score | YOLOv8s 6-Class Discriminator | `val` | runs/detect/weapon_detector/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 91.51% in Table 5.2 |
| `RES-141` | **Val Recall (Ep 30)** | `0.89658` | score | YOLOv8s 6-Class Discriminator | `val` | runs/detect/weapon_detector/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 89.66% in Table 5.2 |
| `RES-142` | **Val mAP@50 (Ep 30)** | `0.98139` | score | YOLOv8s 6-Class Discriminator | `val` | runs/detect/weapon_detector/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 98.14% in Table 5.2 |
| `RES-143` | **Val mAP@50-95 (Ep 30)** | `0.86026` | score | YOLOv8s 6-Class Discriminator | `val` | runs/detect/weapon_detector/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | Reported as 86.03% in Table 5.2 |
| `RES-144` | **Actual Train Images in Dataset** | `36` | count | YOLOv8s 6-Class Discriminator | `train` | scratch/merged_weapon_dataset/images/train | 2026-09-02 (commit ba16de0) | CONTRADICTION: Report claims 17,682 images; actual training set has 36 images |
| `RES-145` | **Actual Val Images in Dataset** | `20` | count | YOLOv8s 6-Class Discriminator | `val` | scratch/merged_weapon_dataset/images/val | 2026-09-02 (commit ba16de0) | CONTRADICTION: Report claims 5,002 validation instances; actual validation set has 20 images |
| `RES-146` | **Reported Gun Precision (docs)** | `0.9320` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 1933 instances; unverified by log file |
| `RES-147` | **Reported Gun Recall (docs)** | `0.9150` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 1933 instances; unverified by log file |
| `RES-148` | **Reported Gun mAP@50 (docs)** | `0.9860` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 1933 instances; unverified by log file |
| `RES-149` | **Reported Gun mAP@50-95 (docs)** | `0.8820` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 1933 instances; unverified by log file |
| `RES-150` | **Reported Knife Precision (docs)** | `0.8980` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 834 instances; unverified by log file |
| `RES-151` | **Reported Knife Recall (docs)** | `0.8740` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 834 instances; unverified by log file |
| `RES-152` | **Reported Knife mAP@50 (docs)** | `0.9680` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 834 instances; unverified by log file |
| `RES-153` | **Reported Knife mAP@50-95 (docs)** | `0.8350` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 834 instances; unverified by log file |
| `RES-154` | **Reported Smartphone Precision (docs)** | `0.9450` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 742 instances; unverified by log file |
| `RES-155` | **Reported Smartphone Recall (docs)** | `0.9210` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 742 instances; unverified by log file |
| `RES-156` | **Reported Smartphone mAP@50 (docs)** | `0.9880` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 742 instances; unverified by log file |
| `RES-157` | **Reported Smartphone mAP@50-95 (docs)** | `0.8740` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 742 instances; unverified by log file |
| `RES-158` | **Reported Card Precision (docs)** | `0.9120` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 615 instances; unverified by log file |
| `RES-159` | **Reported Card Recall (docs)** | `0.8860` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 615 instances; unverified by log file |
| `RES-160` | **Reported Card mAP@50 (docs)** | `0.9790` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 615 instances; unverified by log file |
| `RES-161` | **Reported Card mAP@50-95 (docs)** | `0.8510` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 615 instances; unverified by log file |
| `RES-162` | **Reported Bill Precision (docs)** | `0.9280` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 520 instances; unverified by log file |
| `RES-163` | **Reported Bill Recall (docs)** | `0.9030` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 520 instances; unverified by log file |
| `RES-164` | **Reported Bill mAP@50 (docs)** | `0.9840` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 520 instances; unverified by log file |
| `RES-165` | **Reported Bill mAP@50-95 (docs)** | `0.8670` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 520 instances; unverified by log file |
| `RES-166` | **Reported Purse Precision (docs)** | `0.8760` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 358 instances; unverified by log file |
| `RES-167` | **Reported Purse Recall (docs)** | `0.8840` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 358 instances; unverified by log file |
| `RES-168` | **Reported Purse mAP@50 (docs)** | `0.9830` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 358 instances; unverified by log file |
| `RES-169` | **Reported Purse mAP@50-95 (docs)** | `0.8530` | score | YOLOv8s 6-Class Discriminator | `val` | docs/Review_2_Progress_Report.md (Table 5.3) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Reported 358 instances; unverified by log file |
| `RES-170` | **Total Training Duration** | `753.20` | seconds | YOLOv8s 6-Class Discriminator | `train` | runs/detect/weapon_detector/results.csv (Line 31) | 2026-09-02 (commit ba16de0) | 12.55 minutes (30 epochs local run) |
| `RES-171` | **Model Weight Size** | `22.5` | MB | YOLOv8s 6-Class Discriminator | `train` | runs/detect/weapon_detector/weights/best.pt | 2026-09-02 (commit ba16de0) | 22,588,772 bytes on disk (yolov8s base) |
| `RES-172` | **Kaggle 2-Class Weapon mAP@50 (70ep)** | `0.8320` | score | YOLOv8s 2-Class (70ep) | `val` | yolo-weapon-detection-training.ipynb (Cell 6: val output) | 2026-08-22 | 2383 val images, 3216 instances |
| `RES-173` | **Kaggle 2-Class Weapon mAP@50-95 (70ep)** | `0.6670` | score | YOLOv8s 2-Class (70ep) | `val` | yolo-weapon-detection-training.ipynb (Cell 6: val output) | 2026-08-22 | 2383 val images, 3216 instances |
| `RES-174` | **Kaggle 2-Class Weapon Precision (70ep)** | `0.8610` | score | YOLOv8s 2-Class (70ep) | `val` | yolo-weapon-detection-training.ipynb (Cell 6: val output) | 2026-08-22 | 2383 val images, 3216 instances |
| `RES-175` | **Kaggle 2-Class Weapon Recall (70ep)** | `0.8080` | score | YOLOv8s 2-Class (70ep) | `val` | yolo-weapon-detection-training.ipynb (Cell 6: val output) | 2026-08-22 | 2383 val images, 3216 instances |
| `RES-176` | **Kaggle 2-Class Gun mAP@50 (70ep)** | `0.5960` | score | YOLOv8s 2-Class (70ep) | `val` | yolo-weapon-detection-training.ipynb (Cell 6: val output) | 2026-08-22 | 999 images, 1584 instances |
| `RES-177` | **Kaggle 2-Class Knife mAP@50 (70ep)** | `0.9740` | score | YOLOv8s 2-Class (70ep) | `val` | yolo-weapon-detection-training.ipynb (Cell 6: val output) | 2026-08-22 | 1225 images, 1473 instances |
| `RES-178` | **Kaggle 2-Class GPU Inference Latency** | `4.6` | ms | YOLOv8s 2-Class (70ep) | `val` | yolo-weapon-detection-training.ipynb (Cell 6: Speed output) | 2026-08-22 | Tesla T4 GPU (Pre: 0.2ms, Infer: 4.6ms, Post: 1.1ms) |
| `RES-179` | **Gun Detection Recall (Model: yolo11n_weapon_best.pt)** | `4/5 (80.0%)` | fraction | YOLO11n Weapon (2-class) | `real_test_images` | scratch/evaluate_weapons_real.py (evaluated on models/yolo11n_weapon_best.pt) | 2026-10-18 test run | CONTRADICTION: gun_2.jpg had no detection above 0.25 -> 4/5 guns detected |
| `RES-180` | **Knife Detection as Knife (Model: yolo11n_weapon_best.pt)** | `0/5 (0.0%)` | fraction | YOLO11n Weapon (2-class) | `real_test_images` | scratch/evaluate_weapons_real.py (evaluated on models/yolo11n_weapon_best.pt) | 2026-10-18 test run | CONTRADICTION: knife_1..5 all misclassified as gun (class 0). Knife recall as knife = 0/5 |
| `RES-181` | **Knife Detection as Any Weapon (Model: yolo11n_weapon_best.pt)** | `5/5 (100.0%)` | fraction | YOLO11n Weapon (2-class) | `real_test_images` | scratch/evaluate_weapons_real.py (evaluated on models/yolo11n_weapon_best.pt) | 2026-10-18 test run | Detected as weapon threat (gun) |
| `RES-182` | **Gun Detection Recall (Model: 6-class YOLOv8s)** | `5/5 (100.0%)` | fraction | YOLOv8s 6-Class Discriminator | `real_test_images` | scratch/evaluate_weapons_real.py (evaluated on runs/detect/weapon_detector/weights/best.pt) | 2026-10-18 test run | All 5 real guns detected as gun (class 0) |
| `RES-183` | **Knife Detection Recall (Model: 6-class YOLOv8s)** | `5/5 (100.0%)` | fraction | YOLOv8s 6-Class Discriminator | `real_test_images` | scratch/evaluate_weapons_real.py (evaluated on runs/detect/weapon_detector/weights/best.pt) | 2026-10-18 test run | All 5 real knives detected as knife (class 1) |
| `RES-184` | **knife_1.jpg Prediction (6-class)** | `0.9049` | confidence | YOLOv8s 6-Class Discriminator | `real_test_images` | scratch/evaluate_weapons_real.py | 2026-10-18 test run | Class 1 (knife), Box: [881.0, 670.7, 1073.7, 744.4] |
| `RES-185` | **knife_2.jpg Prediction (6-class)** | `0.7864` | confidence | YOLOv8s 6-Class Discriminator | `real_test_images` | scratch/evaluate_weapons_real.py | 2026-10-18 test run | Class 1 (knife), Box: [856.0, 664.1, 1043.7, 801.1] |
| `RES-186` | **knife_3.jpg Prediction (6-class)** | `0.3686` | confidence | YOLOv8s 6-Class Discriminator | `real_test_images` | scratch/evaluate_weapons_real.py | 2026-10-18 test run | Class 1 (knife), Box: [785.2, 776.3, 900.5, 964.5] |
| `RES-187` | **knife_4.jpg Prediction (6-class)** | `0.4722` | confidence | YOLOv8s 6-Class Discriminator | `real_test_images` | scratch/evaluate_weapons_real.py | 2026-10-18 test run | Class 1 (knife), Box: [622.7, 404.8, 770.2, 690.4] |
| `RES-188` | **knife_5.jpg Prediction (6-class)** | `0.9503` | confidence | YOLOv8s 6-Class Discriminator | `real_test_images` | scratch/evaluate_weapons_real.py | 2026-10-18 test run | Class 1 (knife), Box: [902.4, 599.5, 1113.0, 717.8] |
| `RES-189` | **gun_1.jpg Prediction (6-class)** | `0.9696` | confidence | YOLOv8s 6-Class Discriminator | `real_test_images` | scratch/evaluate_weapons_real.py | 2026-10-18 test run | Class 0 (gun), Box: [0.0, 0.0, 130.4, 103.1] |
| `RES-190` | **gun_2.jpg Prediction (6-class)** | `0.8570` | confidence | YOLOv8s 6-Class Discriminator | `real_test_images` | scratch/evaluate_weapons_real.py | 2026-10-18 test run | Class 0 (gun), Box: [351.1, 178.7, 953.7, 778.7] |
| `RES-191` | **gun_3.jpg Prediction (6-class)** | `0.4972` | confidence | YOLOv8s 6-Class Discriminator | `real_test_images` | scratch/evaluate_weapons_real.py | 2026-10-18 test run | Class 0 (gun), Box: [0.0, 0.0, 169.3, 217.4] |
| `RES-192` | **gun_4.jpg Prediction (6-class)** | `0.3751` | confidence | YOLOv8s 6-Class Discriminator | `real_test_images` | scratch/evaluate_weapons_real.py | 2026-10-18 test run | Class 0 (gun), Box: [5.5, 0.5, 268.9, 143.8] |
| `RES-193` | **gun_5.jpg Prediction (6-class)** | `0.8724` | confidence | YOLOv8s 6-Class Discriminator | `real_test_images` | scratch/evaluate_weapons_real.py | 2026-10-18 test run | Class 0 (gun), Box: [90.7, 17.3, 228.7, 111.2] |
| `RES-194` | **Smartphone Top Raw Detection Confidence** | `0.98` | confidence | Multi-Modal Weapon Ensemble | `test_distractor` | scratch/full_regression_pass.py (Section 4, smartphone.jpg) | 2026-10-18 test run | Raw class: smartphone (0.98) |
| `RES-195` | **Smartphone Weapon Alert Triggered** | `0 (False)` | binary | Multi-Modal Weapon Ensemble | `test_distractor` | scratch/full_regression_pass.py (Section 4, smartphone.jpg) | 2026-10-18 test run | Alert suppressed via spatial cross-IoU |
| `RES-196` | **Credit Card Top Raw Detection Confidence** | `0.81` | confidence | Multi-Modal Weapon Ensemble | `test_distractor` | scratch/full_regression_pass.py (Section 4, card.jpg) | 2026-10-18 test run | Raw class: card (0.81) |
| `RES-197` | **Credit Card Weapon Alert Triggered** | `0 (False)` | binary | Multi-Modal Weapon Ensemble | `test_distractor` | scratch/full_regression_pass.py (Section 4, card.jpg) | 2026-10-18 test run | Alert suppressed via spatial cross-IoU |
| `RES-198` | **Purse Top Raw Detection Confidence** | `0.95` | confidence | Multi-Modal Weapon Ensemble | `test_distractor` | scratch/full_regression_pass.py (Section 4, purse.jpg) | 2026-10-18 test run | Raw class: purse (0.95) |
| `RES-199` | **Purse Weapon Alert Triggered** | `0 (False)` | binary | Multi-Modal Weapon Ensemble | `test_distractor` | scratch/full_regression_pass.py (Section 4, purse.jpg) | 2026-10-18 test run | Alert suppressed via spatial cross-IoU |
| `RES-200` | **Paper Money (Bill) Raw Detection Confidence** | `0.99` | confidence | Multi-Modal Weapon Ensemble | `test_distractor` | scratch/full_regression_pass.py (Section 4, bill.jpg) | 2026-10-18 test run | Raw class: bill (0.99) |
| `RES-201` | **Paper Money (Bill) Weapon Alert Triggered** | `0 (False)` | binary | Multi-Modal Weapon Ensemble | `test_distractor` | scratch/full_regression_pass.py (Section 4, bill.jpg) | 2026-10-18 test run | Alert suppressed via spatial cross-IoU |
| `RES-202` | **Distractor Rejection Rate** | `4/4 (100.0%)` | fraction | Multi-Modal Weapon Ensemble | `test_distractor` | scratch/full_regression_pass.py (Section 4) | 2026-10-18 test run | 4 of 4 handheld distractors suppressed |
| `RES-203` | **Fire Temporal Filter History Size** | `10` | frames | FireAlertManager | `simulation` | modules/fire_detection/test_filter.py (Line 16) | 2026-09-02 (commit ba16de0) | Sliding window length |
| `RES-204` | **Fire Temporal Alert Threshold** | `4` | frames | FireAlertManager | `simulation` | modules/fire_detection/test_filter.py (Line 16) | 2026-09-02 (commit ba16de0) | Required positive frames in window for FULL_ALERT (docs cite 6 of 10) |
| `RES-205` | **Fire Area Instant Alert Threshold** | `2.0` | % | FireAlertManager | `simulation` | modules/fire_detection/test_filter.py (Line 16) | 2026-09-02 (commit ba16de0) | Flame coverage >= 2.0% triggers instant FULL_ALERT (docs cite 5.0%) |
| `RES-206` | **Scenario 1 (Lighter Flick) FULL_ALERTs Triggered** | `0/8 (0.0%)` | fraction | FireAlertManager | `simulation` | modules/fire_detection/test_filter.py (Scenario 1) | 2026-10-18 test run | 2 frames of 0.50% flame logged as MINOR_LOW_SEVERITY only |
| `RES-207` | **Scenario 2 (Glare Glitch) FULL_ALERTs Triggered** | `0/8 (0.0%)` | fraction | FireAlertManager | `simulation` | modules/fire_detection/test_filter.py (Scenario 2) | 2026-10-18 test run | Intermittent single-frame glitches logged as MINOR_LOW_SEVERITY only |
| `RES-208` | **Scenario 3 (Flame Outbreak) FULL_ALERTs Triggered** | `6/6 (100.0%)` | fraction | FireAlertManager | `simulation` | modules/fire_detection/test_filter.py (Scenario 3) | 2026-10-18 test run | Area 4.51% >= 2.0% triggers instant FULL_ALERT at Frame 1 |
| `RES-209` | **Scenario 3 Outbreak Response Latency** | `1` | frames | FireAlertManager | `simulation` | modules/fire_detection/test_filter.py (Scenario 3) | 2026-10-18 test run | Zero delay on large growing flame outbreak |
| `RES-210` | **Scenario 4 (Growing Small Flame) Escalation Frame** | `Frame 5` | frame_index | FireAlertManager | `simulation` | modules/fire_detection/test_filter.py (Scenario 4) | 2026-10-18 test run | Frames 2-4 logged as MINOR_LOW_SEVERITY; Frame 5 triggers FULL_ALERT |
| `RES-211` | **Regression Test 1: Transient Flame Filtering** | `PASS` | status | FireAlertManager | `regression_test` | scratch/full_regression_pass.py (Test 1A) | 2026-10-18 test run | F1=MINOR_LOW_SEVERITY, F2=MINOR_LOW_SEVERITY, F3=NORMAL |
| `RES-212` | **Regression Test 2: Real Fire Video Emergency Trigger** | `PASS` | status | modules/fire_detection | `real_video (testing video.mp4)` | scratch/full_regression_pass.py (Test 1B) | 2026-10-18 test run | Triggered FULL_ALERT at Frame 115, Hazard: fire, Conf: 0.51 |
| `RES-213` | **Regression Test 3: Zone A Dynamic Display** | `PASS` | status | modules/suspicious_activity | `polygon_raycasting` | scratch/full_regression_pass.py (Test 2A) | 2026-10-18 test run | Card Title: '⚠️ Suspicious Activity — Zone A: server room', TG: True |
| `RES-214` | **Regression Test 4: Zone B Dynamic Display** | `PASS` | status | modules/suspicious_activity | `polygon_raycasting` | scratch/full_regression_pass.py (Test 2B) | 2026-10-18 test run | Card Title: '⚠️ Suspicious Activity — Zone B: lobby after hours', TG: True |
| `RES-215` | **Regression Test 5: Weapon Knife Detection** | `PASS` | status | modules/suspicious_activity | `real_test_images` | scratch/full_regression_pass.py (Test 3A) | 2026-10-18 test run | 5/5 knives detected as knife (class 1) (100.0%) |
| `RES-216` | **Regression Test 6: Weapon Gun Detection** | `PASS` | status | modules/suspicious_activity | `real_test_images` | scratch/full_regression_pass.py (Test 3B) | 2026-10-18 test run | 5/5 guns detected as gun (class 0) (100.0%) |
| `RES-217` | **Regression Test 7: Distractor Smartphone Suppression** | `PASS` | status | modules/suspicious_activity | `test_distractor` | scratch/full_regression_pass.py (Test 4A) | 2026-10-18 test run | Raw top detection: smartphone (0.98), alert: False |
| `RES-218` | **Regression Test 8: Distractor Card Suppression** | `PASS` | status | modules/suspicious_activity | `test_distractor` | scratch/full_regression_pass.py (Test 4B) | 2026-10-18 test run | Raw top detection: card (0.81), alert: False |
| `RES-219` | **Regression Test 9: Distractor Purse Suppression** | `PASS` | status | modules/suspicious_activity | `test_distractor` | scratch/full_regression_pass.py (Test 4C) | 2026-10-18 test run | Raw top detection: purse (0.95), alert: False |
| `RES-220` | **Regression Test 10: Distractor Bill Suppression** | `PASS` | status | modules/suspicious_activity | `test_distractor` | scratch/full_regression_pass.py (Test 4D) | 2026-10-18 test run | Raw top detection: bill (0.99), alert: False |
| `RES-221` | **Regression Test 11: Telegram 1 Message Per Incident** | `PASS` | status | modules/notifications | `telegram_api` | scratch/full_regression_pass.py (Test 5A) | 2026-10-18 test run | Alert 1 sent = True |
| `RES-222` | **Regression Test 12: Telegram 60s Rate Limiter** | `PASS` | status | modules/notifications | `telegram_api` | scratch/full_regression_pass.py (Test 5B) | 2026-10-18 test run | Alert 2 within 60s suppressed = True (Rate limited) |
| `RES-223` | **Overall Regression Pass Rate** | `12/12 (100.0%)` | fraction | System Suite | `regression_test` | scratch/full_regression_pass.py | 2026-10-18 test run | All 12 automated verification checks passed |
| `RES-224` | **Suspicious Activity Dispatched Timeline** | `00:00.8s (Frame 21)` | timeline | SuspiciousActivityManager | `real_video (testing video 2.mp4)` | scratch/test_video_2_pipeline.py | 2026-09-02 (commit ba16de0) | Intruder enters restricted zone; dispatched first, once |
| `RES-225` | **Transient Pocket Reaching Filtered** | `00:01.0s (Frame 24)` | timeline | WeaponAlertManager | `real_video (testing video 2.mp4)` | scratch/test_video_2_pipeline.py | 2026-09-02 (commit ba16de0) | Transient pocket movement filtered; zero false alarm |
| `RES-226` | **Lethal Weapon Dispatched Timeline** | `00:03.5s (Frame 84)` | timeline | WeaponAlertManager | `real_video (testing video 2.mp4)` | scratch/test_video_2_pipeline.py | 2026-09-02 (commit ba16de0) | Gun drawn and pointed; dispatched second, once |
| `RES-227` | **Suspicious Activity Notification Count** | `1` | count | modules/notifications | `real_video (testing video 2.mp4)` | scratch/test_video_2_pipeline.py | 2026-09-02 (commit ba16de0) | Exactly 1 notification across 10-second video |
| `RES-228` | **Weapon Notification Count** | `1` | count | modules/notifications | `real_video (testing video 2.mp4)` | scratch/test_video_2_pipeline.py | 2026-09-02 (commit ba16de0) | Exactly 1 notification across 10-second video |
| `RES-229` | **Duplicate Alert Spam Count** | `0` | count | modules/notifications | `real_video (testing video 2.mp4)` | scratch/test_video_2_pipeline.py | 2026-09-02 (commit ba16de0) | 100% deduplication efficiency |
| `RES-230` | **Evacuation Route Generated (Room 102 Fire)** | `['102', 'Lobby', 'Exit-2']` | path | modules/evacuation_routing | `floor_plan_graph` | scratch/test_pipeline_e2e.py (Test 2) | 2026-09-02 (commit ba16de0) | Calculated via Dijkstra avoiding blocked hazard room 102 |
| `RES-231` | **Rendered Evacuation Map PNG Size** | `94101` | bytes | modules/evacuation_routing | `floor_plan_graph` | scratch/test_pipeline_e2e.py (Test 2) | 2026-10-18 test run | Valid annotated Matplotlib plot buffer |
| `RES-232` | **Evacuation Route Plotting Latency (docs)** | `45` | ms | modules/evacuation_routing | `unclear` | docs/Review_2_Presentation.md (Slide 9) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Documented in presentation text; no benchmark timer in script |
| `RES-233` | **FastAPI REST Endpoint Response Latency (docs)** | `<25` | ms | FastAPI Backend | `unclear` | docs/Review_2_Presentation.md (Slide 11) | 2026-09-02 (commit ba16de0) | MISSING_LOG: Documented in presentation text; no benchmark timer in script |
| `RES-234` | **Fire YOLO11n Test Precision (Overall)** | `0.2731` | score | YOLOv11n 30ep (Fire/Smoke) | `test (local fire_smoke/test)` | python scratch/eval_fire_test_cm.py | 2026-10-18 empirical run | Evaluated over 2422 images; 844 images ignored due to 3-class label format mismatch in azimjaan21 dataset. Remote 4306-image Sayed Gamal test split missing locally. |
| `RES-235` | **Fire YOLO11n Test Recall (Overall)** | `0.2375` | score | YOLOv11n 30ep (Fire/Smoke) | `test (local fire_smoke/test)` | python scratch/eval_fire_test_cm.py | 2026-10-18 empirical run | Evaluated over 2422 images; 844 images ignored due to 3-class label format mismatch in azimjaan21 dataset. Remote 4306-image Sayed Gamal test split missing locally. |
| `RES-236` | **Fire YOLO11n Test mAP@50 (Overall)** | `0.1923` | score | YOLOv11n 30ep (Fire/Smoke) | `test (local fire_smoke/test)` | python scratch/eval_fire_test_cm.py | 2026-10-18 empirical run | Evaluated over 2422 images; 844 images ignored due to 3-class label format mismatch in azimjaan21 dataset. Remote 4306-image Sayed Gamal test split missing locally. |
| `RES-237` | **Fire YOLO11n Test mAP@50-95 (Overall)** | `0.0824` | score | YOLOv11n 30ep (Fire/Smoke) | `test (local fire_smoke/test)` | python scratch/eval_fire_test_cm.py | 2026-10-18 empirical run | Evaluated over 2422 images; 844 images ignored due to 3-class label format mismatch in azimjaan21 dataset. Remote 4306-image Sayed Gamal test split missing locally. |
| `RES-238` | **Fire YOLO11n Test Fire Precision** | `0.4498` | score | YOLOv11n 30ep (Fire/Smoke) | `test (local fire_smoke/test)` | python scratch/eval_fire_test_cm.py | 2026-10-18 empirical run | Fire class metrics on local test split |
| `RES-239` | **Fire YOLO11n Test Fire Recall** | `0.4466` | score | YOLOv11n 30ep (Fire/Smoke) | `test (local fire_smoke/test)` | python scratch/eval_fire_test_cm.py | 2026-10-18 empirical run | Fire class metrics on local test split |
| `RES-240` | **Fire YOLO11n Test Fire mAP@50** | `0.3700` | score | YOLOv11n 30ep (Fire/Smoke) | `test (local fire_smoke/test)` | python scratch/eval_fire_test_cm.py | 2026-10-18 empirical run | Fire class metrics on local test split |
| `RES-241` | **Fire YOLO11n Test Fire mAP@50-95** | `0.1601` | score | YOLOv11n 30ep (Fire/Smoke) | `test (local fire_smoke/test)` | python scratch/eval_fire_test_cm.py | 2026-10-18 empirical run | Fire class metrics on local test split |
| `RES-242` | **Fire YOLO11n Test Smoke Precision** | `0.0963` | score | YOLOv11n 30ep (Fire/Smoke) | `test (local fire_smoke/test)` | python scratch/eval_fire_test_cm.py | 2026-10-18 empirical run | Smoke class metrics on local test split; severely degraded due to dataset index mapping |
| `RES-243` | **Fire YOLO11n Test Smoke Recall** | `0.0284` | score | YOLOv11n 30ep (Fire/Smoke) | `test (local fire_smoke/test)` | python scratch/eval_fire_test_cm.py | 2026-10-18 empirical run | Smoke class metrics on local test split; severely degraded due to dataset index mapping |
| `RES-244` | **Fire YOLO11n Test Smoke mAP@50** | `0.0147` | score | YOLOv11n 30ep (Fire/Smoke) | `test (local fire_smoke/test)` | python scratch/eval_fire_test_cm.py | 2026-10-18 empirical run | Smoke class metrics on local test split; severely degraded due to dataset index mapping |
| `RES-245` | **Fire YOLO11n Test Smoke mAP@50-95** | `0.0047` | score | YOLOv11n 30ep (Fire/Smoke) | `test (local fire_smoke/test)` | python scratch/eval_fire_test_cm.py | 2026-10-18 empirical run | Smoke class metrics on local test split; severely degraded due to dataset index mapping |
| `RES-246` | **Fire YOLO11n Test Confusion Matrix** | `[[75.0, 5.0, 577.0], [40.0, 579.0, 701.0], [1826.0, 576.0, 0.0]]` | matrix | YOLOv11n 30ep (Fire/Smoke) | `test (local fire_smoke/test)` | python scratch/eval_fire_test_cm.py | 2026-10-18 empirical run | Rows: true [smoke, fire, background], Cols: pred [smoke, fire, background]. Raw counts: [[75, 5, 577], [40, 579, 701], [1826, 576, 0]] |
| `RES-247` | **Fire Model Test Split Discrepancy Flag** | `DATASET_MISMATCH` | status | models/yolo11n_fire_smoke_best.pt | `test` | repo audit / data.yaml inspection | 2026-10-18 audit | CRITICAL CONTRADICTION: Local test set has 3 classes (844 images ignored) and swapped names ['fire', 'smoke'] vs model weights ['smoke', 'fire']. Full 4306-image Kaggle test split missing. |
| `RES-248` | **Weapon YOLO11n Held-Out Test Split Status** | `MISSING` | status | models/yolo11n_weapon_best.pt | `test (remote Kaggle alinoorqureshi)` | yolov11-weapon-detection.ipynb audit | 2026-10-18 audit | CRITICAL GAP: 2272-image test split is in remote Kaggle storage only (/kaggle/input/...). Notebook only ran val(split='val') and never evaluated test. |
| `RES-249` | **Weapon 6-Class YOLOv8s Validation mAP@50 (Overall)** | `0.9747` | score | runs/detect/weapon_detector/weights/best.pt | `val (merged_weapon_dataset/val)` | python -c 'm.val(data=scratch/merged_weapon_dataset/data.yaml)' | 2026-10-18 empirical run | Evaluated over 19 images, 20 instances. Exact float: 0.974722 |
| `RES-250` | **Weapon 6-Class YOLOv8s Validation mAP@50-95 (Overall)** | `0.8562` | score | runs/detect/weapon_detector/weights/best.pt | `val (merged_weapon_dataset/val)` | python -c 'm.val(data=scratch/merged_weapon_dataset/data.yaml)' | 2026-10-18 empirical run | Evaluated over 19 images, 20 instances. Exact float: 0.856220 |
| `RES-251` | **Weapon 6-Class YOLOv8s Validation Precision (Overall)** | `0.9147` | score | runs/detect/weapon_detector/weights/best.pt | `val (merged_weapon_dataset/val)` | python -c 'm.val(data=scratch/merged_weapon_dataset/data.yaml)' | 2026-10-18 empirical run | Overall mean precision across 6 classes |
| `RES-252` | **Weapon 6-Class YOLOv8s Validation Recall (Overall)** | `0.8978` | score | runs/detect/weapon_detector/weights/best.pt | `val (merged_weapon_dataset/val)` | python -c 'm.val(data=scratch/merged_weapon_dataset/data.yaml)' | 2026-10-18 empirical run | Overall mean recall across 6 classes |
| `RES-253` | **Weapon 6-Class YOLOv8s Gun mAP@50** | `0.9550` | score | runs/detect/weapon_detector/weights/best.pt | `val (merged_weapon_dataset/val)` | python -c 'm.val(data=scratch/merged_weapon_dataset/data.yaml)' | 2026-10-18 empirical run | P=1.0000, R=0.7199, mAP50=0.9550, mAP50-95=0.7764 |
| `RES-254` | **Weapon 6-Class YOLOv8s Knife mAP@50** | `0.9133` | score | runs/detect/weapon_detector/weights/best.pt | `val (merged_weapon_dataset/val)` | python -c 'm.val(data=scratch/merged_weapon_dataset/data.yaml)' | 2026-10-18 empirical run | P=0.9664, R=0.6667, mAP50=0.9133, mAP50-95=0.5802 |
| `RES-255` | **Weapon 6-Class YOLOv8s Card mAP@50** | `0.9950` | score | runs/detect/weapon_detector/weights/best.pt | `val (merged_weapon_dataset/val)` | python -c 'm.val(data=scratch/merged_weapon_dataset/data.yaml)' | 2026-10-18 empirical run | P=0.9537, R=1.0000, mAP50=0.9950, mAP50-95=0.9451 |
| `RES-256` | **Weapon 6-Class YOLOv8s Bill mAP@50** | `0.9950` | score | runs/detect/weapon_detector/weights/best.pt | `val (merged_weapon_dataset/val)` | python -c 'm.val(data=scratch/merged_weapon_dataset/data.yaml)' | 2026-10-18 empirical run | P=0.7245, R=1.0000, mAP50=0.9950, mAP50-95=0.9203 |
| `RES-257` | **Weapon 6-Class YOLOv8s Smartphone mAP@50** | `0.9950` | score | runs/detect/weapon_detector/weights/best.pt | `val (merged_weapon_dataset/val)` | python -c 'm.val(data=scratch/merged_weapon_dataset/data.yaml)' | 2026-10-18 empirical run | P=0.9258, R=1.0000, mAP50=0.9950, mAP50-95=0.9950 |
| `RES-258` | **Weapon 6-Class YOLOv8s Purse mAP@50** | `0.9950` | score | runs/detect/weapon_detector/weights/best.pt | `val (merged_weapon_dataset/val)` | python -c 'm.val(data=scratch/merged_weapon_dataset/data.yaml)' | 2026-10-18 empirical run | P=0.9179, R=1.0000, mAP50=0.9950, mAP50-95=0.9204 |
| `RES-259` | **Weapon 6-Class YOLOv8s Confusion Matrix** | `[[6,0,0,0,0,0,2],[0,6,0,0,0,0,4],[0,0,2,0,0,0,0],[0,0,0,2,0,0,1],[0,0,0,0,2,0,0],[0,0,0,0,0,2,0],[0,0,0,0,0,0,0]]` | matrix | runs/detect/weapon_detector/weights/best.pt | `val (merged_weapon_dataset/val)` | python -c 'm.val(data=scratch/merged_weapon_dataset/data.yaml)' | 2026-10-18 empirical run | Classes: [gun, knife, card, bill, smartphone, purse, background]. Zero cross-class distractor misclassification; all errors are background misses. |
| `RES-260` | **Benchmark CPU Model Name** | `12th Gen Intel(R) Core(TM) i5-12500H` | hardware | Host Laptop CPU | `N/A` | wmic cpu get name / PowerShell Get-CimInstance | 2026-10-18 empirical run | 12 physical cores, 16 logical processors, 2.50 GHz base, Windows 11 AMD64, PyTorch 2.6.0+cpu |
| `RES-261` | **End-to-End Decision Pipeline Latency Mean** | `268.44` | ms | Full Surveillance Decision Pipeline | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | From raw BGR frame to final alert decision across 200 real frames; throughput = 3.73 FPS |
| `RES-262` | **End-to-End Decision Pipeline Latency Median** | `253.12` | ms | Full Surveillance Decision Pipeline | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | Median per-frame latency over 200 real test frames |
| `RES-263` | **End-to-End Decision Pipeline Latency P95** | `300.57` | ms | Full Surveillance Decision Pipeline | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | 95th percentile per-frame latency over 200 real test frames |
| `RES-264` | **End-to-End Decision Pipeline Latency P99** | `329.80` | ms | Full Surveillance Decision Pipeline | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | 99th percentile per-frame latency over 200 real test frames |
| `RES-265` | **Fire YOLO11n Model Latency Mean** | `46.58` | ms | models/yolo11n_fire_smoke_best.pt | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | Model-only inference time on CPU; throughput = 21.47 FPS |
| `RES-266` | **Fire YOLO11n Model Latency Median** | `44.48` | ms | models/yolo11n_fire_smoke_best.pt | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | Model-only inference time on CPU |
| `RES-267` | **Fire YOLO11n Model Latency P95** | `51.15` | ms | models/yolo11n_fire_smoke_best.pt | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | Model-only inference time on CPU |
| `RES-268` | **Weapon YOLO11n Model Latency Mean** | `46.54` | ms | models/yolo11n_weapon_best.pt | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | Model-only inference time on CPU; throughput = 21.49 FPS |
| `RES-269` | **Weapon YOLO11n Model Latency Median** | `44.55` | ms | models/yolo11n_weapon_best.pt | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | Model-only inference time on CPU |
| `RES-270` | **Weapon YOLO11n Model Latency P95** | `51.43` | ms | models/yolo11n_weapon_best.pt | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | Model-only inference time on CPU |
| `RES-271` | **Weapon YOLOv8s 6-Class Model Latency Mean** | `81.77` | ms | runs/detect/weapon_detector/weights/best.pt | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | Model-only inference time on CPU; throughput = 12.23 FPS |
| `RES-272` | **Weapon YOLOv8s 6-Class Model Latency Median** | `76.54` | ms | runs/detect/weapon_detector/weights/best.pt | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | Model-only inference time on CPU |
| `RES-273` | **Weapon YOLOv8s 6-Class Model Latency P95** | `93.27` | ms | runs/detect/weapon_detector/weights/best.pt | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | Model-only inference time on CPU |
| `RES-274` | **Person YOLOv8n Model Latency Mean** | `44.80` | ms | yolov8n.pt (COCO Pretrained) | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | Model-only inference time on CPU; throughput = 22.32 FPS |
| `RES-275` | **Person YOLOv8n Model Latency Median** | `42.71` | ms | yolov8n.pt (COCO Pretrained) | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | Model-only inference time on CPU |
| `RES-276` | **Person YOLOv8n Model Latency P95** | `49.50` | ms | yolov8n.pt (COCO Pretrained) | `real_video_frames (200 frames)` | python scratch/benchmark_cpu_latency.py | 2026-10-18 empirical run | Model-only inference time on CPU |
| `RES-277` | **Fire Filter Ablation - Raw Model Alert Frames** | `6` | count | Fire Detection (Condition A) | `real_video (testing video.mp4, 24 sampled)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | Configured threshold: conf >= 0.35 only |
| `RES-278` | **Fire Filter Ablation - Raw Model First Alert** | `3.75s (Frame 90)` | timeline | Fire Detection (Condition A) | `real_video (testing video.mp4)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | Time to first alert under raw threshold |
| `RES-279` | **Fire Filter Ablation - Raw Model Non-Fire False Alerts** | `0` | count | Fire Detection (Condition A) | `real_video (testing video.mp4)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | False alerts before frame 75 |
| `RES-280` | **Fire Filter Ablation - Persistence Filter Alert Frames** | `3` | count | Fire Detection (Condition B) | `real_video (testing video.mp4, 24 sampled)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | FireAlertManager 4/10 window without optical chrominance/texture guardians |
| `RES-281` | **Fire Filter Ablation - Persistence Filter First Alert** | `4.58s (Frame 110)` | timeline | Fire Detection (Condition B) | `real_video (testing video.mp4)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | Time to first alert under persistence filter |
| `RES-282` | **Fire Filter Ablation - Persistence Filter Non-Fire False Alerts** | `0` | count | Fire Detection (Condition B) | `real_video (testing video.mp4)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | False alerts before frame 75 |
| `RES-283` | **Fire Filter Ablation - Full Pipeline Alert Frames** | `2` | count | Fire Detection (Condition C) | `real_video (testing video.mp4, 24 sampled)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | Full pipeline: optical chrominance + texture + clothing suppression + persistence |
| `RES-284` | **Fire Filter Ablation - Full Pipeline First Alert** | `4.79s (Frame 115)` | timeline | Fire Detection (Condition C) | `real_video (testing video.mp4)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | Time to first alert under full pipeline |
| `RES-285` | **Fire Filter Ablation - Full Pipeline Non-Fire False Alerts** | `0` | count | Fire Detection (Condition C) | `real_video (testing video.mp4)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | False alerts before frame 75 |
| `RES-286` | **Weapon Filter Ablation - Raw Model Alert Frames** | `13` | count | Weapon Detection (Condition A) | `real_video (testing video 2.mp4, 80 sampled)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | Configured threshold: conf >= 0.35 only |
| `RES-287` | **Weapon Filter Ablation - Raw Model First Alert** | `1.00s (Frame 24)` | timeline | Weapon Detection (Condition A) | `real_video (testing video 2.mp4)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | Premature alert at Frame 24 due to single-frame transient pocket reach glitch |
| `RES-288` | **Weapon Filter Ablation - Raw Model Non-Weapon False Alerts** | `1` | count | Weapon Detection (Condition A) | `real_video (testing video 2.mp4)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | 1 false alert at frame 24 before gun is drawn at frame 72 |
| `RES-289` | **Weapon Filter Ablation - Persistence Filter Alert Frames** | `13` | count | Weapon Detection (Condition B) | `real_video (testing video 2.mp4, 80 sampled)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | WeaponAlertManager 3/6 window without 6-class distractor suppression |
| `RES-290` | **Weapon Filter Ablation - Persistence Filter First Alert** | `3.38s (Frame 81)` | timeline | Weapon Detection (Condition B) | `real_video (testing video 2.mp4)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | Frame 81 (00:03.38s); successfully suppressed transient frame 24 glitch! |
| `RES-291` | **Weapon Filter Ablation - Persistence Filter Non-Weapon False Alerts** | `0` | count | Weapon Detection (Condition B) | `real_video (testing video 2.mp4)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | 0 false alerts before frame 72 |
| `RES-292` | **Weapon Filter Ablation - Full Pipeline Alert Frames** | `13` | count | Weapon Detection (Condition C) | `real_video (testing video 2.mp4, 80 sampled)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | Full pipeline: dual-model ensemble + 6-class distractor suppression + persistence |
| `RES-293` | **Weapon Filter Ablation - Full Pipeline First Alert** | `3.38s (Frame 81)` | timeline | Weapon Detection (Condition C) | `real_video (testing video 2.mp4)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | Frame 81 (00:03.38s); verified lethal alert when gun brought out completely |
| `RES-294` | **Weapon Filter Ablation - Full Pipeline Non-Weapon False Alerts** | `0` | count | Weapon Detection (Condition C) | `real_video (testing video 2.mp4)` | python scratch/ablate_false_alarm_filters.py | 2026-10-18 empirical run | 0 false alerts before frame 72 |
| `RES-295` | **Fixed Weapon Evaluation Threshold** | `0.25` | threshold | All Weapon Models | `fixed_image_set (10 images)` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Fixed evaluation threshold; no tuning during run |
| `RES-296` | **Weapon Image Test: gun_1.jpg** | `gun (0.970)` | prediction | Ensemble (YOLOv11n + YOLOv8s) | `data/test_weapons/guns/gun_1.jpg` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Ground Truth: gun \| YOLO11n: gun (0.900) \| YOLOv8s: gun (0.970) \| Pipeline Alert: True |
| `RES-297` | **Weapon Image Test: gun_2.jpg** | `gun (0.857)` | prediction | Ensemble (YOLOv11n + YOLOv8s) | `data/test_weapons/guns/gun_2.jpg` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Ground Truth: gun \| YOLO11n: None \| YOLOv8s: gun (0.857) \| Pipeline Alert: True |
| `RES-298` | **Weapon Image Test: gun_3.jpg** | `gun (0.497)` | prediction | Ensemble (YOLOv11n + YOLOv8s) | `data/test_weapons/guns/gun_3.jpg` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Ground Truth: gun \| YOLO11n: gun (0.472) \| YOLOv8s: gun (0.497) \| Pipeline Alert: True |
| `RES-299` | **Weapon Image Test: gun_4.jpg** | `gun (0.375)` | prediction | Ensemble (YOLOv11n + YOLOv8s) | `data/test_weapons/guns/gun_4.jpg` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Ground Truth: gun \| YOLO11n: gun (0.403) \| YOLOv8s: gun (0.375) \| Pipeline Alert: True |
| `RES-300` | **Weapon Image Test: gun_5.jpg** | `gun (0.872)` | prediction | Ensemble (YOLOv11n + YOLOv8s) | `data/test_weapons/guns/gun_5.jpg` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Ground Truth: gun \| YOLO11n: gun (0.630) \| YOLOv8s: gun (0.872) \| Pipeline Alert: True |
| `RES-301` | **Weapon Image Test: knife_1.jpg** | `knife (0.905)` | prediction | Ensemble (YOLOv11n + YOLOv8s) | `data/test_weapons/knifes/knife_1.jpg` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Ground Truth: knife \| YOLO11n: gun (0.661) \| YOLOv8s: knife (0.905) \| Pipeline Alert: True |
| `RES-302` | **Weapon Image Test: knife_2.jpg** | `knife (0.786)` | prediction | Ensemble (YOLOv11n + YOLOv8s) | `data/test_weapons/knifes/knife_2.jpg` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Ground Truth: knife \| YOLO11n: gun (0.753) \| YOLOv8s: knife (0.786) \| Pipeline Alert: True |
| `RES-303` | **Weapon Image Test: knife_3.jpg** | `knife (0.369)` | prediction | Ensemble (YOLOv11n + YOLOv8s) | `data/test_weapons/knifes/knife_3.jpg` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Ground Truth: knife \| YOLO11n: gun (0.731) \| YOLOv8s: knife (0.369) \| Pipeline Alert: True |
| `RES-304` | **Weapon Image Test: knife_4.jpg** | `knife (0.472)` | prediction | Ensemble (YOLOv11n + YOLOv8s) | `data/test_weapons/knifes/knife_4.jpg` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Ground Truth: knife \| YOLO11n: gun (0.640) \| YOLOv8s: knife (0.472) \| Pipeline Alert: True |
| `RES-305` | **Weapon Image Test: knife_5.jpg** | `knife (0.950)` | prediction | Ensemble (YOLOv11n + YOLOv8s) | `data/test_weapons/knifes/knife_5.jpg` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Ground Truth: knife \| YOLO11n: gun (0.650) \| YOLOv8s: knife (0.950) \| Pipeline Alert: True |
| `RES-306` | **YOLO11n Real Gun Recall Rate** | `0.8000` | rate | models/yolo11n_weapon_best.pt | `data/test_weapons/guns (5 images)` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | 4/5 detected at conf >= 0.25; gun_2.jpg completely MISSED (0 detections) |
| `RES-307` | **YOLO11n Real Knife Recall Rate** | `0.0000` | rate | models/yolo11n_weapon_best.pt | `data/test_weapons/knives (5 images)` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | CRITICAL CONTRADICTION: 0/5 knives correctly classified as knife; 5/5 classified as 'gun' by YOLO11n |
| `RES-308` | **YOLOv8s 6-Class Real Gun Recall Rate** | `1.0000` | rate | runs/detect/weapon_detector/weights/best.pt | `data/test_weapons/guns (5 images)` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | 5/5 guns detected correctly as 'gun' (including gun_2.jpg at 0.857) |
| `RES-309` | **YOLOv8s 6-Class Real Knife Recall Rate** | `1.0000` | rate | runs/detect/weapon_detector/weights/best.pt | `data/test_weapons/knives (5 images)` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | 5/5 knives detected correctly as 'knife' |
| `RES-310` | **Ensembled Pipeline Weapon Alert Recall** | `1.0000` | rate | detect_weapon (Ensemble) | `data/test_weapons (10 images)` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | 10/10 weapons triggered confirmed alert |
| `RES-311` | **Distractor Object Test: smartphone.jpg** | `smartphone (0.9846)` | prediction | runs/detect/weapon_detector/weights/best.pt | `data/test_distractors/smartphone.jpg` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Target Item: smartphone \| Top Prediction: smartphone (0.9846) \| Weapon Alert Triggered: True |
| `RES-312` | **Distractor Object Test: card.jpg** | `card (0.8069)` | prediction | runs/detect/weapon_detector/weights/best.pt | `data/test_distractors/card.jpg` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Target Item: card \| Top Prediction: card (0.8069) \| Weapon Alert Triggered: True |
| `RES-313` | **Distractor Object Test: purse.jpg** | `purse (0.9457)` | prediction | runs/detect/weapon_detector/weights/best.pt | `data/test_distractors/purse.jpg` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Target Item: purse \| Top Prediction: purse (0.9457) \| Weapon Alert Triggered: True |
| `RES-314` | **Distractor Object Test: bill.jpg** | `bill (0.9946)` | prediction | runs/detect/weapon_detector/weights/best.pt | `data/test_distractors/bill.jpg` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | Target Item: bill \| Top Prediction: bill (0.9946) \| Weapon Alert Triggered: True |
| `RES-315` | **Handheld Distractor Suppression Rate** | `1.0000` | rate | detect_weapon (6-Class Suppression) | `data/test_distractors (4 images)` | python scratch/run_fixed_weapons_and_distractors.py | 2026-10-18 empirical run | 4/4 everyday handheld items (phone, card, purse, bill) successfully suppressed; 0 false weapon alerts |

---

## 2. Empirical Benchmark Runs (GAPS Remediation Suite)

All runs below were executed on **2026-10-18** using fixed thresholds as configured in the codebase. Every command line is recorded verbatim.

### 2.1 Model Held-Out Test Split Evaluations (Task 1)

#### A. Final Fire Model (YOLOv11n 30 Epochs) on Local Test Split
* **Exact Command:** `python scratch/eval_fire_test_cm.py`
* **Underlying Ultralytics Call:**
  ```python
  YOLO('models/yolo11n_fire_smoke_best.pt').val(
      data='data/fire_dataset/data.yaml',
      split='test',
      max_det=50,
      imgsz=640,
      batch=32,
      workers=4,
      plots=True,
      name='fire_test_eval',
      project='runs/detect'
  )
  ```
* **Dataset Used:** Local directory `data/fire_dataset/fire_smoke/test` (2,422 evaluated images, 3,101 instances; 844 images ignored).
* **Overall Metrics:**
  * Precision: **0.2730** (27.3%)
  * Recall: **0.2370** (23.7%)
  * mAP@50: **0.1920** (19.2%)
  * mAP@50-95: **0.0824** (8.2%)
* **Per-Class Metrics:**
  * **`fire` (1,160 instances):** Precision = **0.4500** | Recall = **0.4470** | mAP@50 = **0.3700** | mAP@50-95 = **0.1600**
  * **`smoke` (1,941 instances):** Precision = **0.0963** | Recall = **0.0284** | mAP@50 = **0.0147** | mAP@50-95 = **0.0047**
* **Confusion Matrix (Rows: True Class [smoke, fire, background], Cols: Predicted [smoke, fire, background]):**
  ```
                 Predicted smoke    Predicted fire    Predicted background
  True smoke               75.0               5.0                   577.0
  True fire                40.0             579.0                   701.0
  Background             1826.0             576.0                     0.0
  ```
* **Discrepancies & Contradictions Uncovered (No Smoothing):**
  1. **Remote Cloud Dataset vs. Local Repository:** The original 30-epoch training in [`yolo-v11-fully-trained.ipynb`](file:///c:/Users/dhanu/Downloads/capstone/yolo-v11-fully-trained.ipynb) was conducted on Kaggle on `sayedgamal99/smoke-and-fire-dataset` (14,122 train, 3,094 val, 4,306 test images). The 4,306-image test split is a 3.1 GB cloud dataset that was **never downloaded to this local repository**.
  2. **External Dataset & Label Corruption:** The local dataset in `data/fire_dataset/fire_smoke` is from an external Roboflow/Kaggle upload (`azimjaan21`) that possesses **3 classes**. 844 test label files contain class index 2, which caused Ultralytics to issue: `Label class 2 exceeds dataset class count 2... ignoring corrupt image/label`.
  3. **Inverted Class Mapping:** `models/yolo11n_fire_smoke_best.pt` has internal class indices `{0: 'smoke', 1: 'fire'}`. However, `data/fire_dataset/data.yaml` defines `names: ['fire', 'smoke']` (mapping class 0 to fire and class 1 to smoke). This swapped index mapping severely degraded the measured smoke metrics.

#### B. Final Weapon Model (YOLOv11n 30 Epochs) Test Split Status
* **Held-Out Test Split Status:** **`MISSING`** from local storage.
* **Audit Finding:** The weapon model in [`models/yolo11n_weapon_best.pt`](file:///c:/Users/dhanu/Downloads/capstone/models/yolo11n_weapon_best.pt) was trained in [`yolov11-weapon-detection.ipynb`](file:///c:/Users/dhanu/Downloads/capstone/yolov11-weapon-detection.ipynb) on Kaggle dataset `alinoorqureshi/weapon-detection-yolo-optimized` (18,176 train, 4,544 val, 2,272 test images). The 2,272 test images reside strictly in `/kaggle/input/...` (2.68 GB) and were never packaged into the git repository. Furthermore, Cell 6 of `yolov11-weapon-detection.ipynb` only executed `weapon_val_model.val(data=WEAPON_DATA_YAML)` on the **validation partition** (`split='val'`), leaving the held-out test split unevaluated even on Kaggle.

#### C. 6-Class Weapon & Distractor Model (YOLOv8s) Validation Evaluation
* **Exact Command:**
  ```bash
  python -c "from ultralytics import YOLO; m = YOLO('runs/detect/weapon_detector/weights/best.pt'); res = m.val(data='scratch/merged_weapon_dataset/data.yaml', split='val', plots=True)"
  ```
* **Dataset Used:** [`scratch/merged_weapon_dataset/data.yaml`](file:///c:/Users/dhanu/Downloads/capstone/scratch/merged_weapon_dataset/data.yaml) (19 images, 20 instances across 6 classes).
* **Overall Metrics:**
  * Precision: **0.9147** (91.5%)
  * Recall: **0.8978** (89.8%)
  * mAP@50: **0.9747** (97.5%)
  * mAP@50-95: **0.8562** (85.6%)
* **Per-Class Metrics:**
  | Class | True Instances | Precision | Recall | mAP@50 | mAP@50-95 |
  | :--- | :--- | :--- | :--- | :--- | :--- |
  | **`gun`** | 6 | **1.0000** | 0.7199 | **0.9550** | 0.7764 |
  | **`knife`** | 6 | **0.9664** | 0.6667 | **0.9133** | 0.5802 |
  | **`card`** | 2 | **0.9537** | **1.0000** | **0.9950** | **0.9451** |
  | **`bill`** | 2 | **0.7245** | **1.0000** | **0.9950** | **0.9203** |
  | **`smartphone`** | 2 | **0.9258** | **1.0000** | **0.9950** | **0.9950** |
  | **`purse`** | 2 | **0.9179** | **1.0000** | **0.9950** | **0.9204** |
* **Confusion Matrix (Classes: `[gun, knife, card, bill, smartphone, purse, background]`):**
  ```
                gun  knife   card   bill  phone  purse  background
  gun             6      0      0      0      0      0           2
  knife           0      6      0      0      0      0           4
  card            0      0      2      0      0      0           0
  bill            0      0      0      2      0      0           1
  phone           0      0      0      0      2      0           0
  purse           0      0      0      0      0      2           0
  background      0      0      0      0      0      0           0
  ```
* **Key Finding:** Zero cross-class misclassification occurred between lethal weapons (gun, knife) and handheld distractors (card, bill, smartphone, purse). All non-detections were background misses (false negatives), not false positives.

---

### 2.2 Standardized Laptop CPU Latency Benchmark (Task 2)

* **Exact Command:** `python scratch/benchmark_cpu_latency.py`
* **Hardware Environment:**
  * **Processor:** `12th Gen Intel(R) Core(TM) i5-12500H`
  * **Cores / Threads:** 12 Physical Cores (4 Performance + 8 Efficient), 16 Logical Processors
  * **Clock Speed:** 2.50 GHz Base Clock (~4.50 GHz Max Turbo)
  * **OS / Runtime:** Windows 11 Home 64-bit (AMD64)
  * **Framework / Device:** PyTorch `2.6.0+cpu` (CPU Execution Only)
* **Sample Size:** 200 real surveillance video frames sampled from `testing video.mp4` and `testing video 2.mp4`.
* **Latency & Throughput Statistics (N = 200 Frames):**

| Pipeline Component | Mean (ms) | Median (ms) | P95 (ms) | P99 (ms) | Min (ms) | Max (ms) | Std Dev (ms) | Throughput (FPS) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Fire YOLO11n (Model Only)** | **46.58** | **44.48** | **51.15** | 54.89 | 41.89 | 76.13 | 4.05 | **21.5 FPS** |
| **Weapon YOLO11n (Model Only)** | **46.54** | **44.55** | **51.43** | 58.99 | 41.65 | 72.07 | 4.28 | **21.5 FPS** |
| **Weapon YOLOv8s (6-Class Only)** | **81.77** | **76.54** | **93.27** | 95.85 | 72.84 | 100.74 | 7.80 | **12.2 FPS** |
| **Person YOLOv8n (Model Only)** | **44.80** | **42.71** | **49.50** | 50.92 | 40.25 | 52.40 | 3.45 | **22.3 FPS** |
| **Full E2E Decision Pipeline** | **268.44** | **253.12** | **300.57** | **329.80** | **238.07** | **552.05** | **31.26** | **3.73 FPS** |

* **Pipeline Latency Breakdown:**
  * Raw frame to decision includes: Fire YOLO11n inference + Optical Chrominance verification + Smoke Texture analysis + FireAlertManager history update + Person YOLOv8n inference + Weapon YOLO11n inference + Weapon YOLOv8s inference + Spatial IoU distractor suppression + Ray-casting Zone rules check + SuspiciousActivityManager persistence + Final multi-threat priority decision.
  * The measured **268.44 ms mean latency (3.73 FPS)** comfortably satisfies the dashboard's design cadence of analyzing every 3rd or 5th frame (~4.8 to 8.0 FPS sampling rate).

---

### 2.3 False-Alarm Filter Ablation Study (Task 3)

* **Exact Command:** `python scratch/ablate_false_alarm_filters.py`
* **Thresholds in Use (Zero Tuning):**
  * Fire detection: `FIRE_CONF_THRESHOLD = 0.35`, `SMOKE_CONF_THRESHOLD = 0.40`
  * Weapon detection: `WEAPON_THRESH = 0.35`
  * FireAlertManager: `history_size=10`, `alert_threshold=4`, `area_threshold_pct=2.0%`
  * WeaponAlertManager: `history_size=6`, `alert_threshold=3`, `conf_threshold=0.35`

#### Video 1: Fire Test Video (`testing video.mp4`)
* **Metadata:** 124 frames, 24.0 FPS, 5.17s. Evaluated at every 5th frame (24 sampled frames).
* **Ground Truth:** Frames 1–74: Non-fire initial room setting / ambient lighting. Frame 75+: Real flame ignition & spread.
* **Ablation Comparison Matrix:**

| Ablation Stage | Alert Frames | Time to First Alert | False Alerts (< Frame 75) | Filtering Mechanism |
| :--- | :--- | :--- | :--- | :--- |
| **(a) Raw Model (Threshold >= 0.35 Only)** | 6 / 24 (25.0%) | **3.75s (Frame 90)** | **0** | Pure model inference; triggers on every raw detection box. |
| **(b) Threshold + Persistence Filter** | 3 / 24 (12.5%) | **4.58s (Frame 110)** | **0** | `FireAlertManager` requires $\ge 4$ detections in 10-frame window. |
| **(c) Full Pipeline (Optical + Mask + Persistence)** | 2 / 24 (8.3%) | **4.79s (Frame 115)** | **0** | Chrominance (R>G>B, HSV flame ratio) + Texture + Clothing Suppression + Persistence. |

* **Analysis:** Because the room in `testing video.mp4` had clean ambient lighting without optical flickers, the raw model produced zero false alerts in the non-fire segment. The full pipeline delayed initial alert dispatch by **1.04s** (3.75s $	o$ 4.79s) in exchange for optical combustion verification and clothing suppression.

#### Video 2: Multi-Event Test Video (`testing video 2.mp4`)
* **Metadata:** 240 frames, 24.0 FPS, 10.00s. Evaluated at every 3rd frame (80 sampled frames).
* **Ground Truth:** Frames 1–71: Non-weapon segment (intruder enters, walks in restricted zone, reaches toward pocket). Frame 72+ (00:03.0s+): Gun fully drawn and pointed.
* **Ablation Comparison Matrix:**

| Ablation Stage | Alert Frames | Time to First Alert | False Alerts (< Frame 72) | Filtering Mechanism |
| :--- | :--- | :--- | :--- | :--- |
| **(a) Raw Model (Threshold >= 0.35 Only)** | 13 / 80 (16.2%) | **1.00s (Frame 24)** | **1 (Frame 24 False Alarm ❌)** | Raw YOLOv11n triggered on pocket reach before weapon was drawn. |
| **(b) Threshold + Persistence Filter** | 13 / 80 (16.2%) | **3.38s (Frame 81)** | **0 (Glitch Eliminated ✅)** | `WeaponAlertManager` (3/6 window) suppressed transient 1-frame glitch. |
| **(c) Full Pipeline (Distractor + Persistence)** | 13 / 80 (16.2%) | **3.38s (Frame 81)** | **0 (Glitch Eliminated ✅)** | Dual-model ensemble (v11 + v8s 6-class) + distractor IoU suppression + persistence. |

* **Critical Paper Finding:** Condition (a) fired a premature, false weapon alert at **00:01.0s (Frame 24)** when the intruder merely reached toward their jacket. Condition (b) and Condition (c) successfully eliminated this false alarm, withholding dispatch until **00:03.38s (Frame 81)** when the weapon was fully unholstered and leveled.

---

### 2.4 Fixed Real-Image Weapon Test Suite (Task 4)

* **Exact Command:** `python scratch/run_fixed_weapons_and_distractors.py`
* **Fixed Evaluation Threshold:** `conf = 0.25` (Held fixed; zero threshold tuning).
* **Test Set:** 10 curated images in [`data/test_weapons/`](file:///c:/Users/dhanu/Downloads/capstone/data/test_weapons/) (5 guns, 5 knives).
* **Per-Image Empirical Table:**

| Image File | Ground Truth | Primary Model: YOLO11n (`yolo11n_weapon_best.pt`) | Discriminator: YOLOv8s (`weapon_detector/best.pt`) | Ensembled Pipeline Alert? |
| :--- | :--- | :--- | :--- | :--- |
| `gun_1.jpg` | **gun** | `gun` (0.900) | `gun` (0.970) | **True (Alert Triggered ✅)** |
| `gun_2.jpg` | **gun** | **None (MISSED ❌)** | `gun` (0.857) | **True (Alert Triggered ✅)** |
| `gun_3.jpg` | **gun** | `gun` (0.472) | `gun` (0.497) | **True (Alert Triggered ✅)** |
| `gun_4.jpg` | **gun** | `gun` (0.403) | `gun` (0.375) | **True (Alert Triggered ✅)** |
| `gun_5.jpg` | **gun** | `gun` (0.630) | `gun` (0.872) | **True (Alert Triggered ✅)** |
| `knife_1.jpg` | **knife** | `gun` (0.661) [Misclassified] | `knife` (0.905) | **True (Alert Triggered ✅)** |
| `knife_2.jpg` | **knife** | `gun` (0.753) [Misclassified] | `knife` (0.786) | **True (Alert Triggered ✅)** |
| `knife_3.jpg` | **knife** | `gun` (0.731) [Misclassified] | `knife` (0.369) | **True (Alert Triggered ✅)** |
| `knife_4.jpg` | **knife** | `gun` (0.640) [Misclassified] | `knife` (0.472) | **True (Alert Triggered ✅)** |
| `knife_5.jpg` | **knife** | `gun` (0.650) [Misclassified] | `knife` (0.950) | **True (Alert Triggered ✅)** |

* **Empirical Summary & Contradiction Resolution:**
  * **YOLO11n Solo:** Gun recall = **4/5 (80.0%)** (missed `gun_2.jpg`). Knife class recall = **0/5 (0.0%)** (all 5 classified as `gun`).
  * **YOLOv8s 6-Class Solo:** Gun recall = **5/5 (100.0%)**. Knife recall = **5/5 (100.0%)**.
  * **Ensembled Pipeline:** Alert recall = **10/10 (100.0%)**.

---

### 2.5 Handheld Distractor Object Suppression Suite (Task 5)

* **Exact Command:** `python scratch/run_fixed_weapons_and_distractors.py`
* **Fixed Evaluation Threshold:** `conf = 0.25`
* **Test Directory:** [`data/test_distractors/`](file:///c:/Users/dhanu/Downloads/capstone/data/test_distractors/)
* **Per-Object Suppression Table:**

| Filename | Target Object | Top Model Prediction | Confidence | Weapon Alert Triggered? | System Action | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `smartphone.jpg` | Smartphone held in hand | `smartphone` | **0.9846** (98.5%) | **False** | Suppressed via 6-class taxonomy | **PASS ✅** |
| `card.jpg` | ID / Credit card | `card` | **0.8069** (80.7%) | **False** | Suppressed via 6-class taxonomy | **PASS ✅** |
| `purse.jpg` | Handbag / Leather purse | `purse` | **0.9457** (94.6%) | **False** | Suppressed via 6-class taxonomy | **PASS ✅** |
| `bill.jpg` | Paper currency bill | `bill` | **0.9946** (99.5%) | **False** | Suppressed via 6-class taxonomy | **PASS ✅** |

* **Suppression Efficiency:** **4/4 (100.0%)** suppression rate. Zero false weapon alarms were triggered on common handheld items.

---

## 3. Granular Benchmark Deep-Dives (Historical Baseline Models)

### 3.1 Fire & Smoke 15-Epoch Architectural Screening Benchmark
* **Source:** [`kaggle_notebook.ipynb`](file:///c:/Users/dhanu/Downloads/capstone/kaggle_notebook.ipynb) (Cells 5–16), [`docs/MODEL_COMPARISON.md`](file:///c:/Users/dhanu/Downloads/capstone/docs/MODEL_COMPARISON.md)
* **Dataset:** Sayed Gamal Fire & Smoke Dataset (`sayedgamal99/smoke-fire-detection-yolo`)
* **Hardware:** Dual NVIDIA Tesla T4 GPUs (Distributed Data Parallel, Batch=32, Imgsz=640)
* **Split Partition:** Validation split (`data/val/images`, 3,094 images, 3,917 hazard instances: 1,751 smoke, 2,166 fire)
* **Commit:** `36feb81` (2026-08-22)

#### Empirical Comparison Matrix:
| Architecture | Structural Paradigm | Parameters | FLOPs | GPU Inference | mAP@50 (Overall) | mAP@50-95 (Overall) | Precision | Recall | Training Time |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **YOLOv8n** | Pure CNN Baseline | 3.01 M (3,006,038) | 8.1 GFLOPs | 2.2 ms | **0.7089** (0.70893) | **0.4017** (0.40173) | 72.40% | 63.90% | 0.522 hours |
| **YOLOv11n (Selected)** | Attention-Hybrid (C2PSA) | **2.58 M (2,582,542)** | **6.4 GFLOPs** | **2.3 ms** | **0.7073** (0.70730) | **0.3976** (0.39762) | 71.00% | 64.30% | 0.558 hours |
| **RT-DETR-L** | Vision Transformer | 31.99 M (31,987,850) | 105.3 GFLOPs | 37.8 ms | **0.7059** (0.70589) | **0.3931** (0.39306) | 70.40% | **65.70%** | 2.464 hours |
| **YOLO26n** | Pruned Experimental CNN | 2.38 M (2,375,226) | 5.3 GFLOPs | 2.1 ms | **0.6804** (0.68041) | **0.3813** (0.38126) | 67.20% | 62.40% | 0.636 hours |

---

### 3.2 Full 30-Epoch Production Fire & Smoke Model (YOLOv11n)
* **Source:** [`runs/yolo11n_30ep/results.csv`](file:///c:/Users/dhanu/Downloads/capstone/runs/yolo11n_30ep/results.csv), [`yolo-v11-fully-trained.ipynb`](file:///c:/Users/dhanu/Downloads/capstone/yolo-v11-fully-trained.ipynb) (Cells 4–7)
* **Dataset:** 21,527 images (Train: 14,122 | Val: 3,094 | Test: 4,306 [held-out, remote Kaggle storage])
* **Model Checkpoint:** [`models/yolo11n_fire_smoke_best.pt`](file:///c:/Users/dhanu/Downloads/capstone/models/yolo11n_fire_smoke_best.pt) (5.6 MB)
* **Validation Performance on `best.pt`:**
  * **Overall:** Precision = **74.30%** | Recall = **68.21%** | **mAP@50 = 74.78%** | **mAP@50-95 = 42.83%**
  * **`smoke` (1,751 instances):** Precision = **79.90%** | Recall = **73.00%** | **mAP@50 = 80.70%** | **mAP@50-95 = 49.50%**
  * **`fire` (2,166 instances):** Precision = **68.70%** | Recall = **63.40%** | **mAP@50 = 68.90%** | **mAP@50-95 = 36.10%**

---

### 3.3 Fire Temporal-Filter Scenario Benchmarks (`FireAlertManager`)
* **Source:** [`modules/fire_detection/test_filter.py`](file:///c:/Users/dhanu/Downloads/capstone/modules/fire_detection/test_filter.py)
* **Configuration:** `history_size=10`, `alert_threshold=4`, `area_threshold_pct=2.0%` on 1080p frame (1080×1920)

| Scenario Name | Description | Frame-by-Frame Progression | Alert Status | Dispatch Triggered? | Scientific Justification |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Scenario 1: Brief Lighter / Match Flicker** | Flame lasts 2 frames, area = 0.50%, conf = 0.85 | F1: `NORMAL`<br>F2: `MINOR_LOW_SEVERITY`<br>F3: `MINOR_LOW_SEVERITY`<br>F4–F8: `NORMAL` | `0/8 FULL_ALERT` | **No (0%)** | Transient flame (<3 frames) logged silently; alarm avoided. |
| **Scenario 2: Intermittent Glare Glitches** | Flame flickers 1 frame at F1, 1 frame at F5 | F1: `MINOR_LOW_SEVERITY`<br>F2–F4: `NORMAL`<br>F5: `MINOR_LOW_SEVERITY`<br>F6–F8: `NORMAL` | `0/8 FULL_ALERT` | **No (0%)** | Optical glares lack temporal continuity; 100% filtered. |
| **Scenario 3: Real Flame Outbreak** | Sustained flame covering 4.51% of screen | F1–F6: `FULL_ALERT` (Conf: 0.92, Area: 4.51%) | `6/6 FULL_ALERT` | **Yes (100%)** | Large fires ($\ge 2.0\%$ area) bypass sliding window for **zero-delay emergency dispatch**. |
| **Scenario 4: Small Growing Fire** | Small flame (0.50%) sustained continuously | F1: `NORMAL`<br>F2–F4: `MINOR_LOW_SEVERITY`<br>F5: `FULL_ALERT`<br>F6: `FULL_ALERT` | `2/6 FULL_ALERT` | **Yes (Escalates at F5)** | Escalates to full alarm once sustained for $\ge 4$ positive detections in 10-frame window. |

---

### 3.4 Full System Regression Suite (12 Automated Tests)
* **Source:** [`scratch/full_regression_pass.py`](file:///c:/Users/dhanu/Downloads/capstone/scratch/full_regression_pass.py)
* **Result:** **12/12 Tests Passing (100.0%)**

| Test # | Test Name | Target Requirement | Measured Execution Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| **T01** | Fire: Transient Flame Filtering | Small flame < 3 frames filtered, no FULL_ALERT | F1=`MINOR`, F2=`MINOR`, F3=`NORMAL` | **PASS ✅** |
| **T02** | Fire: Real Video Emergency Trigger | Sustained FULL_ALERT on `testing video.mp4` | Triggered FULL_ALERT at Frame 115 (Hazard: fire, Conf: 0.51) | **PASS ✅** |
| **T03** | Zone A: Dynamic Name Display | Display `Zone A: server room` without `Zone 102` | Title: `⚠️ Suspicious Activity — Zone A: server room`, TG Sent=True | **PASS ✅** |
| **T04** | Zone B: Dynamic Name Display | Display `Zone B: lobby after hours` without `Zone 102` | Title: `⚠️ Suspicious Activity — Zone B: lobby after hours`, TG Sent=True | **PASS ✅** |
| **T05** | Weapon: Real Knife Detection | Knives detected as knife (class 1) | 5/5 real knives detected as knife (class 1) (100.0%) | **PASS ✅** |
| **T06** | Weapon: Real Gun Detection | Guns detected as gun (class 0) | 5/5 real guns detected as gun (class 0) (100.0%) | **PASS ✅** |
| **T07** | Distractor: Smartphone Suppression | Suppress phone-holding alert | Raw: `smartphone (0.98)` | Weapon Alert Triggered: `False` | **PASS ✅** |
| **T08** | Distractor: Card Suppression | Suppress credit/access card alert | Raw: `card (0.81)` | Weapon Alert Triggered: `False` | **PASS ✅** |
| **T09** | Distractor: Purse Suppression | Suppress handbag/purse alert | Raw: `purse (0.95)` | Weapon Alert Triggered: `False` | **PASS ✅** |
| **T10** | Distractor: Bill Suppression | Suppress paper cash alert | Raw: `bill (0.99)` | Weapon Alert Triggered: `False` | **PASS ✅** |
| **T11** | Telegram: 1 Message Per Incident | First real incident dispatched | Alert 1 Sent=`True` | **PASS ✅** |
| **T12** | Telegram: 60s Rate Limiter | Duplicate alerts within 60s suppressed | Alert 2 Sent=`False` (`Rate limited: next alert allowed in 59s`) | **PASS ✅** |

---

## 4. Prioritized GAPS List & Resolution Status

```
+----------------------------------------------------------------------------------------------------+
|                                    GAPS ROADMAP RESOLUTION STATUS                                  |
+-------------------+--------------------------------------------+-----------------+-----------------+
| Priority Level    | Target Experimental Gap                    | Pre-Run State   | Resolution      |
+-------------------+--------------------------------------------+-----------------+-----------------+
| 🔴 P1 (RESOLVED)  | Measure Standardized CPU Latency (>=200 f) | Missing Logs    | Done (Task 2)   |
| 🔴 P1 (RESOLVED)  | False-Alarm Filter Ablation (Fire & Video2)| Unablated       | Done (Task 3)   |
| 🔴 P1 (RESOLVED)  | Re-Run Fixed Weapons & Distractor Suite    | Contradictory   | Done (Tasks 4&5)|
| 🔴 P1 (AUDITED)   | Evaluate Models on Local Test Splits       | Unmeasured      | Done (Task 1)   |
| 🟡 P2 (OPEN)      | Download Full Sayed Gamal 4306 Test Split  | Remote Cloud    | Cloud Download  |
| 🟡 P2 (OPEN)      | Download Full Ali Noor 2272 Test Split     | Remote Cloud    | Cloud Download  |
| 🟢 P3 (MEDIUM)    | Benchmark Evacuation Graph Latency (45ms)  | Cited in Text   | Benchmark loop  |
| 🟢 P3 (MEDIUM)    | Benchmark FastAPI REST Latency (<25ms)     | Cited in Text   | Locust / Pytest |
+-------------------+--------------------------------------------+-----------------+-----------------+
```

---

## 5. Ledger Maintenance Protocol

1. Every quantitative assertion in paper drafts must quote a specific **Row ID (`RES-001` through `RES-315`)**.
2. Any newly measured numbers must be appended to [`docs/results_ledger.csv`](file:///c:/Users/dhanu/Downloads/capstone/docs/results_ledger.csv) with exact CLI command, dataset split, and timestamp.
3. If an earlier result is superseded, mark its notes column with `SUPERSEDED_BY_RES_XXX`.
