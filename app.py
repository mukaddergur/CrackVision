import streamlit as st
import pandas as pd
from fpdf import FPDF
import os
from datetime import datetime
from src.feature_extraction import extract_features
def create_pdf(features, score, status, recommendation):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="Beton Saglik Analiz Raporu", ln=True, align='C')
    pdf.set_font("Arial", size=10)
    pdf.cell(200, 10, txt=f"Rapor Tarihi: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True, align='R')
    pdf.ln(5)
    
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Risk Skoru: {score:.2f} / 100", ln=True)
    pdf.cell(200, 10, txt=f"Durum: {status}", ln=True)
    pdf.cell(200, 10, txt=f"Catlak Acisi: {features['crack_angle']:.2f} derece", ln=True)
    pdf.cell(200, 10, txt=f"Catlak Yogunlugu: {features['edge_density']:.4f}", ln=True)
    
    pdf.ln(5)
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(200, 10, txt="Muhendislik Tavsiyesi:", ln=True)
    pdf.set_font("Arial", size=12)
    
    clean_recommendation = recommendation.replace("ı", "i").replace("ş", "s").replace("ğ", "g").replace("ü", "u").replace("ç", "c").replace("ö", "o").replace("İ", "I").replace("Ş", "S").replace("Ğ", "G").replace("Ü", "U").replace("Ç", "C").replace("Ö", "O")
    pdf.multi_cell(0, 10, txt=clean_recommendation)
    
    pdf.output("beton_analiz_raporu.pdf")
    return "beton_analiz_raporu.pdf"

st.title(" Beton Catlak Analiz Sistemi")

uploaded_file = st.file_uploader("Bir beton resmi yukle...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    with open("temp.jpg", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    features = extract_features("temp.jpg")
    
    if features:
        st.image("temp.jpg", caption="Yüklenen Beton Görüntüsü", use_container_width=True)  
        raw_score = (features['edge_density'] * 50 + features['crack_area_ratio'] * 50) * 100
        score = min(raw_score, 100.0) 
        if score < 20:
            status, recommendation = "Dusuk Risk", "Yapisal bir sorun gorunmuyor. Rutin kontrollerle izlenmesi yeterlidir."
        elif score < 50:
            status, recommendation = "Orta Risk", "Yuzeyde catlaklar tespit edildi. Catlak genisligini manuel olcmeniz ve izleme yapmaniz onerilir."
        else:
            status, recommendation = "Yuksek Risk", "ACIL MUDAHALE GEREKLI. Beton butunlugu bozulmus olabilir. Uzman bir yapi muhendisi tarafindan incelenmelidir."

        st.write(f"###  Analiz: {status}")
        st.metric("Risk Skoru", f"{score:.2f} / 100")
        st.info(f"**Oneri:** {recommendation}")
           
        if st.button(" Raporu Indir"):
            pdf_file = create_pdf(features, score, status, recommendation)
            with open(pdf_file, "rb") as f:
                st.download_button(
                    label="Dosyayi Kaydet",
                    data=f,
                    file_name="beton_analiz_raporu.pdf",
                    mime="application/pdf"
                )