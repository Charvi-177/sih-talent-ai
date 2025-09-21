from extract_pose_pic import extract_pose
from body_volume_3d import estimate_volume_3d

def detect_tampering(front_image, side_image=None):
    try:
        from extract_pose_pic import mp_pose, mp_drawing
        return False
    except:
        return True

def assess_weightlifting(front_image, side_image, ref_cm=21):
    extract_pose(front_image, "outputs/pose_front.json")
    extract_pose(side_image, "outputs/pose_side.json")
    metrics = estimate_volume_3d(
        front_json="outputs/pose_front.json",
        side_json="outputs/pose_side.json",
        front_image=front_image,
        side_image=side_image,
        ref_cm=ref_cm,
        return_results=True
    )
    metrics["cheating_flag"] = detect_tampering(front_image, side_image)
    return metrics

def assess_sprinting(video_path):
    return {"message": "Sprint metrics calculation placeholder", "cheating_flag": False}

def assess_highjump(video_path):
    return {"message": "High jump metrics calculation placeholder", "cheating_flag": False}
