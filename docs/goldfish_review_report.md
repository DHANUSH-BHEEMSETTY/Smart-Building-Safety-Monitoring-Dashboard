# Goldfish Annotated Review Report

**Status:** resolved  
**Target:** `docs/PAPER_AUDIT.md` (`Lines 1-259`)  
**Iteration:** Round 2  
**Auditors:** Codebase Details Goldfish (`egm-codebase-details`), Structural Goldfish (`egm-structural`)

## Prioritized Findings & AI Suggestions

### [Issue 1] [`egm-codebase-details`] - Severity: Blocker
*   **Affected Scope:** [Line 189](file:///c:/Users/dhanu/Downloads/capstone/docs/PAPER_AUDIT.md#L189) (Section 7, Row 4) & `main.tex#L210-L214` (Eq. 8)
*   **Discrepancy Description:** Manuscript `main.tex` specifies Eq. (8) claiming an environmental proximity penalty $\kappa_{\text{smoke}}$ is added to edge weights adjacent to compromised rooms ($w'_{u,k} = w_{u,k} + \kappa_{\text{smoke}}$). In `modules/evacuation_routing/floor_plan.py`, edges are static unit weights (`{"distance": 1}`) and `find_escape_route()` only removes blocked room nodes via `safe_graph.remove_node(node)`. No penalty parameter $\kappa_{\text{smoke}}$ or edge-weight modification exists in the codebase.
*   **Rationale:** The audit failed to document that the mathematical formulation of Eq. (8) in the paper is not implemented in the codebase.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:** Document this discrepancy in Section 7 Row 4: note that while the paper defines an additive edge-weight penalty $\kappa_{\text{smoke}}$ (Eq. 8), the actual code uses topological graph node removal (`remove_node`), requiring paper mathematical alignment.
*   ***Proposed Edit:***
    *   Location: Section 7 Table, Row 4 (Line 189)
    *   Change: Update Notes to: `Discrepancy with Eq. (8): Paper defines dynamic edge penalty kappa_smoke (Eq. 8); actual code executes topological node removal (remove_node) without weighted edge penalties.`

### [Issue 2] [`egm-codebase-details`] - Severity: Blocker
*   **Affected Scope:** [Line 190](file:///c:/Users/dhanu/Downloads/capstone/docs/PAPER_AUDIT.md#L190) (Section 7, Row 5) & `main.tex#L45, L74, L239, L700`
*   **Discrepancy Description:** Manuscript `main.tex` repeatedly claims that Telegram alerts transmit "annotated hazard captures, and rendered evacuation route floor plans". In reality, `send_telegram_alert()` in `modules/notifications/telegram_notifier.py` only sends text messages via the Telegram Bot `sendMessage` endpoint (`https://api.telegram.org/bot{token}/sendMessage`). It contains no image upload or graphic attachment logic; rendered evacuation floor plans are streamed via the FastAPI backend HTTP endpoint `POST /evacuation-route`.
*   **Rationale:** Over-claiming Telegram attachment capabilities when the code is text-only.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:** Clarify in Section 7 Row 5 that Telegram dispatch is text-only, and graphic floor plans are delivered through the HTTP REST service.
*   ***Proposed Edit:***
    *   Location: Section 7 Table, Row 5 (Line 190)
    *   Change: Update Notes to: `Implementation Nuance: Telegram dispatch sends structured text alert metadata via sendMessage; rendered floor-plan graphics are served via HTTP REST endpoint POST /evacuation-route.`

### [Issue 3] [`egm-codebase-details`] - Severity: Major
*   **Affected Scope:** [Lines 131-134](file:///c:/Users/dhanu/Downloads/capstone/docs/PAPER_AUDIT.md#L131-L134) (Section 4)
*   **Discrepancy Description:** Section 4 text still contained draft ledger row IDs and values:
    - Line 131 cites `RES-242` for Smoke Test AP@50 (which is precision 0.0963; mAP@50 is row `RES-244`).
    - Line 133 asserts "smoke AP@50 is 0.7250 (72.50%, RES-097)" (which is GPU latency 0.6 ms; smoke AP is `0.8070`, `RES-091`).
    - Line 133 asserts "overall mAP@50 is 0.7070 (70.70%, RES-091)" (which is smoke AP; overall mAP is `0.7478`, `RES-085`).
*   **Rationale:** Internal consistency with Section 2 and master results ledger.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:** Reconcile Section 4 text with the verified ledger rows (`RES-085`, `RES-091`, `RES-244`).
*   ***Proposed Edit:***
    *   Location: Section 4 (Lines 131, 133, 134)
    *   Change: Update row references to `RES-244` (0.0147), `RES-091` (0.8070 smoke AP), and `RES-085` (0.7478 overall mAP).

### [Issue 4] [`egm-codebase-details`] - Severity: Major
*   **Affected Scope:** [Line 105](file:///c:/Users/dhanu/Downloads/capstone/docs/PAPER_AUDIT.md#L105) (Section 3)
*   **Discrepancy Description:** Line 105 states that the YOLOv8s discriminator differentiated knives "with confidence scores ranging from 0.704 to 0.865". In `main.tex` Table IV and `results_ledger.csv` (rows `RES-301`–`RES-305`), the knife confidence scores are 0.905, 0.786, 0.369, 0.472, and 0.950, spanning the range **0.369 to 0.950**.
*   **Rationale:** Metric claim is contradicted by both the manuscript and results ledger.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:** Update the confidence interval to `[0.369, 0.950]` matching Table IV and the master ledger.
*   ***Proposed Edit:***
    *   Location: Section 3 (Line 105)
    *   Change: Replace `with confidence scores ranging from 0.704 to 0.865` with `with confidence scores ranging from 0.369 to 0.950`.

### [Issue 5] [`egm-structural`] - Severity: Major
*   **Affected Scope:** [Line 26, Lines 205-216, Line 249](file:///c:/Users/dhanu/Downloads/capstone/docs/PAPER_AUDIT.md#L26) (Sections 1, 8, 11)
*   **Discrepancy Description:** Sections 1, 8, and 11 state "All 11 production figures and table graphics were re-evaluated and tested using scratch/test_print_size.py", but the Figure Audit Table only lists 6 graphics (`mahit1.png`–`mahit6.png`). The 5 raster table graphics (`mahit.t1.png`–`mahit.t5.png`) tested in `test_print_size.py` were retired and superseded by native LaTeX tables.
*   **Rationale:** Numerical contradiction between narrative (11 graphics) and table (6 rows).
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:** Reconcile the narrative to clarify that 11 graphics were tested in `test_print_size.py` (6 manuscript figures `mahit1.png`–`mahit6.png` and 5 raster table graphics `mahit.t1.png`–`mahit.t5.png`), and note that the 5 raster tables were subsequently superseded by native LaTeX tables in Section 9.
*   ***Proposed Edit:***
    *   Location: Section 1 (Line 26), Section 8 (Line 205), Section 11 (Line 249)
    *   Change: Clarify that the 11 tested graphics comprised 6 figures (`mahit1`–`mahit6`) and 5 raster table renders (`mahit.t1`–`mahit.t5`), with the latter superseded by native LaTeX tables.

### [Issue 6] [`egm-structural`] - Severity: Major
*   **Affected Scope:** [Line 95](file:///c:/Users/dhanu/Downloads/capstone/docs/PAPER_AUDIT.md#L95) (Section 3)
*   **Discrepancy Description:** Line 95 links to `scratch/merged_weapon_dataset/train` and `scratch/merged_weapon_dataset/val`. On disk, the directory hierarchy contains an `images/` intermediary subdirectory: `scratch/merged_weapon_dataset/images/train` and `images/val`.
*   **Rationale:** Broken filesystem path links.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:** Update links to include the `images/` directory.
*   ***Proposed Edit:***
    *   Location: Section 3 (Line 95)
    *   Change: Replace `scratch/merged_weapon_dataset/train` with `scratch/merged_weapon_dataset/images/train` and `scratch/merged_weapon_dataset/val` with `scratch/merged_weapon_dataset/images/val`.

### [Issue 7] [`egm-structural`] - Severity: Major
*   **Affected Scope:** [Lines 228-230](file:///c:/Users/dhanu/Downloads/capstone/docs/PAPER_AUDIT.md#L228-L230) (Section 9)
*   **Discrepancy Description:** Section 9 contains a bullet point followed immediately by a blockquote (`> **Note on Tables:**`) repeating the exact same statement virtually verbatim.
*   **Rationale:** Redundant layout and duplicated text.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:** Consolidate into a single coherent paragraph.
*   ***Proposed Edit:***
    *   Location: Section 9 (Lines 228–230)
    *   Change: Remove redundant blockquote and keep the comprehensive descriptive bullet.

### [Issue 8] [`egm-structural`] - Severity: Major
*   **Affected Scope:** [Line 184](file:///c:/Users/dhanu/Downloads/capstone/docs/PAPER_AUDIT.md#L184) (Section 7)
*   **Discrepancy Description:** Section 7 places its 10-row mapping table directly under H2 without an H3 heading, unlike Sections 2 and 8 which use `### Content-Integrity Audit Table` and `### Figure Audit Table`.
*   **Rationale:** Document structural symmetry.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:** Add H3 header `### Architectural Module & Parameter Audit Table` above the Section 7 table.
*   ***Proposed Edit:***
    *   Location: Section 7 (Line 184)
    *   Change: Add `### Architectural Module & Parameter Audit Table` directly above the table.

### [Issue 9] [`egm-structural`] - Severity: Nit
*   **Affected Scope:** [Line 158, Lines 175-176](file:///c:/Users/dhanu/Downloads/capstone/docs/PAPER_AUDIT.md#L158) (Sections 5 and 6)
*   **Discrepancy Description:** Line 158 references `Table 5` instead of `Table V`, and Lines 175–176 reference `Table 1` instead of `Table I`.
*   **Rationale:** IEEE Access style mandates Roman numerals for tables.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:** Update Arabic table numbers to Roman numerals (`Table V` and `Table I`).
*   ***Proposed Edit:***
    *   Location: Lines 158, 175, 176
    *   Change: Replace `Table 5` with `Table V`, and `Table 1` with `Table I`.

### [Issue 10] [`egm-codebase-details`] - Severity: Nit
*   **Affected Scope:** [Lines 19, 137, 250](file:///c:/Users/dhanu/Downloads/capstone/docs/PAPER_AUDIT.md#L19) (Sections 1, 4, 11)
*   **Discrepancy Description:** Document asserts the Abstract contains "Exactly 247 words", whereas the compiled abstract in `main.tex` contains 237 words. Both counts satisfy the 150–250 word requirement.
*   **Rationale:** Numerical precision.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:** Update word count to 237 words.
*   ***Proposed Edit:***
    *   Location: Lines 19, 137, 250
    *   Change: Replace `247 words` with `237 words`.

### [Issue 11] [`egm-structural`] - Severity: Nit
*   **Affected Scope:** [Line 9](file:///c:/Users/dhanu/Downloads/capstone/docs/PAPER_AUDIT.md#L9) (Section 1 Metadata)
*   **Discrepancy Description:** Link text uses full path for first file and basename for second (`[`docs/paper/mahit1.png`]` to `[`mahit6.png`]`).
*   **Rationale:** Syntax symmetry.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:** Make both anchors uniform using repository-relative paths.
*   ***Proposed Edit:***
    *   Location: Line 9
    *   Change: Replace `[`mahit6.png`]` with `[`docs/paper/mahit6.png`]`.
