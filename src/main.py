import streamlit as st
from chatbot.rag_engine import RAGEngine

# =========================
# KONFIGURASI HALAMAN
# =========================
st.set_page_config(
    page_title="Pregnancy Assistant Chatbot",
    page_icon="🤰",
    layout="centered"
)

# =========================
# CSS SEDERHANA (OPSIONAL)
# =========================
st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# =========================
# SIDEBAR
# =========================
with st.sidebar:
    st.header("🤰 Pregnancy Assistant Chatbot")
    st.write("""
    Asisten AI untuk membantu ibu hamil memahami:
    - Nutrisi selama kehamilan
    - Tanda bahaya kehamilan
    - Perawatan ibu hamil
    
    ⚠️ **Catatan:**  
    Aplikasi ini **bukan pengganti tenaga medis**.
    """)
    
    st.markdown("---")
    st.markdown("👩‍⚕️ Dibuat untuk keperluan akademik")

# =========================
# JUDUL UTAMA
# =========================
st.title("🤰 Pregnancy Assistant Chatbot")
st.caption("Tanyakan apa saja tentang nutrisi dan tanda bahaya kehamilan")

# =========================
# CONTOH PERTANYAAN
# =========================
with st.expander("💡 Contoh Pertanyaan"):
    st.markdown("""
    - Apa saja tanda bahaya pada kehamilan?
    - Makanan apa yang harus dihindari ibu hamil?
    - Berapa kebutuhan zat besi selama kehamilan?
    - Kapan ibu hamil harus segera ke dokter?
    """)

# =========================
# INISIALISASI CHAT
# =========================
if "messages" not in st.session_state:
    st.session_state.messages = []

# =========================
# LOAD RAG ENGINE
# =========================
@st.cache_resource
def load_rag():
    return RAGEngine(vector_store_path="data/processed")

rag_engine = load_rag()

# =========================
# TAMPILKAN CHAT HISTORY
# =========================
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# =========================
# INPUT CHAT
# =========================
prompt = st.chat_input("Tulis pertanyaan Anda di sini...")

if prompt:
    # Simpan pesan user
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Jawaban AI
    with st.chat_message("assistant"):
        with st.spinner("Sedang memproses jawaban..."):
            try:
                response = rag_engine.get_answer(prompt)
            except Exception as e:
                response = f"❌ Terjadi kesalahan: {e}"

            st.markdown(response)

    # Simpan jawaban AI
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })
