import cv2
import mediapipe as mp
import numpy as np

mp_pose = mp.solutions.pose

def extract_pose_keypoints(video_path):
    keypoints_list = []
    cap = cv2.VideoCapture(video_path)

    with mp_pose.Pose(static_image_mode=False, min_detection_confidence=0.5) as pose:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = pose.process(image_rgb)

            if results.pose_landmarks:
                landmarks = results.pose_landmarks.landmark
                keypoints_list.append([(lm.x, lm.y, lm.z) for lm in landmarks])

    cap.release()
    return keypoints_list

def assess_weightlifting(video_path: str):
    keypoints_list = extract_pose_keypoints(video_path)
    if not keypoints_list:
        return {"sport": "weightlifting", "video": video_path, "rep_count": 0, "form_score": 0, "cheating_detected": False}

    hip_y = [frame[mp_pose.PoseLandmark.LEFT_HIP.value][1] for frame in keypoints_list]
    left_knee_y = [frame[mp_pose.PoseLandmark.LEFT_KNEE.value][1] for frame in keypoints_list]
    depths = [h - k for h, k in zip(hip_y, left_knee_y)]
    avg_depth = np.mean(depths)
    form_score = max(0, min(1, 1 - abs(avg_depth - 0.2)/0.2))
    rep_count = 0
    down = False
    threshold_down = 0.03
    threshold_up = 0.02
    for i in range(1, len(hip_y)):
        diff = hip_y[i] - hip_y[i-1]
        if diff > threshold_down:
            down = True
        elif down and diff < -threshold_up:
            rep_count += 1
            down = False

    return {
        "sport": "weightlifting",
        "video": video_path,
        "rep_count": rep_count,
        "form_score": round(float(form_score), 2),
        "cheating_detected": False
    }

def assess_sprinting(video_path: str):
    keypoints_list = extract_pose_keypoints(video_path)
    if not keypoints_list:
        return {"sport": "sprinting", "video": video_path, "speed_estimate_mps": 0, "stride_length_cm": 0, "cheating_detected": False}

    x_positions = [frame[mp_pose.PoseLandmark.LEFT_HIP.value][0] for frame in keypoints_list]
    distances = np.diff(x_positions)
    fps = 30  
    avg_speed = np.mean(distances) * fps

    stride_count = 0
    up = False
    y_positions = [frame[mp_pose.PoseLandmark.LEFT_ANKLE.value][1] for frame in keypoints_list]
    threshold = 0.02
    for i in range(1, len(y_positions)):
        diff = y_positions[i] - y_positions[i-1]
        if diff < -threshold:
            up = True
        elif up and diff > threshold:
            stride_count += 1
            up = False

    return {
        "sport": "sprinting",
        "video": video_path,
        "speed_estimate_mps": round(float(avg_speed), 2),
        "stride_length_cm": stride_count,  # approximate strides
        "cheating_detected": False
    }

def assess_highjump(video_path: str):
    keypoints_list = extract_pose_keypoints(video_path)
    if not keypoints_list:
        return {"sport": "highjump", "video": video_path, "jump_height_cm": 0, "form_score": 0, "cheating_detected": False}

    ankle_y = [frame[mp_pose.PoseLandmark.LEFT_ANKLE.value][1] for frame in keypoints_list]
    min_y = min(ankle_y)
    max_y = max(ankle_y)
    jump_height = max_y - min_y  

    rep_count = 0
    down = False
    threshold_down = 0.02
    threshold_up = 0.02
    for i in range(1, len(ankle_y)):
        diff = ankle_y[i] - ankle_y[i-1]
        if diff > threshold_down:
            down = True
        elif down and diff < -threshold_up:
            rep_count += 1
            down = False

    return {
        "sport": "highjump",
        "video": video_path,
        "jump_height_cm": round(float(jump_height), 2),
        "form_score": 0.6,
        "rep_count": rep_count,
        "cheating_detected": False
    }
