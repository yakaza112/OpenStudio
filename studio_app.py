"""Private OpenStudio browser UI. Run with streamlit on a private Codespaces port."""
import os
import uuid
from pathlib import Path
import streamlit as st
from openstudio.production import produce
from openstudio.song_pair import export_pair

st.set_page_config(page_title="OpenStudio", layout="centered")
st.title("OpenStudio")
st.caption("Tek şarkı, aynı altyapıdan iki çıktı.")
root = Path("output/studio")
root.mkdir(parents=True, exist_ok=True)
ready = all(os.getenv(k) for k in ("OPENAI_API_KEY", "OPENSTUDIO_LLM_MODEL", "ACESTEP_URL"))
mode = st.radio("İşlem", ["Şarkı üret", "Hazır ses kanallarını miksle"])
if mode == "Şarkı üret":
    st.caption("Üretim motoru: ACE-Step. Şarkı söyleyen sesin kişisel modele dönüşümü henüz bağlı değil.")
    if not ready:
        st.warning("Yapay zekâ ve ACE-Step sunucu bağlantıları henüz ayarlanmamış.")
    with st.form("produce"):
        brief = st.text_area("Nasıl bir şarkı istiyorsun?", max_chars=4000)
        duration = st.slider("Hedef süre (saniye)", 30, 240, 120)
        lang = st.selectbox("Dil", ["tr", "en", "de"])
        submit = st.form_submit_button("Üret", disabled=not ready)
    if submit and brief.strip():
        progress = st.empty()
        folder = root / uuid.uuid4().hex
        try:
            with st.spinner("Üretim sürüyor"):
                produce(brief, folder, duration, lang, lambda status: progress.text(status))
            st.session_state["last_output"] = str(folder / "exports")
        except Exception:
            st.error("Üretim başarısız. Sunucu bağlantısını veya üretim kaydını kontrol et.")
else:
    with st.form("mix"):
        backing = st.file_uploader("Enstrümantal kanal", type=["wav", "mp3", "flac"], key="backing")
        vocal = st.file_uploader("Aynı zaman çizgisindeki vokal", type=["wav", "mp3", "flac"], key="vocal")
        gain = st.slider("Vokal seviyesi (dB)", -12, 12, 0)
        submit = st.form_submit_button("İki versiyonu hazırla")
    if submit and backing and vocal:
        folder = root / uuid.uuid4().hex
        folder.mkdir()
        try:
            for upload, name in ((backing, "backing"), (vocal, "vocal")):
                path = folder / (name + Path(upload.name).suffix.lower())
                path.write_bytes(upload.getbuffer())
            with st.spinner("Ses dosyaları hazırlanıyor"):
                export_pair(folder / ("backing" + Path(backing.name).suffix.lower()),
                            folder / ("vocal" + Path(vocal.name).suffix.lower()),
                            folder / "exports", gain)
            st.session_state["last_output"] = str(folder / "exports")
        except Exception:
            st.error("İşlem başarısız. Kanalların süre ve hizasını kontrol et.")
if st.session_state.get("last_output"):
    folder = Path(st.session_state["last_output"])
    st.subheader("Çıktılar")
    for name, label in (("vocal_mix", "Vokalli"), ("instrumental", "Vokalsiz")):
        mp3, wav = folder / (name + ".mp3"), folder / (name + ".wav")
        if mp3.is_file() and wav.is_file():
            st.markdown("**" + label + "**")
            st.audio(mp3.read_bytes(), format="audio/mp3")
            st.download_button(label + " MP3", mp3.read_bytes(), mp3.name, "audio/mpeg")
            st.download_button(label + " WAV", wav.read_bytes(), wav.name, "audio/wav")
    st.caption("Yayın öncesi dinleme ve lisans kontrolü gerekir.")
