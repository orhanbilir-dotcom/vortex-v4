import streamlit as st
import pandas as pd

# Proje: Vortex True Color Edition
# Versiyon: v4.3.0
# Yenilik: Rulet standart renkleri (Kırmızı/Siyah/Yeşil) ve optimize edilmiş oval butonlar.

st.set_page_config(page_title="Vortex v4.3.0", layout="centered")

# --- GELİŞMİŞ RENK VE TASARIM CSS ---
st.markdown("""
    <style>
    .stApp { background-color: #000000; }
    
    /* Genel Buton Yapısı */
    div.stButton > button {
        width: 100% !important;
        height: 55px !important;
        font-size: 22px !important;
        font-weight: bold !important;
        border-radius: 20px !important;
        margin: 1px 0px !important;
        border: none !important;
        color: white !important;
    }

    /* Renk Tanımlamaları */
    /* Yeşil (0) */
    .stButton > button[kind="primary"] {
        background-color: #2E7D32 !important;
    }
    
    /* İstatistik ve Hedef Kutuları */
    .stat-box { 
        text-align: center; 
        background: #1a1a1a; 
        padding: 8px; 
        border-radius: 15px; 
        border: 1px solid #00ffff;
        margin-bottom: 5px;
    }
    .target-text { color: #00ffff; font-size: 20px; text-align: center; font-weight: bold; margin-bottom: 10px; }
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

# Rulet Standart Kırmızı Sayılar
red_numbers = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]

def oyna(num):
    durum = "---"
    if st.session_state.bet_numbers:
        if num in st.session_state.bet_numbers:
            st.session_state.wins += 1
            durum = "KAZANDI ✅"
        else:
            st.session_state.losses += 1
            durum = "KAYBETTİ ❌"
    
    st.session_state.history.insert(0, {"SAYI": num, "SONUÇ": durum})
    
    idx = cark.index(num)
    raw = [cark[idx % 37], cark[(idx+9)%37], cark[(idx+18)%37], cark[(idx+27)%37]]
    st.session_state.targets = sorted(raw)
    
    yeni_bet = []
    for k in raw:
        c_idx = cark.index(k)
        yeni_bet.extend([cark[(c_idx + i) % 37] for i in range(-3, 4)])
    st.session_state.bet_numbers = list(set(yeni_bet))

# --- ARAYÜZ ---
st.title("🎯 VORTEX v4.3.0")

# İstatistikler
c1, c2 = st.columns(2)
with c1: st.markdown(f"<div class='stat-box'>W: <span style='color:#00ff00;'>{st.session_state.wins}</span></div>", unsafe_allow_html=True)
with c2: st.markdown(f"<div class='stat-box'>L: <span style='color:#ff4d4d;'>{st.session_state.losses}</span></div>", unsafe_allow_html=True)

# Hedefler
target_str = "-".join(map(str, st.session_state.targets)) if st.session_state.targets else "BEKLENİYOR"
st.markdown(f"<p class='target-text'>🎯 HEDEFLER: {target_str}</p>", unsafe_allow_html=True)

# --- RULET PAD ---
# 0 Butonu (Yeşil)
col_zero = st.columns([1, 2, 1])
if col_zero[1].button("0", key="b0", type="primary"): 
    oyna(0)
    st.rerun()

# 1-36 Sayıları (Kırmızı ve Siyah)
for i in range(1, 37, 3):
    cols = st.columns(3)
    for j in range(3):
        num = i + j
        if num <= 36:
            # Renk belirleme
            is_red = num in red_numbers
            btn_label = f"{num}"
            
            # CSS yardımıyla renk ataması
            if is_red:
                if cols[j].button(btn_label, key=f"b{num}", help="Red"):
                    oyna(num)
                    st.rerun()
                st.markdown(f"<style>#root div[data-testid='stVerticalBlock'] div[data-testid='column']:nth-child({(j%3)+1}) button[key='b{num}'] {{ background-color: #D32F2F !important; }}</style>", unsafe_allow_html=True)
            else:
                if cols[j].button(btn_label, key=f"b{num}", help="Black"):
                    oyna(num)
                    st.rerun()
                st.markdown(f"<style>#root div[data-testid='stVerticalBlock'] div[data-testid='column']:nth-child({(j%3)+1}) button[key='b{num}'] {{ background-color: #1A1A1A !important; }}</style>", unsafe_allow_html=True)

st.divider()

# Geçmiş (Son 5 Oyun)
if st.session_state.history:
    st.table(pd.DataFrame(st.session_state.history).head(5))

# Kontrol
if st.button("🔄 SIFIRLA"):
    for key in st.session_state.keys(): del st.session_state[key]
    st.rerun()
