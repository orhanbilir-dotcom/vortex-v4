import streamlit as st
import pandas as pd

# Proje: Vortex Mobile Pro Edition
# Versiyon: v4.1.0
# Yenilik: Tam mobil uyumlu (Full Responsive) ızgara sistemi ve büyük dokunmatik butonlar.

st.set_page_config(page_title="Vortex v4.1.0", layout="centered")

# --- MOBİL ÖZEL CSS ---
st.markdown("""
    <style>
    /* Arka plan karartma */
    .stApp { background-color: #000000; }
    
    /* Butonları devasa ve dokunmatik dostu yap */
    div.stButton > button {
        width: 100% !important;
        height: 60px !important;
        font-size: 20px !important;
        font-weight: bold !important;
        margin-bottom: 5px !important;
        border: 1px solid #333 !important;
    }
    
    /* Sayılar için özel renkler */
    .red-btn { background-color: #CC0000 !important; color: white !important; }
    .black-btn { background-color: #1A1A1A !important; color: white !important; }
    .green-btn { background-color: #008000 !important; color: white !important; }
    
    /* Tabloyu mobil uyumlu yap */
    .stDataFrame { width: 100% !important; }
    
    /* Başlıkları küçült/ortalama yap */
    h1, h2, h3 { text-align: center; color: #00ffff !important; font-size: 24px !important; }
    .stat-box { text-align: center; background: #111; padding: 10px; border-radius: 10px; border: 1px solid #00ffff; }
    </style>
    """, unsafe_allow_html=True)

# --- SİSTEM MANTIĞI ---
if 'history' not in st.session_state:
    st.session_state.history = []
    st.session_state.wins = 0
    st.session_state.losses = 0
    st.session_state.targets = []
    st.session_state.bet_numbers = []

cark = [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10, 
        5, 24, 16, 33, 1, 20, 14, 31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26]
red_nums = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]

def oyna(num):
    durum = "---"
    if st.session_state.bet_numbers:
        if num in st.session_state.bet_numbers:
            st.session_state.wins += 1
            durum = "KAZANDI ✅"
        else:
            st.session_state.losses += 1
            durum = "KAYBETTİ ❌"
    
    st.session_state.history.insert(0, {"SAYI": num, "DURUM": durum})
    
    idx = cark.index(num)
    raw = [cark[idx % 37], cark[(idx+9)%37], cark[(idx+18)%37], cark[(idx+27)%37]]
    st.session_state.targets = sorted(raw)
    
    yeni_bet = []
    for k in raw:
        c_idx = cark.index(k)
        yeni_bet.extend([cark[(c_idx + i) % 37] for i in range(-3, 4)])
    st.session_state.bet_numbers = list(set(yeni_bet))

# --- MOBİL ARAYÜZ ---
st.title("🎯 VORTEX PRO v4.1.0")

# İstatistikler (Yan Yana)
col_a, col_b = st.columns(2)
with col_a:
    st.markdown(f"<div class='stat-box'><b>WINS</b><br><span style='color:#00ff00; font-size:25px;'>{st.session_state.wins}</span></div>", unsafe_allow_html=True)
with col_b:
    st.markdown(f"<div class='stat-box'><b>LOSSES</b><br><span style='color:#ff4d4d; font-size:25px;'>{st.session_state.losses}</span></div>", unsafe_allow_html=True)

# Hedef Sayılar (Büyük ve Net)
target_display = "-".join(map(str, st.session_state.targets)) if st.session_state.targets else "BEKLENİYOR"
st.warning(f"🎯 SIRALI HEDEFLER: {target_display}")

# --- RULET PAD (3'lü KOLON - TAM MOBİL UYUMLU) ---
st.write("### SAYI GİRİŞİ")
if st.button("0", key="b0", type="primary"): 
    oyna(0)
    st.rerun()

# Sayıları 3'lü kolonlar halinde diz (Telefon ekranı için en ideali)
for i in range(1, 37, 3):
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button(str(i), key=f"b{i}"): oyna(i); st.rerun()
    with c2:
        if st.button(str(i+1), key=f"b{i+1}"): oyna(i+1); st.rerun()
    with c3:
        if st.button(str(i+2), key=f"b{i+2}"): oyna(i+2); st.rerun()

st.divider()

# Geçmiş ve Sıfırlama
if st.session_state.history:
    st.write("### SON 5 OYUN")
    st.table(pd.DataFrame(st.session_state.history).head(5))

if st.button("🔄 SİSTEMİ SIFIRLA"):
    for key in st.session_state.keys(): del st.session_state[key]
    st.rerun()
