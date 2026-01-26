import cv2
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_DIR = os.path.join(BASE_DIR, "data", "raw", "vn_signs")
OUT_DIR = os.path.join(BASE_DIR, "data", "processed", "vn_signs")

if not os.path.exists(RAW_DIR):
    raise FileNotFoundError("RAW_DIR not found: " + RAW_DIR)

def rotate_image(image, angle):
    h, w = image.shape[:2]
    center = (w // 2, h // 2)
    matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
    return cv2.warpAffine(image, matrix, (w, h))

def adjust_contrast(image, alpha, beta):
    return cv2.convertScaleAbs(image, alpha=alpha, beta=beta)

os.makedirs(OUT_DIR, exist_ok=True)

for class_name in os.listdir(RAW_DIR):
    input_dir = os.path.join(RAW_DIR, class_name)

    if not os.path.isdir(input_dir):
        continue

    output_dir = os.path.join(OUT_DIR, class_name)
    os.makedirs(output_dir, exist_ok=True)

    for file_name in os.listdir(input_dir):
        if not file_name.lower().endswith(".jpg"):
            continue

        img_path = os.path.join(input_dir, file_name)
        img = cv2.imread(img_path)

        if img is None:
            continue

        name = os.path.splitext(file_name)[0]

        cv2.imwrite(os.path.join(output_dir, name + "_orig.jpg"), img)
        cv2.imwrite(os.path.join(output_dir, name + "_rot15.jpg"), rotate_image(img, 15))
        cv2.imwrite(os.path.join(output_dir, name + "_rot_15.jpg"), rotate_image(img, -15))
        cv2.imwrite(os.path.join(output_dir, name + "_flip.jpg"), cv2.flip(img, 1))
        cv2.imwrite(os.path.join(output_dir, name + "_chigh.jpg"), adjust_contrast(img, 1.5, 20))
        cv2.imwrite(os.path.join(output_dir, name + "_clow.jpg"), adjust_contrast(img, 0.8, -20))

print("Image augmentation completed")
