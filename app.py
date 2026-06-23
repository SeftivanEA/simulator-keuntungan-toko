import streamlit as st
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
import base64

def set_background(image_file):
    with open(image_file, "rb") as f:
        data = base64.b64encode(f.read()).decode()
    css = f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{data}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

set_background("background1.webp")

# Model & Baseline
X_train = np.array([[5,10],[10,20],[15,5],[20,25],[25,15]])
y_train = np.array([50, 80, 110, 90, 150])
model = LinearRegression().fit(X_train, y_train)
baseline_input = np.array([[10, 10]])
baseline_pred = model.predict(baseline_input)[0]

def run_simulation(new_iklan, new_diskon):
    intervention_input = np.array([[new_iklan, new_diskon]])
    prediction = model.predict(intervention_input)[0]
    delta_y = prediction - baseline_pred
    return prediction, delta_y

# UI
st.title("Simulator Kebijakan Keuntungan Toko")
st.write("Gunakan slider untuk menguji skenario 'What-If'.")

# Sidebar
st.sidebar.header("Tuas Kebijakan (Intervensi)")
iklan_slider  = st.sidebar.slider("Anggaran Iklan (Juta)", 0, 50, 10)
diskon_slider = st.sidebar.slider("Besaran Diskon (%)", 0, 50, 10)

hasil_pred, delta = run_simulation(iklan_slider, diskon_slider)

# Metric
col1, col2 = st.columns(2)
col1.metric("Prediksi Keuntungan", f"Rp {hasil_pred:.2f} Jt", f"{delta:.2f} Jt")
col2.write(f"Perubahan sebesar **{delta:.2f} Juta** dibanding baseline.")

# LAYOUT: Gambar | Chart | Gambar
col_kiri, col_chart, col_kanan = st.columns([1, 2, 1])

# Gambar Kiri: Iklan
with col_kiri:
    st.write("**Anggaran Iklan**")
    if iklan_slider > diskon_slider:
        st.image("iklan_dominan.webp", caption="Iklan Dominan", use_container_width=True)
    elif iklan_slider > 10:
        st.image("iklan_naik.webp", caption="Iklan Naik", use_container_width=True)
    elif iklan_slider < 10:
        st.image("iklan_turun.webp", caption="Iklan Turun", use_container_width=True)
    else:
        st.image("seimbang.webp", caption="Iklan Seimbang", use_container_width=True)

# Chart Tengah
with col_chart:
    data_plot = pd.DataFrame({
        'Skenario': ['Baseline', 'Intervensi'],
        'Keuntungan': [baseline_pred, hasil_pred]
    })
    st.bar_chart(data=data_plot, x='Skenario', y='Keuntungan')

# Gambar Kanan: Diskon
with col_kanan:
    st.write("**Besaran Diskon**")
    if diskon_slider > iklan_slider:
        st.image("diskon_dominan.webp", caption="Diskon Dominan", use_container_width=True)
    elif diskon_slider > 10:
        st.image("diskon_naik.webp", caption="Diskon Naik", use_container_width=True)
    elif diskon_slider < 10:
        st.image("diskon_turun.webp", caption="Diskon Turun", use_container_width=True)
    else:
        st.image("seimbang.webp", caption="Diskon Seimbang", use_container_width=True)
