import streamlit as st
import pickle
import pandas as pd
import numpy as np

# --- 1. FONKSİYON (Hata almamak için en üstte) ---
def feature_engineering_steps(df):
    df = df.copy()
    df['total_pixels'] = df['px_height'] * df['px_width']
    df['sc_area'] = df['sc_h'] * df['sc_w']
    df['total_camera'] = df['fc'] + df['pc']
    df['battery_per_wt'] = df['battery_power'] / df['mobile_wt']
    return df.replace([np.inf, -np.inf], 0).fillna(0)

# 2. Yükleme
pipeline = pickle.load(open('mobil_fiyat_pipeline.pkl', 'rb'))

st.title("📱 Mobil Özellik Analizi")

# 3. Girişler (Özellik olarak Kamera dahil)
c1, c2 = st.columns(2)
ram = c1.slider("RAM (MB)", 256, 4000, 2000)
bat = c1.slider("Batarya (mAh)", 500, 2000, 1000)
pc = c1.slider("Arka Kamera (MP)", 0, 20, 10) # Primary Camera

mem = c2.slider("Hafıza (GB)", 2, 64, 32)
cores = c2.selectbox("İşlemci Çekirdek", [1, 2, 4, 8])
fc = c2.slider("Ön Kamera (MP)", 0, 20, 5)   # Front Camera

if st.button("SEGMENTİ TAHMİN ET"):
    # Tüm 20 sütun (Kamera değerleri fc ve pc olarak eklendi)
    row = [bat, 0, 1.5, 0, fc, 0, mem, 0.5, 150, cores, pc, 500, 500, ram, 15, 8, 12, 0, 0, 0]
    cols = ['battery_power', 'blue', 'clock_speed', 'dual_sim', 'fc', 'four_g', 'int_memory', 
            'm_dep', 'mobile_wt', 'n_cores', 'pc', 'px_height', 'px_width', 'ram', 
            'sc_h', 'sc_w', 'talk_time', 'three_g', 'touch_screen', 'wifi']
    
    df = pd.DataFrame([row], columns=cols)
    res = pipeline.predict(df)[0]
    
    segment = {0: "Ekonomik", 1: "Orta-Düşük", 2: "Orta-Yüksek", 3: "Premium"}
    st.success(f"Bu cihaz **{segment[res]}** segmentine aittir.")