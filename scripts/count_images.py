import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data", "raw", "vn_signs")

def count_images(data_dir):
    print("Thong ke so anh moi lop:\n")
    total = 0

    for cls in sorted(os.listdir(data_dir)):
        cls_path = os.path.join(data_dir, cls)
        if not os.path.isdir(cls_path):
            continue

        images = [f for f in os.listdir(cls_path)
                  if f.lower().endswith((".jpg", ".png", ".jpeg"))]

        print(f"{cls}: {len(images)} anh")
        total += len(images)

    print("\nTong so anh:", total)

if __name__ == "__main__":
    count_images(DATA_DIR)
