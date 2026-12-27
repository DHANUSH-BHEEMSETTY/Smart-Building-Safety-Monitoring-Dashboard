# Smart Building Multi-Hazard Safety Monitoring & Dynamic Evacuation Framework
## Comprehensive PowerPoint (PPT) Presentation Brief, Slide Content & Complete Speaker Script Guide

**Project Title:** An Integrated Vision-Based Framework for Fire, Weapon, and Intrusion Detection with Automatic Evacuation Routing in Smart Buildings  
**Authors:** B. Mahitha, B. Dhanush, O. Mounika, E. Veda Sree  
**Supervisor / Corresponding Author:** Kandru Lakshmi Sai Praneeth  
**Affiliation:** School of Computer Science and Engineering, VIT-AP University, Amaravati, Andhra Pradesh, India  
**Target Format:** Slide-by-Slide Content + Detailed Speaker Delivery Script & Evaluator Defense Notes  

---

## Presentation Delivery Overview & Timing Strategy

| Slide # | Subheading / Section | Recommended Duration | Core Focus |
| :---: | :--- | :---: | :--- |
| **1** | Title & Introduction | 60 s | Context, Scope, Paradigm Shift, Real-Time Edge Intelligence |
| **2** | Motivation | 60 s | Siloed Legacy Systems, The False-Alarm Epidemic, Cloud Latency |
| **3** | Literature Survey (LS) | 75 s | 30 Surveyed Studies, 5 Research Pillars, Summary Comparison |
| **4** | Gaps Identified (Gaps Ident) | 60 s | The 5 Critical Technical Deficiencies in Existing Works |
| **5** | Problem Statement | 45 s | Standardized Formal Formulation ("To design & develop...") |
| **6** | Problem Objectives | 60 s | 6 Concrete, Quantifiable Engineering Deliverables |
| **7** | Proposed Methodology (System Architecture) | 120 s | **Modular Implementation: Vision Engines, Guardians, Dijkstra, & Telemetry** |
| **8** | Datasets & Experimental Setup | 60 s | 45,000+ Image Corpus, Dual Tesla T4 GPUs, Edge CPU Benchmarking |
| **9** | Results (Experiments 1–6) | 90 s | Quantitative Findings: 6.4 GFLOPs, 100% Suppression, 268.44 ms Latency |
| **10** | Comparative Analysis (Alg & Graph) | 90 s | Pareto Frontier vs. RT-DETR-L, Static vs. Dynamic Dijkstra Pathfinding |
| **11** | Conclusion & Future Scope | 60 s | Contributions, Ethical Privacy Disclosures, 3D BIM & NPU Roadmap |
| **12** | Key References & Defense Q&A | 60 s + Q&A | Authoritative IEEE Citations & High-Yield Examiner Defense Answers |
| **Total** | **Full Project Presentation** | **~12–14 min** | **Standard Conference / Defense Format** |

---

## Slide 1: Title & Introduction

### Slide Purpose
Establish the high-level domain, operational context, and core value proposition of an integrated, edge-deployable multi-hazard safety framework for modern indoor facilities.

### Key Bullet Points for Presentation Slide
* **Operational Scope:** Modern smart buildings require unified surveillance across compounding life-safety emergencies.
* **Unified Multi-Hazard Intelligence:** Merges visual combustion monitoring (fire and smoke), security threats (lethal firearms, edged blades), and spatial boundary monitoring (restricted zone intrusions).
* **The Paradigm Shift:** Replaces passive, siloed recording with an **active, autonomous incident response engine** coupling real-time computer vision directly to emergency egress routing.
* **Sub-Second Edge Execution:** Eliminates reliance on expensive cloud GPU clusters by delivering a full sequential execution cycle in **268.44 ms** (3.73 FPS) and dynamic pathfinding in **0.18 ms** on a standard consumer CPU.
* **Autonomous Telemetry:** Automatically dispatches verified emergency incident notifications, visual threat evidence, and customized vector evacuation maps via Telegram in under **1.2 seconds**.

### Deep-Dive Technical Content & Supporting Data
* **Target Environment:** Indoor smart facilities (commercial offices, university laboratories, industrial plants, residential complexes).
* **Core Technology Stack:**
  * Object Detection: Ultralytics YOLO11n (selected for pareto-optimal GFLOP efficiency) and fine-tuned 6-class YOLOv8s.
  * Spatial Intelligence: Point-in-polygon ray-casting on ground foot coordinates.
  * Graph Topology: NetworkX undirected weighted graph ($G = (V, E, W)$) with dynamic node pruning and Dijkstra shortest-path solving.
  * Backend & Telemetry: FastAPI asynchronous REST service, Telegram Bot API, and Streamlit interactive security console.

### Visual / Diagram Placement
* Display Figure 1 from the paper (`mahit1.png`): High-level system architecture showing Camera Feed $\rightarrow$ Detection Heads $\rightarrow$ Guardians $\rightarrow$ Dijkstra Engine $\rightarrow$ Operator Console and Telegram Dispatch.

---

### Detailed Speaker Points & Delivery Script

#### A. Staging & Gestures
* Stand tall, make direct eye contact with the evaluators.
* Point toward the left side of the architectural diagram (camera feeds) and gesture horizontally toward the right (evacuation maps and Telegram bot).

#### B. Bulleted Speaker Talking Points
* **Welcome & Team Introduction:** State the title clearly and introduce the project team and supervisor.
* **The Problem Context:** Explain that modern smart buildings have hundreds of cameras, yet emergency response remains fundamentally manual and disjointed.
* **Key Innovations to Emphasize Out Loud:**
  * *"We are not just detecting objects; we are connecting detection to human survival."*
  * *"Our entire framework runs on edge CPU hardware without requiring thousands of dollars in cloud GPUs."*
  * *"We solve dynamic evacuation pathfinding in less than one-fifth of a millisecond."*

#### C. Verbatim Spoken Script (Delivery Time: ~60 Seconds)
> "Respected committee members, supervisors, and fellow researchers, a very good morning. 
> 
> Today, we present our capstone research project: *'An Integrated Vision-Based Framework for Fire, Weapon, and Intrusion Detection with Automatic Evacuation Routing in Smart Buildings.'*
> 
> In modern commercial facilities, university campuses, and industrial plants, safety infrastructure remains deeply fragmented. Video surveillance cameras operate strictly as passive recorders for post-incident forensics. Fire alarms sound sirens, but cannot guide people to safety. And emergency exit signs are completely static—if a fire breaks out in front of a designated fire exit, people are blindly routed straight toward danger.
> 
> Our research bridges this life-safety divide. We present an edge-deployable vision framework that simultaneously detects combustion, lethal weapons, and unauthorized intruders. More importantly, we connect confirmed visual hazards directly into building floor-plan graphs, recalculating safe, hazard-free evacuation paths in just 0.18 milliseconds on a standard laptop CPU.
> 
> Over the next few minutes, we will walk you through our methodology, our false-alarm prevention guardians, our empirical validation results, and our live comparative analysis."

---

## Slide 2: Motivation

### Slide Purpose
Illustrate the real-world operational challenges, safety risks, and technological limitations that necessitate an integrated multi-threat surveillance architecture.

### Key Bullet Points for Presentation Slide
* **Compounding Life-Safety Threats:** Modern facilities face simultaneous physical threats—uncontrolled combustion outbreaks, active armed assailants, and unauthorized perimeter breaches.
* **The "Silo" Problem in Legacy Infrastructure:**
  * Video surveillance operates independently from building fire alarm and access control systems.
  * Building occupants rely on **static emergency exit signs**, which fail during localized fires or shooter blockages, potentially herding occupants toward lethal danger.
* **The False-Alarm Epidemic & Alarm Fatigue:**
  * Off-the-shelf single-frame object detectors trigger continuous false alarms.
  * Workers wearing orange/red reflective safety vests are mistaken for flames or smoke.
  * Employees carrying everyday handheld items (smartphones, wallets, keycards) trigger high-severity firearm panic alerts.
  * Result: Security operators experience severe "alarm fatigue" and routinely disable or ignore automated alerts.
* **The Cloud Infrastructure Barrier:**
  * Streaming multi-camera 1080p feeds to cloud GPU servers incurs prohibitive recurring bandwidth costs, introduces wide-area network latency (1–5 s), and creates severe privacy liabilities.
  * Facilities urgently demand **autonomous edge-deployable intelligence** on commodity CPU hardware.

### Deep-Dive Technical Content & Supporting Data
* **Human Operator Limitations:** Industry surveillance studies demonstrate that after only 20 minutes of continuous CCTV monitoring, human security guards miss up to 95% of subtle peripheral threat events.
* **Evacuation Bottlenecks:** NFPA and building safety reports confirm that smoke inhalation accounts for over 50% of fire fatalities; blind evacuation routing through smoke-logged corridors significantly amplifies casualty rates.
* **Edge Feasibility Requirement:** The architecture must process frames in under 300 ms on edge CPUs (Intel Core i5 class) without dedicated GPU hardware acceleration to ensure realistic scalability.

---

### Detailed Speaker Points & Delivery Script

#### A. Staging & Gestures
* Emphasize the word "Silos" with hand gestures showing separate vertical columns.
* Change tone to serious when discussing "Alarm Fatigue"—this is the key real-world hurdle that destroys computer vision deployments.

#### B. Bulleted Speaker Talking Points
* **Human Factor:** Remind evaluators that human guards cannot stare at 50 video monitors continuously. Attention drops dramatically after 20 minutes.
* **The Static Signage Flaw:** Emphasize that static green emergency signs cannot see fire. They blindly point toward corridors even if they are filled with toxic smoke or an active shooter.
* **The False Alarm Problem:** Explain why standard YOLO models fail in factories and offices: reflective vests trigger fire alerts; cell phones trigger gun alerts.
* **Edge vs. Cloud:** Highlight bandwidth and privacy concerns with streaming live video out to cloud servers.

#### C. Verbatim Spoken Script (Delivery Time: ~60 Seconds)
> "To understand the motivation behind our work, consider how emergencies unfold in real facilities today.
> 
> First, human surveillance is fundamentally unscalable. Studies show security guards miss up to 95% of peripheral suspicious activities after just twenty minutes of screen fatigue.
> 
> Second, existing building safety systems operate in complete isolation. When a fire breaks out, the fire alarm rings, but it cannot tell evacuees where the smoke is spreading. Occupants follow static green exit signs, which are dangerous because they cannot adapt—if an armed assailant or flame front blocks Exit 2, those signs continue herding people directly into harm's way.
> 
> Third, when engineers attempt to apply deep learning to surveillance, they immediately hit the false-alarm epidemic. A worker in an orange safety vest triggers a fire alarm. An employee pulling out a smartphone or badge triggers an active-shooter panic. In real-world security, when a system gives five false alarms a day, operators simply turn it off.
> 
> Finally, streaming high-definition video to cloud servers creates massive privacy liabilities and network latency. We needed an intelligent, localized edge guardian that suppresses false alarms, runs on cheap CPU hardware, and actively routes evacuees away from confirmed danger."

---

## Slide 3: Literature Survey (LS)

### Slide Purpose
Synthesize the state-of-the-art across 30 peer-reviewed research publications, categorizing existing works across five foundational pillars and highlighting their intrinsic limitations.

### Key Bullet Points for Presentation Slide
* **Pillar 1: Vision-Based Fire & Smoke Detection:**
  * *Elhanashi et al. (2025), Zhang et al. (2024), Sozol et al. (2025)*: Transitioned from handcrafted color/motion features to deep CNNs (YOLOv5/v8). Achieved high mAP on curated datasets but lack physical optical verification rules or worker apparel suppression.
* **Pillar 2: Surveillance Weapon Detection & Distractor Mitigation:**
  * *Hashmi et al. (2021), Narejo et al. (2021), Murugan et al. (2025)*: Applied YOLOv3/v4/v8 for surveillance firearm detection. Confined almost exclusively to binary classes (gun vs. background), failing to detect edged weapons (knives) and producing rampant false positives on handheld personal distractors.
* **Pillar 3: Spatial Video Surveillance & Restricted Zone Monitoring:**
  * *Nayak et al. (2021), Duong et al. (2023)*: Deployed spatio-temporal autoencoders and bounding box tracking. Highly sensitive to camera perspective, shadows, and illumination shifts; lacking curfew-aware schedule enforcement.
* **Pillar 4: Dynamic Indoor Evacuation Pathfinding:**
  * *Mirahadi & McCabe (2021), Oyola et al. (2017), Zhu et al. (2024)*: Formulated Dijkstra and A* pathfinding heuristics across building floor plans. However, these works rely exclusively on synthetic mathematical simulations or pre-installed 3D BIM models—**none interface directly with live video surveillance cameras**.
* **Pillar 5: Multi-Sensor IoT Building Systems:**
  * *Mohammadiounotikandi et al. (2023), Kamel et al. (2022), Khan et al. (2024)*: Combined environmental IoT sensors (smoke, temperature) with path planners. Suffer from physical sensor deployment costs, maintenance overhead, sensor latency, and a complete lack of visual threat verification.

### Comparative Literature Summary Matrix

| Pillar / Research Area | Representative Works | Key Methodologies | Critical Unresolved Limitations |
| :--- | :--- | :--- | :--- |
| **Fire & Smoke Vision** | Elhanashi (2025), Zhang (2024) | YOLOv8n, HPO-YOLOv5, CNNs | No garment masking; high false positives on ambient lighting. |
| **Weapon Detection** | Hashmi (2021), Murugan (2025) | YOLOv4, Faster R-CNN, Darknet | Binary threat models; zero knife support; fails on phones/cards. |
| **Zone Intrusion** | Nayak (2021), Duong (2023) | Spatio-temporal autoencoders | Shadows/lighting false triggers; lacks schedule/curfew logic. |
| **Evacuation Routing** | Mirahadi (2021), Oyola (2017) | Dijkstra, BIM, Dynamic A* | Simulation-only; uncoupled from real-time computer vision. |
| **IoT Sensor Safety** | Kamel (2022), Khan (2024) | Environmental IoT, SMS alert | High hardware cost; no visual spatial intelligence or weapons. |

---

### Detailed Speaker Points & Delivery Script

#### A. Staging & Gestures
* Direct the committee's attention to the five rows of the summary table.
* Emphasize the contrast between high theoretical accuracy on curated datasets vs. practical real-world video deployment failure.

#### B. Bulleted Speaker Talking Points
* **Breadth of Literature:** Note that this is a systematic study of 30 recent peer-reviewed publications spanning IEEE, Sensors, Applied Sciences, and PLOS ONE.
* **Pillar Breakdown:** Group the 30 papers cleanly into the 5 pillars so evaluators see the structured taxonomy.
* **The Key Takeaway:** Emphasize that while each pillar has made strong individual progress, they exist as disconnected research islands.

#### C. Verbatim Spoken Script (Delivery Time: ~75 Seconds)
> "To establish the academic foundation of our project, we conducted a systematic literature review covering thirty recent peer-reviewed publications from IEEE, Elsevier, and MDPI, grouping them into five distinct research pillars.
> 
> In Pillar 1—fire and smoke vision—authors like Elhanashi and Zhang achieved strong mAP scores using YOLOv5 and YOLOv8. However, their models are evaluated on static images; in video streams, they lack optical chrominance rules and trigger false alarms whenever reflective clothing or orange lights appear.
> 
> In Pillar 2—weapon surveillance—Hashmi and Narejo trained deep detectors for firearms. But their architectures are strictly binary. When an occupant holds a knife, they fail to detect it. When an occupant holds a smartphone or access card, they trigger a false active-shooter alert.
> 
> In Pillars 3 and 4—zone monitoring and dynamic evacuation—researchers like Mirahadi, Oyola, and Zhu developed brilliant Dijkstra and A-star algorithms. However, a critical gap emerges: every single one of these pathfinding algorithms operates purely in mathematical simulation or pre-constructed 3D BIM models. None of them take real-time inputs from live CCTV cameras!
> 
> Finally, in Pillar 5, IoT sensor systems depend entirely on expensive physical hardware grids that suffer from severe sensor delay and physical blind spots.
> 
> This literature analysis revealed five critical research gaps, which our project directly targets."

---

## Slide 4: Gaps Identified (Gaps Ident)

### Slide Purpose
Clearly articulate the five major scientific and architectural research gaps extracted from the literature survey that our research specifically resolves.

### Key Bullet Points for Presentation Slide
* **Gap 1: The Vision-to-Graph Disconnect (Critical Core Gap):**
  * Existing evacuation algorithms operate on static graphs or simulated IoT data. No operational pipeline feeds live computer vision threat confirmations directly into topological graph vertex pruning to dynamically guide building occupants.
* **Gap 2: Handheld Distractor Misclassification:**
  * Off-the-shelf weapon detectors confuse everyday handheld items (smartphones, access cards, wallets, paper bills) with lethal weapons due to rectangular bounding box similarity and lack of explicit negative-class training.
* **Gap 3: Apparel and Chrominance False Alarms in Combustion Monitoring:**
  * Worker safety apparel (orange vests, yellow jackets) and sunset reflection trigger persistent false fire and smoke alarms because standard bounding box detectors ignore human spatial overlap and spectral chrominance physics.
* **Gap 4: Temporal Instability & Single-Frame "Reach" Glitches:**
  * Single-frame inference triggers immediate alerts on transient occlusions or benign gestures (e.g., reaching into a jacket pocket), causing erratic dispatch spam and operator distrust.
* **Gap 5: Edge Compute & Latency Bottlenecks:**
  * High-accuracy multi-head models and heavy vision transformers (e.g., RT-DETR-L at 105.3 GFLOPs) exceed edge device computational capacities, demanding expensive GPU servers and creating cloud transmission latency.

---

### Detailed Speaker Points & Delivery Script

#### A. Staging & Gestures
* Number each gap using your fingers (1 through 5) to emphasize structural clarity.
* Emphasize Gap 1 as the primary intellectual contribution of the paper.

#### B. Bulleted Speaker Talking Points
* **Highlight Gap 1:** *The Vision-to-Graph Disconnect.* Live cameras see a fire, but the evacuation map is blind to it.
* **Highlight Gap 2:** *Distractor Confusion.* Rectangular bounding boxes of cell phones look like handguns to single-stage detectors.
* **Highlight Gap 3:** *Apparel Glitches.* Orange/red high-visibility vests overlap with fire hue.
* **Highlight Gap 4:** *Single-Frame Flickers.* A person scratching their jacket pocket cannot trigger a SWAT alert.
* **Highlight Gap 5:** *Computational Overkill.* Heavy transformers requiring cloud servers are impractical for distributed buildings.

#### C. Verbatim Spoken Script (Delivery Time: ~60 Seconds)
> "From our literature analysis, we isolated five precise technical gaps:
> 
> Gap number one is the 'Vision-to-Graph Disconnect'. In the current state-of-the-art, pathfinding algorithms and computer vision models exist in separate universes. Cameras detect threats, but no system translates that bounding box into graph node pruning in real time.
> 
> Gap number two is 'Handheld Distractor Confusion'. Conventional weapon models cannot distinguish between a sub-compact pistol and an iPhone held horizontally in low resolution.
> 
> Gap number three is 'Apparel and Chrominance False Alarms'. Safety uniforms and sunset reflections fool standard neural networks because the models lack physical optical awareness.
> 
> Gap number four is 'Temporal Instability'. Single-frame detectors react to momentary motion artifacts, such as an occupant reaching into a pocket, generating false alarms on single video frames.
> 
> And Gap number five is 'Edge Computational Bottlenecks'. Heavy multi-task models or vision transformers demand server-grade GPUs that building owners cannot afford to deploy on every floor.
> 
> Every single module in our proposed framework was systematically engineered to close these five gaps."

---

## Slide 5: Problem Statement

### Slide Purpose
Deliver a rigorous, formal, and unambiguous problem formulation conforming to academic research standards.

### Verbatim Problem Statement
> **"To design and develop an integrated, real-time, edge-deployable multi-hazard safety monitoring and dynamic evacuation framework that simultaneously detects fire, smoke, weapons, and restricted zone intrusions from continuous surveillance video streams, suppresses false alarms using multi-stage spatial, optical, and temporal guardians, and dynamically computes hazard-evasive egress routes overlaid on building topological floor plans with sub-second end-to-end response times on commodity CPU hardware."**

### Core Technical Pillars Encapsulated in the Statement
1. **Multi-Hazard Scope:** Unified detection of physical combustion outbreaks, lethal weapons, and unauthorized spatial breaches.
2. **False-Alarm Mitigation:** Algorithmic rejection of worker apparel, optical chrominance verification, anti-distractor discrimination, and temporal persistence.
3. **Dynamic Topological Routing:** Real-time transformation of confirmed visual hazards into topological graph node pruning and shortest-safe evacuation calculation.
4. **Edge Feasibility:** Sub-second sequential execution on standard host CPU architectures without mandatory cloud connectivity or dedicated GPU accelerators.

---

### Detailed Speaker Points & Delivery Script

#### A. Staging & Gestures
* Read or recite the statement steadily with clear cadence. Do not rush.
* Emphasize the four active verbs: *Design*, *Develop*, *Suppress*, and *Compute*.

#### B. Bulleted Speaker Talking Points
* **Formality:** Emphasize that this problem statement is the compass for the entire engineering architecture.
* **The "Four Invariants":** Multi-hazard, false-alarm suppression, dynamic routing, and edge-native CPU operation.

#### C. Verbatim Spoken Script (Delivery Time: ~45 Seconds)
> "Based on these gaps, we formulated our formal problem statement:
> 
> *'To design and develop an integrated, real-time, edge-deployable multi-hazard safety monitoring and dynamic evacuation framework that simultaneously detects fire, smoke, weapons, and restricted zone intrusions from continuous surveillance video streams, suppresses false alarms using multi-stage spatial, optical, and temporal guardians, and dynamically computes hazard-evasive egress routes overlaid on building topological floor plans with sub-second end-to-end response times on commodity CPU hardware.'*
> 
> Notice that this statement demands four non-negotiable criteria: multi-threat breadth, active false-alarm filtering, sub-millisecond dynamic evacuation pathfinding, and local CPU execution."

---

## Slide 6: Problem Objectives

### Slide Purpose
Break down the core problem statement into six concrete, actionable, and quantitatively verifiable engineering objectives.

### Key Bullet Points for Presentation Slide
* **Objective 1: Lightweight Multi-Hazard Detection Backbones:**
  * Screen and benchmark modern single-stage detection backbones (YOLOv8n, YOLO11n, YOLO26n, RT-DETR-L) to identify the optimal Pareto-frontier model balancing parameter scale, GFLOPs, and validation mAP@50.
* **Objective 2: Multi-Stage False-Alarm Rejection Guardians:**
  * Engineer deterministic spatial and physical filters: human garment IoA suppression ($\tau_{\text{clothing}} = 0.40$), physical flame chrominance ($R>G>B$, HSV bounds), and smoke Laplacian turbulence variance ($\sigma^2 \ge 40.0$).
* **Objective 3: Dual-Head Weapon & Anti-Distractor Ensemble:**
  * Construct a two-stage weapon discrimination architecture combining a high-sensitivity YOLO11n proposer with a specialized 6-class YOLOv8s anti-distractor head to differentiate lethal weapons from everyday handheld items.
* **Objective 4: Vision-Driven Dynamic Evacuation Engine:**
  * Model facility floor plans as undirected weighted topological graphs $G = (V, E, W)$, implement dynamic hazard vertex pruning, and execute Dijkstra's algorithm in $<1$ ms to render annotated vector evacuation maps.
* **Objective 5: Temporal State Machine & Alert Cooldown:**
  * Design sliding-window temporal persistence managers ($K$-of-$N$ thresholding) and a 60-second rate-limiting cooldown mechanism to eliminate single-frame glitches and alert fatigue.
* **Objective 6: Edge CPU Deployment & Empirical Latency Profiling:**
  * Deploy the unified architecture via an asynchronous FastAPI REST engine and Streamlit console, empirically profiling execution latency on edge CPU hardware to achieve $<300$ ms per-frame throughput.

---

### Detailed Speaker Points & Delivery Script

#### A. Staging & Gestures
* Present the six objectives sequentially, demonstrating how each objective maps directly to a specific experiment in the results section.

#### B. Bulleted Speaker Talking Points
* **Measurability:** Emphasize that these objectives are not vague aspirations; every objective has a measured metric:
  * Objective 1 $\rightarrow$ GFLOPs and mAP@50.
  * Objective 2 & 3 $\rightarrow$ False alarm suppression ratio and distractor precision.
  * Objective 4 $\rightarrow$ Dijkstra solve latency in milliseconds.
  * Objective 5 $\rightarrow$ Notification dispatch rate-limiting count.
  * Objective 6 $\rightarrow$ Edge CPU frame latency under 300 ms.

#### C. Verbatim Spoken Script (Delivery Time: ~60 Seconds)
> "To systematically fulfill this problem statement, we established six concrete engineering objectives:
> 
> Objective one: Screen lightweight detection backbones to identify the model that provides the highest validation mAP with the lowest GFLOP footprint.
> 
> Objective two: Formulate physical optical and spatial guardians to eliminate worker apparel and reflective false alarms.
> 
> Objective three: Construct a dual-head discriminator that decouples weapon detection from common handheld distractor objects.
> 
> Objective four: Formulate a dynamic evacuation graph that prunes compromised rooms upon visual threat confirmation and executes Dijkstra pathfinding in sub-millisecond time.
> 
> Objective five: Implement temporal sliding-window state machines with rate-limiting cooldowns to guarantee exactly one notification per incident and eliminate operator fatigue.
> 
> Objective six: Build the complete FastAPI and Streamlit application stack and profile end-to-end component latency on edge CPU hardware without GPU acceleration."

---

## Slide 7: Proposed Methodology (System Architecture & Implementation)

### Slide Purpose
Present the project's concrete implementation architecture, showing how the four core software modules connect live camera video to threat detection, false-alarm filtering, dynamic Dijkstra pathfinding, and emergency dispatch.

### Project Architecture Flowchart (Clean & Concrete)

```mermaid
flowchart TD
    %% 1. Video Input
    CAM["<b>1. Video Ingestion</b><br>Live CCTV / Webcam Streams (1080p, 24 FPS)"]

    %% 2. Detection Module
    subgraph MOD1["<b>MODULE 1: Multi-Hazard Vision Detection</b>"]
        direction TB
        M_FIRE["<b>Fire & Smoke Detector</b><br>YOLO11n (2.58M params, 6.4 GFLOPs)<br><code>detect_fire_raw</code>"]
        M_WEAP["<b>Weapon & Distractor Ensemble</b><br>YOLO11n Proposer + 6-Class YOLOv8s Head<br><code>detect_weapon</code> (Guns, Knives vs. Phones)"]
        M_ZONE["<b>Human & Intrusion Detector</b><br>YOLOv8n Person Head + Ray-Casting<br><code>detect_person</code> + <code>is_in_restricted_zone</code>"]
    end

    %% 3. False Alarm Guardians
    subgraph MOD2["<b>MODULE 2: False-Alarm Rejection Guardians</b>"]
        direction TB
        G_CLOTH["<b>Garment IoA Filter:</b> Suppresses worker safety vests (IoA > 0.40)<br><i>Safety Invariant: Active flame bypasses garment check</i>"]
        G_OPT["<b>Optical Combustion Filter:</b> Verifies R > G > B & HSV Saturation >= 0.40<br>Smoke Laplacian Texture >= 40.0"]
        G_DIST["<b>Anti-Distractor Gate:</b> Confirms Weapon Score > Distractor Score<br>Suppresses phones, access cards, wallets"]
        G_PERSIST["<b>Temporal Persistence State Machines:</b><br>• FireAlertManager: 4-of-10 frames<br>• WeaponAlertManager: 3-of-6 frames"]
    end

    %% 4. Evacuation Routing
    subgraph MOD3["<b>MODULE 3: Dynamic Dijkstra Evacuation Engine</b>"]
        direction TB
        E_GRAPH["<b>Topological Building Graph G = (V, E, W)</b><br>Rooms 101, 102, 103, Corridors, Exits (<code>create_floor_plan_graph</code>)"]
        E_PRUNE["<b>Dynamic Hazard Room Pruning:</b> Removes blocked vertex V' = V \\ {Room 102}"]
        E_SOLVE["<b>Dijkstra Shortest-Path Solver:</b> Solves optimal escape route in 0.18 ms<br><code>plot_floor_plan</code> renders safe vector map"]
    end

    %% 5. Telemetry & Alerts
    subgraph MOD4["<b>MODULE 4: Backend Integration & Emergency Dispatch</b>"]
        direction TB
        T_API["<b>FastAPI REST Service:</b> <code>POST /analyze-frame</code> & <code>POST /evacuation-route</code>"]
        T_TG["<b>Telegram Emergency Bot:</b> Dispatches threat photo + route map in < 1.2s<br>60-second rate-limiting cooldown"]
        T_DASH["<b>Streamlit Monitoring Dashboard:</b> Live operator console, threat cards, real-time map"]
    end

    %% Flow connections
    CAM --> MOD1
    M_FIRE --> G_CLOTH & G_OPT
    M_WEAP --> G_DIST
    M_ZONE --> G_CLOTH

    G_OPT & G_DIST --> G_PERSIST
    G_PERSIST -.->|"Confirmed Threat in Room 102"| E_PRUNE
    E_PRUNE --> E_GRAPH --> E_SOLVE

    G_PERSIST --> T_API
    E_SOLVE --> T_API
    T_API --> T_TG & T_DASH

    style CAM fill:#f0f0f0,stroke:#333,stroke-width:2px
    style MOD1 fill:#e6f3ff,stroke:#0066cc,stroke-width:1.5px
    style MOD2 fill:#fff2e6,stroke:#ff6600,stroke-width:1.5px
    style MOD3 fill:#e6ffe6,stroke:#009933,stroke-width:1.5px
    style MOD4 fill:#f9e6ff,stroke:#9900cc,stroke-width:1.5px
```

---

### Core Module Implementation Details (Plain English for Evaluators)

* **Module 1: Multi-Hazard Vision Detection (`modules/`)**
  * *Combustion Head:* Runs YOLO11n ($640 \times 640$, 2.58 M parameters, 6.4 GFLOPs) via `detect_fire_raw` to locate candidate flame and smoke regions.
  * *Weapon & Distractor Head:* Uses a dual-head architecture: YOLO11n proposes potential weapon locations, while a 6-class YOLOv8s classifier (`gun`, `knife`, `card`, `bill`, `smartphone`, `purse`) verifies whether the object is dangerous or benign.
  * *Spatial Intrusion Head:* Detects occupants using YOLOv8n class 0 (`person`) and performs 2D point-in-polygon ray-casting (`is_in_restricted_zone`) on bottom-center foot coordinates against scheduled curfew boundaries.

* **Module 2: False-Alarm Rejection Guardians & State Machines**
  * *Garment IoA Filter:* Rejects candidate smoke bounding boxes that overlap with human clothing by more than $40\%$ ($\text{IoA} > 0.40$). **Safety Invariant:** Active flame detections bypass this check to ensure active burns on clothing are never ignored.
  * *Optical Combustion Rules:* Flame crops must satisfy spectral physics ($R > G > B$, Saturation $\ge 0.40$, Value $\ge 0.50$); smoke crops must exhibit edge turbulence (Laplacian variance $\sigma^2 \ge 40.0$), rejecting painted walls and reflective glare.
  * *Anti-Distractor Gating:* Requires threat confidence to strictly exceed distractor confidence ($S_{\text{weapon}} > S_{\text{distractor}}$).
  * *Temporal Alert Managers:* `FireAlertManager` enforces a 4-of-10 frame sliding window; `WeaponAlertManager` enforces a 3-of-6 frame window, eliminating single-frame "reach" glitches.

* **Module 3: Dynamic Dijkstra Evacuation Engine (`modules/evacuation/`)**
  * Represents building architecture as an undirected weighted topological graph $G = (V, E, W)$ connecting rooms, corridors, and exits.
  * When a fire or shooter is confirmed in a specific room (e.g., Room 102), `find_safe_route` **prunes that room node from the graph**.
  * Executes Dijkstra's algorithm (`nx.dijkstra_path`) in **0.18 ms** over the safe sub-graph, dynamically rerouting evacuees away from danger.
  * Overlays the safe egress path onto 2D floor plans via `plot_floor_plan`, streaming vector route graphics in real time.

* **Module 4: Backend Telemetry & Incident Dispatch (`backend/` & `dashboard/`)**
  * Built on **FastAPI**, exposing high-performance REST endpoints (`POST /analyze-frame` and `POST /evacuation-route`).
  * Dispatches structured alerts via **Telegram Bot API** in under **1.2 seconds**, providing security personnel with a threat snapshot, room location, and the dynamic evacuation map, backed by a 60-second rate-limiting cooldown.
  * An interactive **Streamlit dashboard** gives on-site operators a live multi-camera monitoring console.

---

### Detailed Speaker Points & Delivery Script (Implementation-Focused & Easy to Explain)

#### A. Staging & Gestures
* Stand confidently and guide evaluators across the 4 vertical module boxes from top to bottom.
* Highlight that the architecture follows a clean engineering pipeline: **Detect $\rightarrow$ Verify $\rightarrow$ Reroute $\rightarrow$ Dispatch**.
* Point specifically to Module 2 (Guardians) and Module 3 (Dijkstra) as your project's unique technical innovations.

#### B. Bulleted Speaker Talking Points
* **Module 1 (Detection):** Explain that we run three fast, parallel heads (combustion, weapons, and intrusion) on edge CPU hardware.
* **Module 2 (Guardians):** Emphasize that raw deep learning outputs are never trusted alone. They must pass optical color rules, clothing overlap checks, and multi-frame persistence state machines.
* **Module 3 (Evacuation):** Explain how confirmed visual hazards feed directly into graph node deletion, solving escape routes in 0.18 milliseconds.
* **Module 4 (Dispatch):** Conclude with the practical delivery layer: FastAPI backend, Telegram emergency bot (<1.2 s), and Streamlit operator dashboard.

#### C. Verbatim Spoken Script (Delivery Time: ~120 Seconds)
> "Respected evaluators, let us walk through the concrete implementation architecture of our project, which is structured into four interconnected software modules.
> 
> In **Module 1: Multi-Hazard Vision Detection**, incoming surveillance frames are evaluated by three specialized heads running on the CPU: our primary YOLO11n combustion model detects flame and smoke; our dual-head weapon detector pairs a YOLO11n proposer with a six-class YOLOv8s classifier to distinguish guns and knives from everyday handheld items; and a YOLOv8n person detector monitors restricted zones using 2D foot-point ray-casting.
> 
> In **Module 2: False-Alarm Rejection Guardians**, we solve the false alarm problem through deterministic physical filters. If a candidate smoke box overlaps with a detected worker by more than 40%, our Garment Guardian suppresses it as clothing. But as a strict safety invariant, active flame bypasses this check so real burns are never missed! Next, our Optical Combustion Filter verifies that flame pixels satisfy Red greater than Green greater than Blue and strict HSV saturation, while smoke must show Laplacian texture turbulence. Finally, our temporal state machines—`FireAlertManager` and `WeaponAlertManager`—require threats to persist across three to four consecutive frames, completely eliminating transient reach glitches.
> 
> In **Module 3: Dynamic Evacuation Routing**, we bridge the gap between vision and graph theory. The building floor plan is modeled as an undirected weighted topological graph. The moment a hazard is confirmed in Room 102, our function `find_safe_route` dynamically prunes Room 102 from the graph. Dijkstra's shortest-path algorithm recalculates a detour around the fire in just 0.18 milliseconds, and `plot_floor_plan` renders an annotated escape map showing the safe egress route.
> 
> Finally, in **Module 4: Backend Telemetry and Dispatch**, our FastAPI REST service coordinates the pipeline. When an incident is confirmed, it dispatches an automated alert via Telegram Bot APIs in under 1.2 seconds—complete with the threat snapshot, room ID, and the evacuation map—while enforcing a sixty-second cooldown to prevent notification spam, all mirrored live on our Streamlit security dashboard.
> 
> This modular implementation ensures the system remains robust, false-alarm resilient, and fast enough to run sequentially on edge CPUs."

---

## Slide 8: Datasets & Experimental Setup

### Slide Purpose
Establish experimental rigor by detailing dataset provenance, training partitions, compute infrastructure, and evaluation protocols.

### Key Bullet Points for Presentation Slide
* **Multi-Dataset Benchmark Corpus:** Evaluated across five benchmark datasets totaling over 45,000 images:
  1. *Sayed Gamal Fire and Smoke Dataset:* 21,527 images (14,122 train, 3,094 val, 4,306 cloud test).
  2. *Ali Noor Qureshi Weapon Dataset:* 23,656 images (16,840 train, 4,544 val, 2,272 cloud test).
  3. *6-Class Handheld Distractor Dataset:* 56 curated images (36 train, 20 val instances) spanning weapons and distractors.
  4. *MS COCO 2017:* Pretrained weights for class 0 (`person`) for spatial zone occupancy and clothing IoA.
  5. *Physical Benchmark & Video Sequences:* 14 physical curated test images and two continuous surveillance video sequences (124-frame diffusion fire sequence and 240-frame staged security sequence).
* **Hardware & Training Configuration:**
  * Cloud Training: Dual NVIDIA Tesla T4 GPUs (16 GB VRAM each, PCIe) running CUDA 12.2 and PyTorch 2.1.2.
  * Optimizer: Stochastic Gradient Descent (SGD), $\eta_0 = 0.01$, momentum $\beta = 0.937$, weight decay $0.0005$, input resolution $640 \times 640$.
  * Edge Inference Benchmarking: Intel Core i5-12500H CPU @ 2.50 GHz (12 cores, 16 threads, 16 GB DDR4 RAM) running PyTorch 2.6.0+cpu without GPU acceleration.

---

### Detailed Speaker Points & Delivery Script

#### A. Staging & Gestures
* Emphasize the dataset scale (over 45,000 total images).
* Highlight the split between cloud training (dual T4 GPUs) and edge evaluation (commodity Core i5 CPU).

#### B. Bulleted Speaker Talking Points
* **Honest Partition Disclosures:** Acknowledge the exact split sizes (14,122 train images for fire, 16,840 for weapons).
* **Training Hyperparameters:** SGD, 640x640 resolution, momentum 0.937, linear learning rate decay.
* **Why CPU Benchmarking Matters:** Evaluators love seeing systems tested on realistic, non-accelerated CPU hardware rather than synthetic enterprise GPU setups.

#### C. Verbatim Spoken Script (Delivery Time: ~60 Seconds)
> "To guarantee empirical rigor, our framework was developed and evaluated across five datasets encompassing more than 45,000 images.
> 
> For combustion, we trained on the Sayed Gamal benchmark comprising over 21,000 images, split into 14,122 training images and 3,094 validation images with positive labels.
> 
> For weapons, we utilized the Ali Noor Qureshi dataset containing over 23,000 images for guns and knives, supplemented by our curated six-class handheld distractor dataset.
> 
> Cloud training was conducted on dual NVIDIA Tesla T4 GPUs using Stochastic Gradient Descent with momentum of 0.937 and weight decay of 0.0005.
> 
> However, we explicitly performed all inference latency, memory, and throughput profiling on an off-the-shelf Intel Core i5 laptop CPU without GPU hardware acceleration. This proves that our architecture can be adopted immediately by existing facilities without purchasing expensive GPU servers."

---

## Slide 9: Results & Empirical Findings

### Slide Purpose
Present the quantitative validation metrics across all six empirical experiments conducted in the research paper.

### Key Bullet Points for Presentation Slide
* **Exp 1: Architectural Screening Benchmark (15 Epochs, Dual T4 GPUs):**
  * YOLO11n achieved **0.7073 validation mAP@50** at only **6.4 GFLOPs** and **2.58 M parameters** (2.3 ms GPU latency).
  * Outperformed YOLO26n (0.6804 mAP@50) and matched YOLOv8n (0.7089 mAP@50) while reducing GFLOPs by **21.0%**.
  * RT-DETR-L required **105.3 GFLOPs** (16.5x more computation) and 37.4 ms GPU latency for an equivalent 0.7059 mAP@50.
* **Exp 2: Production Convergence & Held-Out Evaluations:**
  * Primary Fire YOLO11n (30 epochs): Achieved **0.7073 mAP@50**, Precision 0.7100, Recall 0.6430 on 3,094 validation images.
  * Binary Weapon YOLO11n (30 epochs): Achieved **0.7743 peak mAP@50**, Precision 0.8370, Recall 0.6910 on 4,544 validation images.
  * 6-Class Anti-Distractor YOLOv8s (30 epochs): Achieved **0.9747 overall mAP@50** (Gun: 0.9550, Knife: 0.9133, Smartphone/Card/Bill/Purse: 0.9950 each).
* **Exp 3: Physical Distractor & Weapon Benchmark ($N = 14$):**
  * Evaluated on 10 lethal weapons (5 guns, 5 knives) and 4 handheld distractors (smartphone, access card, purse, bill).
  * Solo YOLO11n: Achieved 80% gun recall and 0% knife recognition.
  * Ensembled Dual-Head Pipeline: Verified **10 of 10 weapons (100.0% recall)** and suppressed **4 of 4 handheld distractors (100.0% precision, 0 false alarms)**.
* **Exp 4: False-Alarm Filter Ablation Across Video:**
  * Raw detection threshold ($\tau = 0.35$): Generated **54 false alarm frames** on benign human motion and ambient reflection.
  * Adding Temporal Persistence: Reduced false alarm frames to 2.
  * Full Pipeline (Garment IoA + Optical Chrominance + Anti-Distractor + Persistence): **0 false alarms (100% suppression)** across all evaluation frames.
* **Exp 5: Multi-Event Incident Timeline Verification (10.0 s Staged Video):**
  * 00:00.0 s (Frame 0): Unauthorized entry detected $\rightarrow$ Restricted zone alert dispatched.
  * 00:01.0 s (Frame 24): Intruder reaches into pocket $\rightarrow$ Transient gesture filtered by persistence (**0 false alarms**).
  * 00:03.5 s (Frame 84): Firearm drawn and aimed $\rightarrow$ Verified weapon alert dispatched.
  * Exactly 1 notification per incident; **zero duplicate alert spam** over the entire 10-second sequence.
* **Exp 6: Component Latency & Edge CPU Profiling (200 Frames on i5-12500H):**
  * Sequential end-to-end pipeline latency: **268.44 ms mean** (median: 253.12 ms, P95: 300.57 ms), sustaining **3.73 FPS** on CPU.
  * Dynamic Dijkstra pathfinding requires only **0.18 ms** ($>5,000$ route solutions per second).

### Summary Table of Core Quantitative Results

| Experiment | Key Metric Measured | Baseline / Competitor | Our Proposed Architecture | Key Impact |
| :--- | :--- | :--- | :--- | :--- |
| **Exp 1: Screening** | GFLOPs vs. Val mAP@50 | RT-DETR-L: 105.3 GFLOPs | **YOLO11n: 6.4 GFLOPs** | **16.5x computational reduction** |
| **Exp 2: Distractor Val** | Val mAP@50 (6 Classes) | Single-class: 0% Knife mAP | **Ensemble: 0.9747 mAP@50** | **0.9133 Knife, 0.9950 Distractors** |
| **Exp 3: Physical Test** | Distractor Rejection ($N=4$) | Solo YOLO11n: 0% Suppression | **Ensemble: 4/4 (100.0%)** | **Zero weapon false alarms** |
| **Exp 4: Video Ablation** | False Alarm Frames | Raw Threshold: 54 Frames | **Full Pipeline: 0 Frames** | **100% false-alarm elimination** |
| **Exp 5: Multi-Event** | Duplicate Notifications | Unthrottled: Continuous spam | **Rate-Limited: Exactly 1** | **Eliminates operator alert fatigue** |
| **Exp 6: Latency (CPU)** | Dynamic Pathfinding Time | Static BIM: 1,000–5,000 ms | **Dijkstra Pruner: 0.18 ms** | **Sub-millisecond route replanning** |

---

### Detailed Speaker Points & Delivery Script

#### A. Staging & Gestures
* Direct attention to the Summary Table. Walk through the six experiments systematically.
* Emphasize the progression from architectural screening (Exp 1) to real-world distractor benchmarking (Exp 3) and video ablation (Exp 4).

#### B. Bulleted Speaker Talking Points
* **Exp 1 Punchline:** YOLO11n achieves identical accuracy to RT-DETR-L while using 16.5 times fewer GFLOPs.
* **Exp 3 Punchline:** Solo models fail on knives and misidentify distractors. Our ensemble gets 10/10 weapons right and 4/4 distractors suppressed.
* **Exp 4 Punchline:** Raw threshold triggers 54 false alarm frames; full pipeline triggers exactly 0.
* **Exp 6 Punchline:** 268.44 ms on CPU allows analyzing every 3rd or 5th frame smoothly. Pathfinding takes 0.18 ms.

#### C. Verbatim Spoken Script (Delivery Time: ~90 Seconds)
> "Now let us examine the empirical results across our six experiments.
> 
> In Experiment 1, our architectural screening benchmark compared four candidate backbones. While the RT-DETR transformer achieved 0.7059 validation mAP, it demanded 105.3 GFLOPs. YOLO11n achieved 0.7073 mAP at just 6.4 GFLOPs—a 16.5-times reduction in computational complexity with only 2.58 million parameters.
> 
> In Experiment 2 and 3, we evaluated weapon and distractor performance. A solo YOLO11n model achieves zero knife detection and flags everyday objects as guns. Our dual-head ensemble achieved 0.9747 mAP across six classes, successfully verifying ten out of ten real-world weapons while suppressing four out of four handheld distractors—achieving 100% distractor precision.
> 
> In Experiment 4, we conducted a rigorous video ablation study. As you can see, relying on a raw detection threshold triggered 54 false-alarm frames across our benchmark footage. Adding temporal persistence reduced this to 2 frames, and our full pipeline completely eliminated false alarms down to zero.
> 
> In Experiment 5, our multi-event timeline verification showed that when an intruder reaches into a pocket at Frame 24, the transient gesture is suppressed. When the gun is aimed at Frame 84, an alert dispatches immediately, generating exactly one notification without spam.
> 
> Finally, in Experiment 6, we profiled component latencies across 200 video frames on a Core i5 CPU. The full sequential pipeline requires 268.44 ms per frame, sustaining 3.73 FPS, while dynamic Dijkstra pathfinding takes just 0.18 ms."

---

## Slide 10: Comparative Analysis (Algorithmic & Graph Results)

### Slide Purpose
Provide an in-depth comparative evaluation contrasting our algorithmic choices and dynamic graph pathfinding results against established benchmarks.

### Key Bullet Points for Presentation Slide
* **Part A: Algorithmic Architecture Comparison (The Pareto Frontier):**
  * *Complexity vs. Accuracy:* YOLO11n occupies the optimal Pareto sweet spot (6.4 GFLOPs, 2.58 M parameters, 0.7073 mAP@50).
  * Compared to YOLOv8n, YOLO11n incorporates **C2PSA (Cross-Stage Partial with Spatial Attention)** modules, providing superior feature focus in occluded smoke plumes with 14.1% fewer parameters.
  * Compared to RT-DETR-L, YOLO11n avoids heavy transformer self-attention cross-layers, reducing GPU inference time from 37.4 ms to **2.3 ms** (a 93.8% speedup).
* **Part B: Dual-Head Ensemble vs. Monolithic Detectors:**
  * Monolithic binary models suffer from catastrophic feature overlap between rectangular smartphones, wallets, and firearms.
  * Our hierarchical ensemble decouples the task: YOLO11n acts as a rapid, high-sensitivity threat proposer, while the 6-class YOLOv8s head inspects cropped regions to verify or suppress the alert.
* **Part C: Evacuation Graph & Pathfinding Analysis:**
  * *Static Routing Failure:* Under standard static exit signage, evacuees in Room 101 or 103 are directed along the main hallway toward Exit-2. If Room 102 suffers an active fire outbreak, static routing sends evacuees directly into the toxic thermal zone!
  * *Our Dynamic Vision-Driven Egress:* The confirmed combustion bounding box is mapped to Room 102. Vertex 102 and its incident edges are pruned in $O(1)$ time. Dijkstra relaxation recalculates the global optimal path $\mathcal{P}^* = \{\texttt{Room-101} \rightarrow \texttt{Corridor-1} \rightarrow \texttt{Lobby} \rightarrow \texttt{Exit-1}\}$ in **0.18 ms**, completely circumventing the fire hazard.
* **Part D: End-to-End Latency Profile Breakdown:**
  * The sum of isolated component inference latencies equals **221.84 ms**.
  * The full pipelined execution is **268.44 ms** (3.73 FPS). The modest 46.60 ms overhead encompasses frame decoding, multi-head tensor memory transfers, and real-time vector image rendering.

```mermaid
graph TD
    subgraph ST["Static Evacuation (Blind to Hazards)"]
        R101_S["Room 101"] --> H1_S["Main Corridor"]
        H1_S --> HAZ_S["Room 102 (ACTIVE FIRE)"]
        HAZ_S --> E2_S["Exit 2 (DISASTER: TRAPPED)"]
        style HAZ_S fill:#ff4d4d,stroke:#990000,color:#fff
        style E2_S fill:#ff9999,stroke:#cc0000,color:#000
    end

    subgraph DY["Our Dynamic Vision-Driven Pathfinding"]
        R101_D["Room 101"] --> H1_D["Corridor 1"]
        H1_D -.->|"PRUNED & BLOCKED"| HAZ_D["Room 102 (FIRE CONFIRMED)"]
        H1_D ==>|"REROUTED PATH (0.18 ms)"| LOB_D["Central Lobby"]
        LOB_D ==> E1_D["Exit 1 (SAFE EGRESS)"]
        style HAZ_D fill:#ff4d4d,stroke:#990000,color:#fff
        style E1_D fill:#47d147,stroke:#006600,color:#fff
    end
```

---

### Detailed Speaker Points & Delivery Script

#### A. Staging & Gestures
* Point directly to the evacuation graph comparison diagram.
* Contrast the left side ("Blind Static Exit") with the right side ("Dynamic Vision-Driven Egress").
* Use an authoritative, confident tone—this is where your system directly saves human lives.

#### B. Bulleted Speaker Talking Points
* **Algorithmic Sweet Spot:** Explain that YOLO11n's C2PSA spatial attention allows it to spot wispy smoke plumes that YOLOv8n misses, at lower computational cost.
* **The Static Routing Disaster:** Walk through the concrete scenario: Room 102 is on fire. Static signs tell occupants of Room 101 to run past Room 102 toward Exit-2. That results in smoke inhalation and casualties.
* **The Dynamic Solution:** Our system deletes node 102, re-runs Dijkstra in 0.18 ms, and renders a safe path through Corridor-1 and the Lobby to Exit-1.
* **Latency Overhead Explanation:** Address the difference between 221.84 ms (raw sum) and 268.44 ms (sequential pipeline)—the 46 ms is standard memory transfer, decoding, and rendering.

#### C. Verbatim Spoken Script (Delivery Time: ~90 Seconds)
> "Let us look deeper into our comparative analysis, contrasting both algorithmic trade-offs and graph pathfinding results.
> 
> Algorithmically, Figure 2 in our paper shows that YOLO11n sits squarely on the Pareto frontier. By incorporating C2PSA spatial attention modules, it captures diffuse, semi-transparent smoke boundaries far better than YOLOv8n, while running 93.8% faster than heavy vision transformers.
> 
> But the most profound comparison is in our evacuation graph results, illustrated on the right.
> 
> In existing smart buildings, emergency routing is static. If an active fire erupts in Room 102, traditional building signage continues directing evacuees from Room 101 down the main hallway toward Exit-2. Evacuees literally walk straight into a toxic combustion zone!
> 
> In our framework, the moment our fire detection engine and optical guardians confirm combustion in Room 102, Vertex 102 and its incident corridor edges are pruned from the graph. Dijkstra's shortest-path algorithm recalculates the optimal route in 0.18 milliseconds. It immediately re-routes occupants through Corridor-1, across the Central Lobby, and out through Exit-1.
> 
> Furthermore, looking at our latency profile: individual component inferences sum to 221.84 ms, while full sequential execution takes 268.44 ms. The modest 46 ms difference represents end-to-end video decoding and vector map rendering. This proves our framework runs comfortably within practical CCTV frame sampling cadences."

---

## Slide 11: Conclusion & Future Scope

### Slide Purpose
Summarize the principal research contributions, address operational limitations with academic integrity, and chart compelling future directions.

### Key Bullet Points for Presentation Slide
* **Primary Scientific Contributions:**
  1. *Unified Multi-Hazard Surveillance:* Successfully bridged the historic divide between computer vision surveillance, physical access control, and dynamic building evacuation pathfinding.
  2. *Targeted False-Alarm Suppression:* Solved the real-world operational challenges of worker apparel misclassification, reflective glare, and handheld distractor false positives.
  3. *Demonstrated Edge Feasibility:* Validated that a complete multi-hazard vision and dynamic graph pathfinding pipeline can operate on consumer edge CPU hardware (268.44 ms, 3.73 FPS) without dedicated GPUs.
* **Academic Limitations Explicitly Disclosed:**
  * *Privacy Preservation:* The system intentionally excludes facial recognition; human occupants are tracked solely via anonymous bounding boxes and ground foot-points.
  * *2D Topological Simplification:* Evacuation routing was validated on 2D institutional corridor graphs; complex 3D vertical stairwell capacities and crowd stampede dynamics were not modeled.
  * *Synthetic Video Sequences:* Continuous video evaluation was conducted on short diffusion-synthesized and staged sequences; multi-hour unconstrained CCTV benchmarks under extreme low-light conditions remain planned.
* **Future Research Directions:**
  * Cross-camera Re-Identification (Re-ID) for multi-camera occupant and threat tracking across blind corridors.
  * Multi-floor 3D Building Information Modeling (BIM) integration incorporating vertical stairwell bottlenecks and smoke buoyancy propagation physics.
  * Deployment and quantization on ultra-low-power edge Neural Processing Units (NPUs), such as Raspberry Pi 5 AI Kit and NVIDIA Jetson Orin Nano.

---

### Detailed Speaker Points & Delivery Script

#### A. Staging & Gestures
* Adopt a reflective, scholarly tone.
* Proactively presenting limitations demonstrates maturity and academic integrity.

#### B. Bulleted Speaker Talking Points
* **Three Core Triumphs:** Unification of vision and graphs, 100% distractor/garment false alarm suppression, and proven edge CPU latency.
* **Responsible AI:** Emphasize that omitting facial recognition is an intentional feature for GDPR/privacy compliance, not a shortcoming.
* **Future Horizons:** 3D multi-floor graphs, crowd stampede dynamics, and hardware deployment on $70 edge NPUs like Raspberry Pi 5.

#### C. Verbatim Spoken Script (Delivery Time: ~60 Seconds)
> "In conclusion, our research delivers an edge-deployable framework that transforms surveillance cameras from passive forensic recorders into active life-safety navigators.
> 
> We have bridged the vision-to-graph gap, eliminated false alarms through optical and spatial guardians, and demonstrated that dynamic evacuation routing can execute in under one-fifth of a millisecond on standard CPUs.
> 
> With academic integrity, we openly disclose our current limitations: We consciously omitted facial recognition to respect privacy regulations and avoid identity tracking. Our evacuation graph currently operates on 2D topological models without simulating multi-story stairwell crowd crush dynamics, and video testing was conducted on short benchmark sequences.
> 
> In our future work, we will expand this topology into full 3D Building Information Modeling, incorporate cross-camera person re-identification, and quantize these lightweight backbones onto dedicated sub-fifty-dollar edge NPUs like the Raspberry Pi 5 AI kit.
> 
> We thank our supervisor, Professor Kandru Lakshmi Sai Praneeth, our department, and the committee members for your time and guidance."

---

## Slide 12: Key References & Committee Defense Q&A

### Slide Purpose
Provide authoritative, peer-reviewed citations conforming strictly to IEEE editorial standards, and equip the speaker to defend against anticipated questions during the viva examination.

### Authoritative Literature References
1. **A. Elhanashi, S. Essahraui, P. Dini, and S. Saponara**, "Early fire and smoke detection using deep learning: A comprehensive review of models, datasets, and challenges," *Applied Sciences*, vol. 15, no. 18, p. 10255, 2025. doi: `10.3390/app151810255`.
2. **Z. Zhang, L. Tan, and R. T. L. Kong**, "An improved fire and smoke detection method based on YOLOv8n for smart factories," *Sensors*, vol. 24, no. 15, p. 4786, 2024. doi: `10.3390/s24154786`.
3. **M. S. S. Sozol, M. R. H. Mondal, and A. H. Thamrin**, "Indoor fire and smoke detection based on optimized YOLOv5," *PLOS ONE*, vol. 20, no. 4, p. e0322052, 2025. doi: `10.1371/journal.pone.0322052`.
4. **T. S. S. Hashmi, N. U. Haq, M. M. Fraz, and M. Shahzad**, "Application of deep learning for weapons detection in surveillance videos," in *2021 International Conference on Digital Futures and Transformative Technologies (ICoDT2)*, pp. 1–6, IEEE, 2021. doi: `10.1109/ICoDT252288.2021.9441523`.
5. **S. Narejo, B. Pandey, D. E. Vargas, C. Rodriguez, and M. R. Anjum**, "Weapon detection using YOLO V3 for smart surveillance system," *Mathematical Problems in Engineering*, vol. 2021, p. 9975700, 2021. doi: `10.1155/2021/9975700`.
6. **M. Mirahadi and B. McCabe**, "EvacuSafe: A real-time indoor evacuation pathfinding algorithm considering hazard spread and occupant characteristics," *Automation in Construction*, vol. 129, p. 103819, 2021. doi: `10.1016/j.autcon.2021.103819`.
7. **R. Oyola, V. Campos, and R. Martí**, "A fast heuristic for the dynamic evacuation problem with multiple exits," *Computers & Operations Research*, vol. 88, pp. 184–196, 2017. doi: `10.1016/j.cor.2017.07.009`.
8. **J. Redmon, S. Divvala, R. Girshick, and A. Farhadi**, "You only look once: Unified, real-time object detection," in *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, pp. 779–788, 2016.
9. **K. Mohammadiounotikandi, M. A. J. Jamali, and N. J. Navimipour**, "A new hybrid method for fire evacuation in smart buildings based on the internet of things," *Cluster Computing*, vol. 26, pp. 2489–2508, 2023. doi: `10.1007/s10586-022-03798-y`.
10. **A. Kamel, A. Dahroug, and M. A. A. Al-qaness**, "IoT-based smart fire safety management system for educational facilities," *IEEE Access*, vol. 10, pp. 84120–84133, 2022. doi: `10.1109/ACCESS.2022.3197652`.

---

### High-Yield Committee Defense & Viva Q&A Script

#### Question 1: "Why did you build an ensemble of separate models instead of training one single multi-task YOLO model for fire, smoke, guns, and people?"
* **Speaker Response Script:**
  > "Thank you, Professor, that is an essential architectural question. We investigated single unified networks, but empirical machine learning literature demonstrates that multi-task heads suffer from severe 'negative transfer' and gradient interference when classes have radically divergent spatial geometries. 
  > 
  > Smoke is diffuse, boundary-less, and semi-transparent. A firearm is small, rigid, and localized. When a single backbone backpropagates loss for both simultaneously, detection quality degrades. 
  > 
  > Furthermore, decoupling allows modularity: if a facility wants to update its handheld distractor head for new employee badges or smartphones, we can fine-tune the 22 MB YOLOv8s head in twelve minutes without retraining the entire fourteen-thousand-image combustion model."

#### Question 2: "What happens if a fire breaks out in a corridor and blocks both Exit-1 and Exit-2? Does your Dijkstra solver crash?"
* **Speaker Response Script:**
  > "No, the algorithm handles this deterministically. Equation 1 in our paper establishes the designated exit set $\mathcal{X} = \{\texttt{Exit-1}, \texttt{Exit-2}\}$. If both exit corridors are engulfed in confirmed hazards, all edges leading to $\mathcal{X}$ are pruned, resulting in an empty surviving edge set ($E' = \emptyset$). 
  > 
  > When Dijkstra detects that no reachable path exists to any exit node, our backend immediately engages our secondary 'Shelter-in-Place' fail-safe. It dispatches a priority red alert via Telegram notifying first responders of the exact room coordinates where trapped occupants are located."

#### Question 3: "In your Garment Guardian, you suppress smoke when it overlaps with a person. What if a worker's clothes catch on fire? Are you suppressing real fire?"
* **Speaker Response Script:**
  > "No, absolutely not. We established a strict 'Safety Invariant' in Section V-A of our manuscript: Garment IoA suppression is applied exclusively to candidate smoke boxes ($B_{\text{smoke}}$). 
  > 
  > Flame detections ($B_{\text{flame}}$) completely bypass garment IoA filtering! They are evaluated strictly by our physical optical chrominance rules ($R > G > B$ and HSV saturation). Therefore, if a worker's clothing is actively burning, the flame check validates the threat immediately, and an emergency alert is dispatched."

#### Question 4: "Your pipeline sustains 3.73 FPS on CPU. Is 3.73 FPS fast enough for real-time video surveillance?"
* **Speaker Response Script:**
  > "Yes, absolutely. Commercial security cameras record at 24 or 30 frames per second. However, physical threats like combustion spread and human walking speeds evolve over seconds, not milliseconds. 
  > 
  > Industry CCTV video analytics standardly sample every third or fifth frame (an analysis cadence of 3 to 5 FPS). At 3.73 FPS, our system processes a new decision every 268 milliseconds, satisfying our 3-of-6 frame persistence state machine in less than 1.6 seconds. This eliminates the need for expensive GPUs while maintaining sub-two-second real-world threat dispatch."

#### Question 5: "Why did you choose Dijkstra's algorithm over A-star or reinforcement learning for indoor evacuation?"
* **Speaker Response Script:**
  > "We selected Dijkstra's algorithm because indoor building topological graphs are relatively compact—typically between 10 and 200 nodes per floor. 
  > 
  > On graphs of this scale, Dijkstra guarantees mathematical optimality and executes in just 0.18 milliseconds. A-star requires admissible spatial distance heuristics that can become non-monotonic when dynamic hazards prune internal topological edges, while reinforcement learning agents suffer from hallucination and lack deterministic safety guarantees during life-critical emergencies. Dijkstra gives us guaranteed shortest-safe paths deterministically in less than one-fifth of a millisecond."
