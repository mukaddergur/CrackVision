import cv2
import numpy as np
import os

def calculate_crack_angle(edges):
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=50, minLineLength=50, maxLineGap=10)
    
    if lines is not None:
        angles = []
        for line in lines:
            x1, y1, x2, y2 = line[0]
            angle = np.degrees(np.arctan2(y2 - y1, x2 - x1))
            angles.append(angle)
        return float(np.mean(angles))
    return 0.0

def extract_features(image_path):
    img = cv2.imread(str(image_path))
    if img is None: 
        return None
    img = cv2.resize(img, (227, 227))
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blur, 50, 150)
    edge_density = np.sum(edges > 0) / edges.size
    crack_angle = calculate_crack_angle(edges)
    
    _, thresh = cv2.threshold(blur, 100, 255, cv2.THRESH_BINARY_INV)
    kernel = np.ones((3,3), np.uint8)
    mask = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)
    
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    total_contour_area = sum([cv2.contourArea(c) for c in contours])
    crack_area_ratio = total_contour_area / (227 * 227)
    
    return {
        "edge_density": float(edge_density),
        "crack_area_ratio": float(crack_area_ratio),
        "crack_angle": crack_angle,  
        "contour_count": int(len(contours)),
        "mean": float(np.mean(gray)),
        "std": float(np.std(gray))
    }

if __name__ == "__main__":
    test_img = r"C:\Users\MUKADDER\Desktop\CrackVision\data\Positive\00001.jpg"
    print("Test ediliyor...")
    res = extract_features(test_img)
    if res:
        print("İşlem Başarılı, Sonuçlar:", res)
    else:
        print("Resim bulunamadı! Lütfen yolu kontrol et.")