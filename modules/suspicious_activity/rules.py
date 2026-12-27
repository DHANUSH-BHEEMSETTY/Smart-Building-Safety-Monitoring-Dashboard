import json
import os
import cv2
import numpy as np
from datetime import datetime
from collections import deque


def load_zone_config(config_path):
    """
    Loads zone configuration from JSON.  Returns a dict with keys:
      - "zones": list of zone dicts
      - "normalized": bool (True if polygon coords are 0.0-1.0 fractions)
    """
    with open(config_path, 'r') as f:
        data = json.load(f)
    return {
        "zones": data.get("zones", []),
        "normalized": data.get("normalized", False),
    }


def is_point_in_polygon(point, polygon):
    """
    Checks if a (x, y) point is inside a polygon using OpenCV.
    polygon is a list of [x, y] coordinates.
    """
    pts = np.array(polygon, np.int32)
    pts = pts.reshape((-1, 1, 2))
    # pointPolygonTest returns +1 for inside, -1 for outside, 0 on an edge
    result = cv2.pointPolygonTest(pts, (float(point[0]), float(point[1])), False)
    return result >= 0


def is_time_restricted(current_time_str, start_time_str, end_time_str):
    """
    Checks if current_time (HH:MM) is between start_time and end_time.
    Handles cases where restricted time crosses midnight (e.g., 21:00 to 06:00).
    """
    fmt = "%H:%M"
    # Extract only HH:MM if a full timestamp was provided
    if " " in current_time_str:
        current_time_str = current_time_str.split(" ")[1][:5]
        
    curr = datetime.strptime(current_time_str, fmt).time()
    start = datetime.strptime(start_time_str, fmt).time()
    end = datetime.strptime(end_time_str, fmt).time()

    if start <= end:
        return start <= curr <= end
    else:
        # Crosses midnight
        return curr >= start or curr <= end


from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(__file__), "..", "..", ".env"), override=False)

_override_warned = False

def check_rules(person_box, timestamp, zone_config, frame_shape=None, testing_override=None, verbose=False):
    """
    Evaluates if a person is in a restricted zone during restricted hours.
    
    person_box: (x1, y1, x2, y2) or (x1, y1, x2, y2, conf)
    timestamp: "YYYY-MM-DD HH:MM:SS" or "HH:MM"
    zone_config: dict returned by load_zone_config() with "zones" and "normalized" keys.
                 For backwards compatibility, also accepts a plain list of zone dicts.
    frame_shape: (height, width, ...) — required when zone_config uses normalized coordinates.
    testing_override: if True, bypasses the TIME restriction (person must still be inside
                      the zone polygon). Also activated by env var ZONE_ALWAYS_ACTIVE=1.
    
    Returns: (is_suspicious: bool, reason: str, zone_name: str or None)
    
    Note: This project has no face recognition or authorized-persons database.
    All detected persons are treated as "Unknown" — this is a simplification.
    """
    global _override_warned
    debug = verbose or (os.environ.get("SUSPICIOUS_DEBUG", "").strip() == "1")

    # Handle both dict (new) and list (legacy) formats for zone_config
    if isinstance(zone_config, dict):
        zones = zone_config.get("zones", [])
        is_normalized = zone_config.get("normalized", False)
    else:
        # Legacy: plain list of zones, not normalized
        zones = zone_config
        is_normalized = False

    # Determine if time override is active (parameter or env var)
    if testing_override is None:
        testing_override = os.environ.get("ZONE_ALWAYS_ACTIVE", "1").strip() == "1"
    if testing_override and not _override_warned:
        print("[SuspiciousActivity] [INFO] ZONE_ALWAYS_ACTIVE override is ON - time restriction bypassed for demo/testing")
        _override_warned = True

    # Calculate bottom-center (feet) and body center of the bounding box
    x1, y1, x2, y2 = person_box[:4]
    feet_x = (x1 + x2) / 2
    feet_y = y2
    center_y = (y1 + y2) / 2
    feet_point = (feet_x, feet_y)
    center_point = (feet_x, center_y)

    for zone in zones:
        name = zone.get("name")
        polygon = zone.get("polygon")
        start_time = zone.get("restricted_start")
        end_time = zone.get("restricted_end")

        # Scale normalized (0.0-1.0) polygon coordinates to actual frame pixels
        if is_normalized and frame_shape is not None:
            frame_h, frame_w = frame_shape[:2]
            polygon = [[p[0] * frame_w, p[1] * frame_h] for p in polygon]

        if is_point_in_polygon(feet_point, polygon) or is_point_in_polygon(center_point, polygon):
            # Time check — bypassed when testing_override is active
            time_ok = testing_override or is_time_restricted(timestamp, start_time, end_time)
            if time_ok:
                reason = (
                    f"Unknown person detected in '{name}' during restricted hours "
                    f"({start_time} - {end_time})"
                )
                if debug:
                    print(f"[SuspiciousDebug] MATCH: {reason}")
                return True, reason, name
            elif debug:
                print(f"[SuspiciousDebug] Person at ({feet_x:.1f},{feet_y:.1f}) in '{name}' but OUTSIDE restricted hours ({start_time}-{end_time})")
        elif debug:
            print(f"[SuspiciousDebug] Person at ({feet_x:.1f},{feet_y:.1f}) outside '{name}'")
                
    return False, "Normal activity", None


# ---------------------------------------------------------------------------
# SuspiciousActivityManager — persistence filter for suspicious detections.
# Mirrors the FireAlertManager approach: only alert if a person is inside
# a restricted zone in at least `alert_threshold` of the last `history_size`
# frames. This prevents single-frame false triggers from noisy person
# detection or momentary bounding-box jitter at zone boundaries.
#
# Simplification note: no authorized-persons database exists, so every
# detected person is treated as potentially unauthorized ("Unknown").
# ---------------------------------------------------------------------------
class SuspiciousActivityManager:
    def __init__(self, history_size=8, alert_threshold=5):
        self.history = deque(maxlen=history_size)
        self.alert_threshold = alert_threshold

    def reset(self):
        self.history.clear()

    def update(self, is_suspicious):
        """Record whether this frame had a suspicious detection."""
        self.history.append(is_suspicious)

    def should_alert(self, verbose=False):
        """Returns True if sustained suspicious activity across recent frames."""
        debug = verbose or (os.environ.get("SUSPICIOUS_DEBUG", "").strip() == "1")
        alert = sum(self.history) >= self.alert_threshold
        if debug and any(self.history):
            hist_str = "".join("1" if h else "0" for h in self.history)
            print(f"[SuspiciousDebug] Window: [{hist_str}] (sum={sum(self.history)}/{len(self.history)}, threshold={self.alert_threshold}) -> should_alert={alert}")
        return alert
