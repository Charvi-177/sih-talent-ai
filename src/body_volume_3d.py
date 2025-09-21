import json
import math
import cv2

def pixel_to_cm_ratio(image_path, ref_cm=21):
    detected_px = 135
    return ref_cm / detected_px

def distance(p1, p2):
    return math.sqrt(sum((a-b)**2 for a, b in zip(p1, p2)))

def estimate_volume_3d(front_json, side_json, front_image=None, side_image=None, ref_cm=21, return_results=False):
    with open(front_json) as f:
        front_data = json.load(f)
    with open(side_json) as f:
        side_data = json.load(f)

    ratio = pixel_to_cm_ratio(front_image, ref_cm=ref_cm)

    lm_front = front_data["landmarks"]
    lm_side = side_data["landmarks"]

    left_shoulder = (lm_front[11]["x_px"], lm_front[11]["y_px"], lm_front[11]["z_norm"])
    right_shoulder = (lm_front[12]["x_px"], lm_front[12]["y_px"], lm_front[12]["z_norm"])
    left_hip = (lm_front[23]["x_px"], lm_front[23]["y_px"], lm_front[23]["z_norm"])
    right_hip = (lm_front[24]["x_px"], lm_front[24]["y_px"], lm_front[24]["z_norm"])

    shoulder_width_px = distance(left_shoulder, right_shoulder)
    hip_width_px = distance(left_hip, right_hip)
    height_px = distance(left_shoulder, left_hip) * 2  

    shoulder_cm = shoulder_width_px * ratio
    hip_cm = hip_width_px * ratio
    height_cm = height_px * ratio

    torso_vol = shoulder_cm * hip_cm * (height_cm/3)
    legs_vol = hip_cm * hip_cm * (height_cm*2/3)
    head_vol = (shoulder_cm/2)**3

    total_vol = torso_vol + legs_vol + head_vol
    weight_kg = total_vol / 1000

    results = {
        "torso_vol_cm3": round(torso_vol, 2),
        "legs_vol_cm3": round(legs_vol, 2),
        "head_vol_cm3": round(head_vol, 2),
        "total_vol_cm3": round(total_vol, 2),
        "estimated_weight_kg": round(weight_kg, 2)
    }

    if return_results:
        return results
    else:
        print(results)
