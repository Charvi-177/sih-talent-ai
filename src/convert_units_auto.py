import cv2
import math

def distance(p1, p2):
    return math.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2)

def detect_reference_width(image_path):
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    max_width = 0
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        if w > max_width:
            max_width = w
    return max_width

def pixel_to_cm_ratio(image_path, ref_cm=21):
    ref_pixels = detect_reference_width(image_path)
    ratio = ref_cm / ref_pixels
    print(f"Reference width: {ref_pixels} px, Pixel → cm ratio: {ratio:.4f}")
    return ratio
