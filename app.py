from auth import require_auth
require_auth()  # ← DOIT être en tout premier

import streamlit as st

st.set_page_config(
    page_title="Application ML Multi-Pages",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.main { background-color: #f6f8fc; }
.block-container { padding-top: 2rem; padding-bottom: 2rem; }
h1, h2, h3 { color: #1e3a5f; }
.card {
    background-color: white;
    padding: 24px;
    border-radius: 16px;
    box-shadow: 0 4px 14px rgba(0,0,0,0.08);
    margin-bottom: 18px;
    min-height: 170px;
}
.small-text { color: #5b657a; font-size: 15px; }
</style>
""", unsafe_allow_html=True)

st.sidebar.title("📌 Navigation")
st.sidebar.success("Utilise le menu à gauche pour accéder aux pages.")

st.title("🤖 Application Machine Learning Multi-Pages")
st.markdown(
    '<div class="small-text">Application complète pour charger un dataset, entraîner un modèle et réaliser des prédictions.</div>',
    unsafe_allow_html=True
)

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
        <h3>📂 Data</h3>
        <p>Importe un fichier CSV, explore ses colonnes, visualise les statistiques et les distributions.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <h3>🧠 Training</h3>
        <p>Choisis la variable cible, entraîne un modèle de classification et évalue ses performances.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <h3>🔮 Prediction</h3>
        <p>Saisis de nouvelles valeurs d'entrée et obtiens une prédiction accompagnée des probabilités.</p>
    </div>
    """, unsafe_allow_html=True)

st.info("Commence par la page **Data** pour charger ton fichier CSV.")
