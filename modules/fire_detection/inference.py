import os
import cv2
import numpy as np
from ultralytics import YOLO
from collections import deque

# ---------------------------------------------------------------------------
# Confidence thresholds — calibrated to the YOLOv11n fire/smoke model's
# measured output range on real fire footage.
#   Fire:  model peak conf ~0.54 on confirmed fire (mAP@50 = 68.9%)
#   Smoke: model peak conf ~0.46 on confirmed smoke (mAP@50 = 80.7%)
# The chrominance validator (fire) and 7-stage texture validator (smoke)
# serve as the primary false-positive guards, NOT these thresholds.
# ---------------------------------------------------------------------------
FIRE_CONF_THRESHOLD = 0.35
SMOKE_CONF_THRESHOLD = 0.40

# ---------------------------------------------------------------------------
# Model loading — YOLOv11 trained weights (preferred), fallback to YOLOv8
# ---------------------------------------------------------------------------
model = None

def get_model():
    global model
    if model is None:
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

        # Priority 1: YOLOv11 fine-tuned weights (from Kaggle training)
        yolo11_path = os.path.join(base_dir, "models", "yolo11n_fire_smoke_best.pt")

        # Priority 2: Legacy YOLOv8 weights (local training)
        yolov8_path = os.path.join(base_dir, "runs", "fire_smoke_det", "weights", "best.pt")

        if os.path.exists(yolo11_path):
            print(f"[FireDetection] Loading YOLOv11 fire/smoke model from {yolo11_path}")
            model = YOLO(yolo11_path)
        elif os.path.exists(yolov8_path):
            print(f"[FireDetection] YOLOv11 weights not found. Falling back to YOLOv8 weights at {yolov8_path}")
            model = YOLO(yolov8_path)
        else:
            raise FileNotFoundError(
                f"No fire/smoke model weights found.\n"
                f"  Expected YOLOv11: {yolo11_path}\n"
                f"  Fallback YOLOv8:  {yolov8_path}\n"
                f"Please ensure trained weights are located in the models/ directory."
            )
    return model


# ---------------------------------------------------------------------------
# Chrominance & Texture Verification Guardians (Eliminates Plain Background False Alarms)
# ---------------------------------------------------------------------------
def validate_flame_chrominance(bgr_crop, min_flame_ratio=0.035):
    """
    Validates whether the detected bounding box actually exhibits real flame optical properties.
    A genuine flame possesses distinct combustion chrominance:
      - RGB: High Red intensity, with Red strictly exceeding Green, and Green exceeding Blue (R > G > B).
      - HSV: Hue within combustion red/orange/yellow ranges (0-45 or 160-180),
             substantial saturation (S >= 35), and high value/brightness (V >= 70).
             
    White walls, neutral backgrounds, skin, and white clothing have near-zero saturation (S < 20)
    and nearly balanced R, G, B channels, yielding flame_ratio = 0.00.
    """
    if bgr_crop is None or bgr_crop.size == 0:
        return False, 0.0

    hsv = cv2.cvtColor(bgr_crop, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    b = bgr_crop[:, :, 0].astype(int)
    g = bgr_crop[:, :, 1].astype(int)
    r = bgr_crop[:, :, 2].astype(int)

    flame_mask = (
        (r > g) & (g > b) & (r > 130) & ((r - b) > 20) &
        (((h <= 45) | (h >= 160)) & (s >= 35) & (v >= 70))
    )
    flame_pixels = np.sum(flame_mask)
    total_pixels = bgr_crop.shape[0] * bgr_crop.shape[1]
    if total_pixels == 0:
        return False, 0.0

    flame_ratio = float(flame_pixels / total_pixels)
    return flame_ratio >= min_flame_ratio, flame_ratio


def validate_smoke_region(bgr_crop):
    """
    Strictly validates whether a region is actual smoke vs common false-positive sources:
    white walls, plain backgrounds, skin tone, dyed clothing/fabric, indoor lighting glare.

    Real smoke characteristics:
      - Grey/dark turbulent texture with high spatial variance
      - Achromatic: low saturation across all color spectrums
      - Edge density from turbulent dispersion boundaries (Laplacian variance >= 40)
      - NOT dominated by skin-tone hues or dyed fabric colors (blue, indigo, cyan, green, purple)

    False positives (REJECTED):
      - Bright white/light grey flat surfaces (wall, shirt): high V, low S, low texture
      - Skin tone regions: high S in orange/brown hue range
      - Dyed clothing / fabric: blue, cyan, indigo, or green colored fabrics
      - Uniform solid-color backgrounds: low texture variance
      - Small crops that could be any surface artifact
    """
    if bgr_crop is None or bgr_crop.size == 0:
        return False

    h_crop, w_crop = bgr_crop.shape[:2]
    total_pixels = h_crop * w_crop

    # --- Guard 1: Reject crops that are too small (less than 3% of a 640x480 frame) ---
    if total_pixels < 921:  # ~3% of 30720 = 640*480*0.03
        return False

    hsv = cv2.cvtColor(bgr_crop, cv2.COLOR_BGR2HSV)
    h_ch = hsv[:, :, 0]
    s_ch = hsv[:, :, 1]
    v_ch = hsv[:, :, 2]

    mean_s = float(np.mean(s_ch))
    mean_v = float(np.mean(v_ch))
    std_v  = float(np.std(v_ch))
    std_s  = float(np.std(s_ch))

    # --- Guard 2: Bright flat surfaces — white wall, white shirt, ceiling tile ---
    # Low saturation + high brightness + low texture = definitively NOT smoke
    if mean_s < 30 and mean_v > 170 and std_v < 22.0:
        return False

    # --- Guard 3: Uniform mid-grey background with little texture ---
    if mean_s < 22 and 90 < mean_v < 200 and std_v < 18.0:
        return False

    # --- Guard 4: Skin-tone false positive guard ---
    # Skin in HSV: Hue 0-22, Saturation 45-200, Value >= 70
    # If dominant hue is skin-like, reject (person's face/neck/arms)
    skin_mask = (h_ch <= 22) & (s_ch >= 45) & (s_ch <= 200) & (v_ch >= 70)
    skin_ratio = float(np.sum(skin_mask)) / total_pixels
    if skin_ratio > 0.18:
        return False

    # --- Guard 5: Texture/turbulence check using Laplacian variance ---
    # Real smoke has turbulent boundaries. Flat walls/clothing have near-zero edge variance.
    gray = cv2.cvtColor(bgr_crop, cv2.COLOR_BGR2GRAY)
    lap_var = float(cv2.Laplacian(gray, cv2.CV_64F).var())
    if lap_var < 40.0:  # Insufficient edge complexity — likely flat surface
        return False

    # --- Guard 6: Colored clothing / dyed fabric guard ---
    # Real smoke is achromatic (grey/black/white). Dyed clothes contain blue, cyan, indigo, or green.
    cool_colored_mask = ((h_ch >= 85) & (h_ch <= 140) & (s_ch >= 25)) | ((h_ch >= 35) & (h_ch < 85) & (s_ch >= 30))
    cool_ratio = float(np.sum(cool_colored_mask)) / total_pixels
    if cool_ratio > 0.15:  # > 15% blue/green fabric pixels = clothing/furniture, not smoke
        return False

    # --- Guard 7: Smoke should NOT be highly colorful (real smoke is grey/dark) ---
    vivid_mask = (s_ch > 70) & (v_ch > 50)
    vivid_ratio = float(np.sum(vivid_mask)) / total_pixels
    if vivid_ratio > 0.20:  # More than 20% saturated color = colored object, not smoke
        return False

    # --- Guard 8: Smoke occupying very bright white region — glare/light fixture ---
    bright_mask = v_ch > 230
    bright_ratio = float(np.sum(bright_mask)) / total_pixels
    if bright_ratio > 0.40:  # Mostly blown-out bright white = light source/wall, not smoke
        return False

    return True


# ---------------------------------------------------------------------------
# Raw detection with dual validation
# ---------------------------------------------------------------------------
def detect_fire_raw(frame, person_boxes=None, fire_conf_threshold=FIRE_CONF_THRESHOLD, smoke_conf_threshold=SMOKE_CONF_THRESHOLD, verbose=False):
    """
    Runs YOLO inference on a frame with physical verification guards:
      - Fire: Conf >= FIRE_CONF_THRESHOLD AND passes flame chrominance validation (flame_ratio >= 3.5%).
      - Smoke: Conf >= SMOKE_CONF_THRESHOLD AND passes 8-stage smoke region validation
               AND suppresses candidate boxes that overlap with detected human body/clothing.
    Eliminates false alarms from plain backgrounds, white walls, skin, and clothing.
    """
    debug = verbose or (os.environ.get("FIRE_DEBUG", "").strip() == "1")
    m = get_model()
    results = m(frame, verbose=False)

    detections = []
    h_frame, w_frame = frame.shape[:2]

    raw_count = sum(len(r.boxes) for r in results)
    if debug and raw_count > 0:
        print(f"[FireDebug] Raw detections count: {raw_count}")

    # Lazily detect persons if not provided, to guard against clothing/human false smoke
    if person_boxes is None:
        try:
            from modules.suspicious_activity.detection import detect_person
            person_boxes = detect_person(frame)
        except Exception:
            person_boxes = []

    for r in results:
        for box in r.boxes:
            conf = float(box.conf[0].item())
            cls_id = int(box.cls[0].item())
            cls_name = m.names.get(cls_id, "hazard").lower()

            xyxy = box.xyxy[0].cpu().numpy()
            x1, y1, x2, y2 = map(int, xyxy)
            x1, y1 = max(0, x1), max(0, y1)
            x2, y2 = min(w_frame, x2), min(h_frame, y2)

            crop = frame[y1:y2, x1:x2]
            if crop.size == 0:
                continue

            # Class 1: Fire
            if cls_id == 1 or "fire" in cls_name:
                if conf < fire_conf_threshold:
                    if debug:
                        print(f"[FireDebug] REJECT fire: conf {conf:.2f} < threshold {fire_conf_threshold:.2f}")
                    continue
                is_flame, flame_ratio = validate_flame_chrominance(crop)
                if not is_flame:
                    if debug:
                        print(f"[FireDebug] REJECT fire (optical guard): flame_ratio {flame_ratio*100:.1f}% < min threshold")
                    continue
                if debug:
                    print(f"[FireDebug] ACCEPT fire: conf {conf:.2f}, flame_ratio {flame_ratio*100:.1f}%, box ({x1},{y1})-({x2},{y2})")
                detections.append({
                    "conf": conf,
                    "xyxy": xyxy,
                    "cls": cls_id,
                    "name": "fire",
                    "flame_ratio": flame_ratio
                })

            # Class 0: Smoke
            elif cls_id == 0 or "smoke" in cls_name:
                if conf < smoke_conf_threshold:
                    if debug:
                        print(f"[FireDebug] REJECT smoke: conf {conf:.2f} < threshold {smoke_conf_threshold:.2f}")
                    continue

                # Human Body / Clothing Suppression:
                # Reject candidate smoke boxes that heavily overlap with a detected person's body/clothes
                if person_boxes:
                    smoke_box_area = (x2 - x1) * (y2 - y1)
                    is_person_body = False
                    for p in person_boxes:
                        px1, py1, px2, py2 = int(p[0]), int(p[1]), int(p[2]), int(p[3])
                        ix1, iy1 = max(x1, px1), max(y1, py1)
                        ix2, iy2 = min(x2, px2), min(y2, py2)
                        if ix2 > ix1 and iy2 > iy1:
                            inter_area = (ix2 - ix1) * (iy2 - iy1)
                            if smoke_box_area > 0 and (inter_area / smoke_box_area) > 0.40:
                                is_person_body = True
                                break
                    if is_person_body:
                        if debug:
                            print(f"[FireDebug] REJECT smoke: candidate box overlaps with detected person body/clothing")
                        continue

                if not validate_smoke_region(crop):
                    if debug:
                        print(f"[FireDebug] REJECT smoke (texture/region guard failed)")
                    continue
                if debug:
                    print(f"[FireDebug] ACCEPT smoke: conf {conf:.2f}, box ({x1},{y1})-({x2},{y2})")
                detections.append({
                    "conf": conf,
                    "xyxy": xyxy,
                    "cls": cls_id,
                    "name": "smoke",
                    "flame_ratio": 0.0
                })

    return detections


# ---------------------------------------------------------------------------
# FireAlertManager — Multi-frame temporal filtering to prevent false alerts
# ---------------------------------------------------------------------------
class FireAlertManager:
    def __init__(self, history_size=10, alert_threshold=4, area_threshold_pct=2.0):
        """
        Temporal filtering to distinguish real fires from transient single-frame glitches.
        
        history_size: Sliding window size (10 sampled frames ~= 2 seconds at every-5th-frame sampling).
        alert_threshold: 4 positive detections within window triggers FULL_ALERT.
        area_threshold_pct: Large flame area >= 2.0% triggers immediate FULL_ALERT.
        """
        self.history = deque(maxlen=history_size)
        self.alert_threshold = alert_threshold
        self.area_threshold_pct = area_threshold_pct
        self.last_hazard_type = "normal"

    def reset(self):
        """Resets detection history (useful when starting a new video or session)."""
        self.history.clear()
        self.last_hazard_type = "normal"

    def process_detections(self, detections, frame_shape, verbose=False):
        """
        Process raw verified detections and apply filtering logic.
        Returns: (status, highest_conf, max_area_pct)
        status can be "NORMAL", "MINOR_LOW_SEVERITY", or "FULL_ALERT".
        """
        debug = verbose or (os.environ.get("FIRE_DEBUG", "").strip() == "1")
        frame_area = frame_shape[0] * frame_shape[1]
        highest_conf = 0.0
        max_area_pct = 0.0
        dominant_hazard = "normal"

        for det in detections:
            conf = det['conf']
            if conf > highest_conf:
                highest_conf = conf
                dominant_hazard = det.get('name', 'fire')

            x1, y1, x2, y2 = det['xyxy']
            area = (x2 - x1) * (y2 - y1)
            area_pct = (area / frame_area) * 100
            if area_pct > max_area_pct:
                max_area_pct = area_pct

        is_detected = len(detections) > 0
        self.history.append(is_detected)

        # Sustained: At least alert_threshold detections in the sliding window
        sustained = sum(self.history) >= self.alert_threshold

        # Large emergency shortcut: Area >= 2.0% triggers immediate emergency ONLY for confirmed flame/fire.
        # Smoke is diffuse by nature and requires multi-frame temporal persistence (>= alert_threshold)
        # to prevent single-frame clothing/shadow false alarms from triggering sirens.
        large_emergency = (max_area_pct >= self.area_threshold_pct) and (dominant_hazard != "smoke")

        status = "NORMAL"
        if is_detected:
            if sustained or large_emergency:
                status = "FULL_ALERT"
                self.last_hazard_type = dominant_hazard
            else:
                status = "MINOR_LOW_SEVERITY"
                self.last_hazard_type = dominant_hazard
        else:
            if not any(self.history):
                self.last_hazard_type = "normal"

        if debug and is_detected:
            hist_str = "".join("1" if h else "0" for h in self.history)
            print(f"[FireDebug] Status: {status} | Conf: {highest_conf:.2f} | Area: {max_area_pct:.2f}% | Window: [{hist_str}] (sum={sum(self.history)}/{len(self.history)})")

        return status, highest_conf, max_area_pct


# ---------------------------------------------------------------------------
# Global alert manager instance — shared across frames for temporal filtering
# ---------------------------------------------------------------------------
_global_alert_manager = FireAlertManager(history_size=10, alert_threshold=4, area_threshold_pct=2.0)


def reset_fire_alert_history():
    """Resets the global persistence filter state."""
    _global_alert_manager.reset()


def detect_fire(frame, person_boxes=None, fire_conf_threshold=FIRE_CONF_THRESHOLD, smoke_conf_threshold=SMOKE_CONF_THRESHOLD, verbose=False):
    """
    Main fire detection entry point with temporal filtering and optical chrominance verification.
    
    Returns (status, highest_confidence, dominant_hazard) where status is one of:
      - "NORMAL" — no fire detected (or transient noise filtered out)
      - "MINOR_LOW_SEVERITY" — fire/smoke detected but building persistence history
      - "FULL_ALERT" — sustained fire (>=4 detections out of 10) or large confirmed hazard (area >= 2%)
    """
    detections = detect_fire_raw(frame, person_boxes=person_boxes, fire_conf_threshold=fire_conf_threshold, smoke_conf_threshold=smoke_conf_threshold, verbose=verbose)
    status, highest_conf, _ = _global_alert_manager.process_detections(detections, frame.shape, verbose=verbose)
    dominant_hazard = _global_alert_manager.last_hazard_type if status in ("MINOR_LOW_SEVERITY", "FULL_ALERT") else "normal"
    return status, highest_conf, dominant_hazard


# ---------------------------------------------------------------------------
# Standalone test
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    dummy_frame = np.zeros((480, 640, 3), dtype=np.uint8)
    status, conf, hazard = detect_fire(dummy_frame)
    print(f"Test on blank frame: Status={status}, Conf={conf:.2f}, Hazard={hazard}")

