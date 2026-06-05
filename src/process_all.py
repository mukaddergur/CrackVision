import sys
import os
import pandas as pd
from tqdm import tqdm
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from feature_extraction import extract_features
base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(base_path, "data")
folders = ["Positive", "Negative"]

all_data = []

print("İşlem başlatılıyor...")

for folder in folders:
    folder_path = os.path.join(data_path, folder)
    label = 1 if folder == "Positive" else 0
    
    if not os.path.exists(folder_path):
        print(f"Hata: {folder_path} klasörü bulunamadı!")
        continue

    print(f"{folder} klasörü işleniyor...")
    for img_name in tqdm(os.listdir(folder_path)):
        if img_name.lower().endswith(('.jpg', '.jpeg', '.png')):
            img_path = os.path.join(folder_path, img_name)
            features = extract_features(img_path)
            
            if features:
                features["label"] = label
                features["image_name"] = img_name
                all_data.append(features)
df = pd.DataFrame(all_data)
df.to_csv(os.path.join(base_path, "crack_features.csv"), index=False)

print(f"\nİşlem başarıyla tamamlandı! {len(df)} adet resim işlendi.")
print("Veriler 'crack_features.csv' olarak kaydedildi.")