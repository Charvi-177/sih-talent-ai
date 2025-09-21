import cv2
import mediapipe as mp
import json
import os

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

def extract_pose(image_path, out_json="outputs/pose.json"):
    os.makedirs(os.path.dirname(out_json) or ".", exist_ok=True)

    image = cv2.imread(image_path)
    height, width, _ = image.shape

    with mp_pose.Pose(static_image_mode=True,
                      model_complexity=1,
                      min_detection_confidence=0.5) as pose:
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        res = pose.process(image_rgb)

        frame_data = {"height": height, "width": width, "landmarks": None}
        if res.pose_landmarks:
            lm_list = []
            for i, lm in enumerate(res.pose_landmarks.landmark):
                lm_list.append({
                    "index": i,
                    "x_norm": float(lm.x),
                    "y_norm": float(lm.y),
                    "z_norm": float(lm.z),
                    "visibility": float(lm.visibility),
                    "x_px": int(lm.x * width),
                    "y_px": int(lm.y * height)
                })
            frame_data["landmarks"] = lm_list

        with open(out_json, "w") as f:
            json.dump(frame_data, f, indent=2)

    print(f"Pose saved to {out_json}")
