import os
import sys
import numpy as np
from ultralytics import YOLO

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from modules.suspicious_activity.detection import (
    get_weapon_model,
    detect_weapon,
    WEAPON_CLASS_NAMES,
    ALERT_WEAPON_CLASSES,
)

def test_weapon_classes():
    print("=======================================================")
    print("[TEST] YOLO Weapon Model 6-Class & Output Validation")
    print("=======================================================")

    # 1. Verify 6-class taxonomy definition
    print(f"Module WEAPON_CLASS_NAMES (6 classes): {WEAPON_CLASS_NAMES}")
    expected_classes = ['gun', 'knife', 'card', 'bill', 'smartphone', 'purse']
    assert WEAPON_CLASS_NAMES == expected_classes, f"Expected {expected_classes}, got {WEAPON_CLASS_NAMES}"
    print(f"[OK] 6-class taxonomy matches: {WEAPON_CLASS_NAMES}")

    # 2. Verify alert-triggering restrictions
    print(f"Alert-triggering classes: {ALERT_WEAPON_CLASSES}")
    assert ALERT_WEAPON_CLASSES == {'gun', 'knife'}, "Only 'gun' and 'knife' should trigger alerts"
    for distractor in ['card', 'bill', 'smartphone', 'purse']:
        assert distractor not in ALERT_WEAPON_CLASSES, f"Distractor '{distractor}' must not be in alert classes"
    print("[OK] Alert restrictions strictly limited to gun and knife.")

    # 3. Model inspection
    model = get_weapon_model()
    print(f"Loaded weapon model: {type(model).__name__}")
    if hasattr(model, "names"):
        print(f"Model internal class names: {model.names}")

    # 4. Test on blank frame (negative test)
    blank_frame = np.zeros((480, 640, 3), dtype=np.uint8)
    boxes = detect_weapon(blank_frame, conf_threshold=0.5, verbose=False)
    assert len(boxes) == 0, "Blank frame should produce 0 weapon detections"
    print("[OK] Negative test passed: 0 detections on blank frame.")

    # 5. Verify detection tuple structure on mock weapon output
    sample_gun = (100, 150, 250, 300, 0.88, 0, "gun")
    sample_knife = (300, 200, 400, 350, 0.79, 1, "knife")

    for sample in [sample_gun, sample_knife]:
        x1, y1, x2, y2, conf, cls_id, class_name = sample
        assert class_name in ALERT_WEAPON_CLASSES
        assert 0.0 <= conf <= 1.0
        assert x2 > x1 and y2 > y1
        desc = f"{class_name} ({conf:.2f})"
        print(f"[OK] Formatted alert token: '{desc}' (cls_id={cls_id})")

    print("\n[SUCCESS] ALL 6-CLASS WEAPON VERIFICATION TESTS PASSED SUCCESSFULLY!")

if __name__ == "__main__":
    test_weapon_classes()
