import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import JSONResponse, StreamingResponse
import cv2
import numpy as np
from datetime import datetime
import json

from dotenv import load_dotenv
load_dotenv(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".env")), override=False)

from modules.fire_detection.inference import detect_fire, reset_fire_alert_history
from modules.suspicious_activity.detection import detect_person, detect_weapon, WeaponAlertManager
from modules.suspicious_activity.rules import check_rules, load_zone_config, SuspiciousActivityManager
from modules.evacuation_routing.floor_plan import create_floor_plan_graph, find_escape_route, plot_floor_plan
from modules.notifications.telegram_notifier import send_telegram_alert, reset_rate_limits

app = FastAPI()

# Load zone config
ZONE_CONFIG_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "modules", "suspicious_activity", "zone_config.json"))
zone_config = load_zone_config(ZONE_CONFIG_PATH)

# Suspicious activity persistence filter — 3 of last 6 frames for responsive video analysis
_suspicious_manager = SuspiciousActivityManager(history_size=6, alert_threshold=3)

# Weapon detection persistence filter — confirmed when brought out completely (3 of last 6 frames >= 0.40)
_weapon_manager = WeaponAlertManager(history_size=6, alert_threshold=3, conf_threshold=0.40)

# Incident notification flags — ensure each hazard is notified once per incident
_fire_notified = False
_suspicious_notified = False
_weapon_notified = False

# Initialize floor plan graph
floor_graph = create_floor_plan_graph()

@app.get("/")
async def root():
    return {
        "status": "online",
        "message": "Smart Building Safety Monitoring Dashboard Backend is running.",
        "docs": "/docs",
        "endpoints": {
            "analyze_frame": "/analyze-frame (POST)",
            "evacuation_route": "/evacuation-route (POST)",
            "docs": "/docs (GET)"
        }
    }

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/reset")
async def reset_state():
    global _fire_notified, _suspicious_notified, _weapon_notified
    reset_fire_alert_history()
    reset_rate_limits()
    _suspicious_manager.reset()
    _weapon_manager.reset()
    _fire_notified = False
    _suspicious_notified = False
    _weapon_notified = False
    return {"status": "reset_complete"}


@app.post("/analyze-frame")
async def analyze_frame(
    file: UploadFile = File(...),
    zone: str = Form("102"),
    timeline: str = Form(None)
):
    global _fire_notified, _suspicious_notified, _weapon_notified

    # Read the image frame
    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    if frame is None:
        return JSONResponse(status_code=400, content={"error": "Invalid image file"})

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # ---------------------------------------------------------------------------
    # Run detectors — prioritized incident notification without spam
    # ---------------------------------------------------------------------------

    # Detect persons once — shared across fire suppression and suspicious activity evaluation
    person_boxes = detect_person(frame)

    # 1. Fire/Smoke Detection (with person-aware clothing suppression)
    fire_status, fire_conf, hazard_type = detect_fire(frame, person_boxes=person_boxes)

    # Immediate return only on confirmed FULL_ALERT (sustained fire emergency)
    if fire_status == "FULL_ALERT":
        if not _fire_notified:
            _fire_notified = True
            send_telegram_alert(alert_type="fire", location=zone, confidence=fire_conf, timeline=timeline)
        return {"tag": "fire", "confidence": fire_conf, "hazard": hazard_type, "timeline": timeline, "is_new": True}

    # 2. Suspicious Activity Detection (Evaluate first so suspicious person is notified FIRST)
    frame_suspicious = False
    suspicious_reason = ""
    suspicious_zone_name = None
    for box in person_boxes:
        is_suspicious, reason, zone_name = check_rules(
            box, current_time, zone_config, frame_shape=frame.shape
        )
        if is_suspicious:
            frame_suspicious = True
            suspicious_reason = reason
            suspicious_zone_name = zone_name
            break  # one suspicious person per frame is enough

    _suspicious_manager.update(frame_suspicious)
    suspicious_confirmed = _suspicious_manager.should_alert()
    new_suspicious_alert = False
    alert_loc = suspicious_zone_name or (f"Zone {zone}" if not str(zone).lower().startswith("zone") else str(zone))

    if suspicious_confirmed and not _suspicious_notified:
        _suspicious_notified = True
        new_suspicious_alert = True
        send_telegram_alert(alert_type="suspicious_activity", location=alert_loc, details=suspicious_reason, timeline=timeline)

    # 3. Weapon Detection (confirmed only when brought out completely)
    weapon_boxes = detect_weapon(frame)
    _weapon_manager.update(weapon_boxes)
    weapon_confirmed = _weapon_manager.should_alert()
    new_weapon_alert = False
    weapon_loc = f"Zone {zone}" if not str(zone).lower().startswith("zone") else str(zone)
    weapon_details = ""

    if weapon_confirmed:
        best_box = max(weapon_boxes, key=lambda b: b[4]) if weapon_boxes else None
        if best_box:
            weapon_details = f"{best_box[6]} ({best_box[4]:.2f}) identified"
        else:
            weapon_details = "Confirmed lethal weapon threat"

        if not _weapon_notified:
            _weapon_notified = True
            new_weapon_alert = True
            send_telegram_alert(alert_type="weapon_detected", location=weapon_loc, details=weapon_details, timeline=timeline)

    # Return structured response
    if weapon_confirmed:
        return {
            "tag": "weapon_detected",
            "reason": weapon_details,
            "location": weapon_loc,
            "zone": weapon_loc,
            "is_new": new_weapon_alert,
            "has_suspicious": suspicious_confirmed,
            "suspicious_reason": suspicious_reason,
            "suspicious_location": alert_loc,
            "is_new_suspicious": new_suspicious_alert,
            "timeline": timeline
        }

    if suspicious_confirmed:
        return {
            "tag": "suspicious",
            "reason": suspicious_reason,
            "location": alert_loc,
            "zone": alert_loc,
            "is_new": new_suspicious_alert,
            "timeline": timeline
        }

    # 4. Minor fire logged last — only if no weapon/suspicious was found
    if fire_status == "MINOR_LOW_SEVERITY":
        return {"tag": "minor_fire", "confidence": fire_conf, "hazard": hazard_type, "timeline": timeline}

    return {"tag": "normal", "timeline": timeline}


@app.post("/evacuation-route")
async def evacuation_route(fire_origin_room: str = Form(...)):
    # Find the escape route from the fire origin
    path = find_escape_route(floor_graph, fire_origin_room=fire_origin_room, blocked_rooms=[])
    
    if not path:
        return JSONResponse(status_code=404, content={"error": "No safe route found"})

    buf = plot_floor_plan(floor_graph, fire_origin_room=fire_origin_room, path=path)
    return StreamingResponse(buf, media_type="image/png")
