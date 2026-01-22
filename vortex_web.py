import streamlit as st
import pandas as pd

# Proje: Vortex Commercial Web Edition
# Versiyon: v4.0.0
# Özellik: Mobil uyumlu (iPhone/Android/PC), Web tabanlı, Satışa uygun arayüz.

# --- AYARLAR ---
st.set_page_config(page_title="Vortex v4.0.0", layout="centered")

# CSS ile Arka Planı ve Butonları Rulet Temasına Çevirelim
st.markdown("""
    <style>
    .stApp { background-color: #000000; }
    div.stButton > button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        font-weight: bold;
        color: white;
    }
    .win-text { color: #00ff00; font-weight: bold; font-size: 20px; }
    .loss-text { color: #ff4d4d; font-weight: bold; font-size: 20px; }
    </style>
    """, unsafe_allow_html=True)

# --- SİSTEM DEĞİŞKENLERİ ---
if 'history' not in st.session_state:
    st.session_state.history = []
    st.session_state.wins = 0
    st.session_state.losses = 0
    st.session_state.targets = []
    st.session_state.bet_numbers = []

cark = [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10, 
        5, 24, 16, 33, 1, 20, 14, 31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26]
red_numbers = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]

def komsu_yedi_bul(sayi):
    idx = cark.index(sayi)
    return [cark[(idx + i) % 37] for i in range(-3, 4)]

def oyna(gelen_sayi):
    durum = "---"
    if st.session_state.bet_numbers:
        if gelen_sayi in st.session_state.bet_numbers:
            st.session_state.wins += 1
            durum = "KAZANDI ✅"
        else:
            st.session_state.losses += 1
            durum = "KAYBETTİ ❌"
    
    # Geçmişi Güncelle
    st.session_state.history.insert(0, {"EL": len(st.session_state.history)+1, "SAYI": gelen_sayi, "SONUÇ": durum})
    
    # Yeni Hedefleri Hesapla
    idx = cark.index(gelen_sayi)
    raw_targets = [cark[idx % 37], cark[(idx+9)%37], cark[(idx+18)%37], cark[(idx+27)%37]]
    st.session_state.targets = sorted(raw_targets)
    
    yeni_tum = []
    for kol in raw_targets: yeni_tum.extend(komsu_yedi_bul(kol))
    st.session_state.bet_numbers = list(set(yeni_tum))

# --- ARAYÜZ ---
st.title("🎯 VORTEX v4.0.0")

# Üst Panel: Hedefler ve Sayaçlar
col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    target_str = "-".join(map(str, st.session_state.targets)) if st.session_state.targets else "---"
    st.subheader(f"HEDEFLER: {target_str}")
with col2:
    st.markdown(f"<p class='win-text'>W: {st.session_state.wins}</p>", unsafe_allow_html=True)
with col3:
    st.markdown(f"<p class='loss-text'>L: {st.session_state.losses}</p>", unsafe_allow_html=True)

# Başarı Yüzdesi
total = st.session_state.wins + st.session_state.losses
oran = (st.session_state.wins / total * 100) if total > 0 else 0
st.info(f"BAŞARI ORANI: %{oran:.1f}")

# Sayı Butonları (9'lu Blok Düzeni)
st.write("### SAYI GİRİŞİ")
# 0 Butonu
if st.button("0", key="btn0", help="Yeşil", type="primary"):
    oyna(0)
    st.rerun()

# 1-36 Butonları
for i in range(4):
    cols = st.columns(9)
    start = [1, 10, 19, 28][i]
    for j in range(9):
        num = start + j
        b_color = "red" if num in red_numbers else "black"
        # Streamlit'te doğrudan renk ataması kısıtlı olduğundan mantıksal butonlar
        if cols[j].button(str(num), key=f"btn{num}"):
            oyna(num)
            st.rerun()

st.divider()

# History Tablosu
if st.session_state.history:
    st.write("### OYUN GEÇMİŞİ")
    df = pd.DataFrame(st.session_state.history)
    st.table(df)

# Kontrol Butonları
c1, c2 = st.columns(2)
if c1.button("🔄 SIFIRLA"):
    st.session_state.history = []
    st.session_state.wins = 0
    st.session_state.losses = 0
    st.session_state.targets = []
    st.session_state.bet_numbers = []
    st.rerun()
