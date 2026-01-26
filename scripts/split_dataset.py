import os
import random
import shutil

# Duong dan toi thu muc data
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dataset_dir = os.path.join(base_dir, "data")

images_dir = os.path.join(dataset_dir, "images")
labels_dir = os.path.join(dataset_dir, "labels")

# Tao thu muc train / val / test
for split in ["train", "val", "test"]:
    os.makedirs(os.path.join(images_dir, split), exist_ok=True)
    os.makedirs(os.path.join(labels_dir, split), exist_ok=True)

# Lay danh sach anh
image_files = [f for f in os.listdir(images_dir) if f.endswith(".jpg")]
random.shuffle(image_files)

# Ti le chia
train_ratio = 0.7
val_ratio = 0.2

train_end = int(len(image_files) * train_ratio)
val_end = int(len(image_files) * (train_ratio + val_ratio))

train_files = image_files[:train_end]
val_files = image_files[train_end:val_end]
test_files = image_files[val_end:]

def move_files(file_list, split):
    for img_file in file_list:
        label_file = img_file.replace(".jpg", ".txt")

        shutil.move(
            os.path.join(images_dir, img_file),
            os.path.join(images_dir, split, img_file)
        )

        shutil.move(
            os.path.join(labels_dir, label_file),
            os.path.join(labels_dir, split, label_file)
        )

move_files(train_files, "train")
move_files(val_files, "val")
move_files(test_files, "test")

print("Da chia dataset xong!")
print(f"Train: {len(train_files)}")
print(f"Val:   {len(val_files)}")
print(f"Test:  {len(test_files)}")
