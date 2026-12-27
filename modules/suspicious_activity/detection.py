from ultralytics import YOLO
import os
from collections import deque

# ---------------------------------------------------------------------------
# Person detection — uses generic COCO pretrained model (class 0 = person)
# ---------------------------------------------------------------------------
_person_model = None

def get_model():
    global _person_model
    if _person_model is None:
        _person_model = YOLO("yolov8n.pt")  # COCO pretrained — class 0 is 'person'
    return _person_model

def detect_person(frame, conf_threshold=0.5, verbose=False):
    """
    Takes an OpenCV frame, runs YOLOv8, and returns a list of bounding boxes for persons.
    Each box is a tuple (x1, y1, x2, y2, confidence).
    """
    debug = verbose or (os.environ.get("SUSPICIOUS_DEBUG", "").strip() == "1")
    m = get_model()
    # Run inference
    results = m(frame, verbose=False)

    person_boxes = []

    for r in results:
        for box in r.boxes:
            conf = float(box.conf[0].item())
            cls_id = int(box.cls[0].item())

            # class 0 in COCO dataset is 'person'
            if cls_id == 0:
                if conf >= conf_threshold:
                    x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                    person_boxes.append((x1, y1, x2, y2, conf))
                    if debug:
                        print(f"[PersonDebug] ACCEPT person: conf={conf:.2f}, box=({x1},{y1})-({x2},{y2})")
                elif debug:
                    print(f"[PersonDebug] REJECT person: conf={conf:.2f} < threshold={conf_threshold:.2f}")

    return person_boxes


# ---------------------------------------------------------------------------
# Weapon detection — uses YOLOv8s 6-class fine-tuned model
# Classes: ['gun', 'knife', 'card', 'bill', 'smartphone', 'purse']
# Trained on merged dataset to prevent false positives from common handheld items.
# ---------------------------------------------------------------------------
_weapon_model = None
_weapon_model_v11 = None
_weapon_model_v8s = None
_weapon_model_available = False

# 6-class taxonomy from merged dataset (yolo-weapon-detection-training.ipynb)
WEAPON_CLASS_NAMES = ['gun', 'knife', 'card', 'bill', 'smartphone', 'purse']

# Alert-triggering classes: ONLY gun and knife trigger alerts.
ALERT_WEAPON_CLASSES = {'gun', 'knife'}

def get_weapon_model():
    """
    Loads weapon models:
      - YOLOv11n fine-tuned weapon weights (models/yolo11n_weapon_best.pt)
      - YOLOv8s 6-class model (runs/detect/weapon_detector/weights/best.pt) for distractor filtering
    """
    global _weapon_model, _weapon_model_v11, _weapon_model_v8s, _weapon_model_available
    if not _weapon_model_available:
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

        yolov8s_path = os.path.join(base_dir, "runs", "detect", "weapon_detector", "weights", "best.pt")
        models_v8s_path = os.path.join(base_dir, "models", "yolov8s_weapon_detector_best.pt")
        legacy_path = os.path.join(base_dir, "models", "yolo11n_weapon_best.pt")

        if os.path.exists(yolov8s_path):
            try:
                _weapon_model_v8s = YOLO(yolov8s_path)
            except Exception as e:
                print(f"[WeaponDetection] Note loading v8s: {e}")
        elif os.path.exists(models_v8s_path):
            try:
                _weapon_model_v8s = YOLO(models_v8s_path)
            except Exception as e:
                print(f"[WeaponDetection] Note loading v8s from models: {e}")

        if os.path.exists(legacy_path):
            try:
                _weapon_model_v11 = YOLO(legacy_path)
            except Exception as e:
                print(f"[WeaponDetection] Note loading v11: {e}")

        # Primary model for backwards-compatibility callers
        _weapon_model = _weapon_model_v8s if _weapon_model_v8s is not None else _weapon_model_v11

        if _weapon_model_v11 is not None or _weapon_model_v8s is not None:
            _weapon_model_available = True
            print(f"[WeaponDetection] Active weapon models: v11={_weapon_model_v11 is not None}, v8s={_weapon_model_v8s is not None}")
        else:
            print("[WeaponDetection] WARNING: No fine-tuned weapon models found. Detection disabled.")
            _weapon_model_available = False
            _weapon_model = YOLO("yolov8n.pt")

    return _weapon_model


def _compute_box_iou(box1, box2):
    """Computes Intersection-over-Union (IoU) between two [x1, y1, x2, y2] bounding boxes."""
    xA = max(box1[0], box2[0])
    yA = max(box1[1], box2[1])
    xB = min(box1[2], box2[2])
    yB = min(box1[3], box2[3])
    inter_w = max(0, xB - xA)
    inter_h = max(0, yB - yA)
    inter_area = inter_w * inter_h
    box1_area = max(1, (box1[2] - box1[0]) * (box1[3] - box1[1]))
    box2_area = max(1, (box2[2] - box2[0]) * (box2[3] - box2[1]))
    iou = inter_area / float(box1_area + box2_area - inter_area)
    return iou


def detect_weapon(frame, conf_threshold=0.35, verbose=False):
    """
    Takes an OpenCV frame, runs the ensembled weapon models, and returns
    a list of bounding boxes for confirmed lethal weapons ('gun' or 'knife').
    
    Each box is a tuple (x1, y1, x2, y2, confidence, class_id, class_name).
    
    CRITICAL SAFETY REQUIREMENT:
    Distractor classes ('card', 'bill', 'smartphone', 'purse') NEVER trigger an alert.
    They exist purely to prevent confusing everyday handheld items with weapons.
    If an object in the frame is classified as a distractor with equal or higher
    confidence than a candidate weapon in the same spatial region, the weapon
    candidate is suppressed.
    """
    debug = verbose or (os.environ.get("WEAPON_DEBUG", "").strip() == "1")
    get_weapon_model()

    if not _weapon_model_available:
        return []

    candidate_weapons = []
    detected_distractors = []

    # 1. Run 6-class model if available (extract distractors & weapon candidates)
    v8s_knives = []
    if _weapon_model_v8s is not None:
        r8 = _weapon_model_v8s(frame, verbose=False)[0]
        for box in r8.boxes:
            conf = float(box.conf[0].item())
            cls_id = int(box.cls[0].item())
            raw_name = _weapon_model_v8s.names.get(cls_id, str(cls_id)).lower().strip()
            x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())

            if raw_name in ALERT_WEAPON_CLASSES:
                if raw_name == 'knife':
                    v8s_knives.append((x1, y1, x2, y2, conf))
                if conf >= conf_threshold:
                    candidate_weapons.append((x1, y1, x2, y2, conf, cls_id, raw_name))
            else:
                if conf >= 0.20:
                    detected_distractors.append((x1, y1, x2, y2, conf, cls_id, raw_name))

    # 2. Run fine-tuned YOLOv11 model (robust for video surveillance feeds & motion blur)
    if _weapon_model_v11 is not None:
        r11 = _weapon_model_v11(frame, verbose=False)[0]
        for box in r11.boxes:
            conf = float(box.conf[0].item())
            cls_id = int(box.cls[0].item())
            raw_name = _weapon_model_v11.names.get(cls_id, 'gun').lower().strip()
            # Canonical weapon name
            canonical_name = "gun" if raw_name in ("gun", "pistol", "handgun", "weapon") else ("knife" if raw_name == "knife" else raw_name)
            x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())

            if conf >= conf_threshold:
                # Check if v8s detected knife in this exact region
                for kx1, ky1, kx2, ky2, kconf in v8s_knives:
                    if _compute_box_iou((x1, y1, x2, y2), (kx1, ky1, kx2, ky2)) >= 0.30:
                        canonical_name = "knife"
                        cls_id = 1
                        break
                
                # Check if this region is already represented in candidates with higher confidence
                already_covered = False
                for cidx, (cx1, cy1, cx2, cy2, cconf, ccls, cname) in enumerate(candidate_weapons):
                    if _compute_box_iou((x1, y1, x2, y2), (cx1, cy1, cx2, cy2)) >= 0.50:
                        already_covered = True
                        if conf > cconf:
                            candidate_weapons[cidx] = (x1, y1, x2, y2, conf, cls_id, canonical_name)
                        break

                if not already_covered:
                    candidate_weapons.append((x1, y1, x2, y2, conf, cls_id, canonical_name))

    # 3. Suppress candidate weapons that overlap with higher-confidence distractor objects
    confirmed_weapons = []
    for wx1, wy1, wx2, wy2, wconf, wcls, wname in candidate_weapons:
        suppressed = False
        wbox = (wx1, wy1, wx2, wy2)
        for dx1, dy1, dx2, dy2, dconf, dcls, dname in detected_distractors:
            dbox = (dx1, dy1, dx2, dy2)
            iou = _compute_box_iou(wbox, dbox)
            if iou >= 0.30 and dconf >= (wconf * 0.75):
                suppressed = True
                if debug:
                    print(
                        f"[WeaponDebug] SUPPRESS '{wname}' (conf={wconf:.2f}): overlaps distractor "
                        f"'{dname}' (conf={dconf:.2f}, IoU={iou:.2f})"
                    )
                break

        if not suppressed:
            # Deduplicate closely overlapping weapon boxes
            if not any(_compute_box_iou(wbox, (cx1, cy1, cx2, cy2)) >= 0.60 for cx1, cy1, cx2, cy2, _, _, _ in confirmed_weapons):
                confirmed_weapons.append((wx1, wy1, wx2, wy2, wconf, wcls, wname))
                if debug:
                    print(f"[WeaponDebug] ACCEPT weapon '{wname}': conf={wconf:.2f}, box=({wx1},{wy1})-({wx2},{wy2})")

    return confirmed_weapons


# ---------------------------------------------------------------------------
# WeaponAlertManager — temporal persistence filter for weapon detection.
# Confirms weapon only when brought out completely (sustained across multiple
# frames), filtering out transient 1-frame glitches or false alarms.
# ---------------------------------------------------------------------------
class WeaponAlertManager:
    def __init__(self, history_size=6, alert_threshold=3, conf_threshold=0.40):
        self.history = deque(maxlen=history_size)
        self.alert_threshold = alert_threshold
        self.conf_threshold = conf_threshold
        self.alerted = False

    def reset(self):
        self.history.clear()
        self.alerted = False

    def update(self, weapon_boxes):
        """Record whether this frame had a verified weapon detection meeting confidence threshold."""
        has_weapon = False
        if weapon_boxes:
            for b in weapon_boxes:
                if len(b) >= 5 and b[4] >= self.conf_threshold:
                    has_weapon = True
                    break
        self.history.append(has_weapon)
        return has_weapon

    def should_alert(self):
        """Returns True if weapon presence is sustained across recent frames (brought out completely)."""
        return sum(self.history) >= self.alert_threshold

    def should_notify(self):
        """Returns True ONCE when the weapon is confirmed brought out."""
        if self.should_alert() and not self.alerted:
            self.alerted = True
            return True
        return False
