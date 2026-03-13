import streamlit as st


def require_auth():
    """
    Authentification basique par mot de passe.
    Doit être appelée en tout premier dans chaque page.
    Le mot de passe est stocké dans st.secrets["APP_PASSWORD"].
    """

    def password_entered():
        if st.session_state["password"] == st.secrets["APP_PASSWORD"]:
            st.session_state["password_correct"] = True
            del st.session_state["password"]
        else:
            st.session_state["password_correct"] = False

    if st.session_state.get("password_correct", False):
        return  # Déjà authentifié, on continue

    # Affichage de la page de connexion
    st.set_page_config(
        page_title="Connexion",
        page_icon="🔐",
        layout="centered"
    )

    st.markdown("""
    <style>
    .login-box {
        background: white;
        padding: 40px;
        border-radius: 20px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.1);
        max-width: 400px;
        margin: 60px auto;
        text-align: center;
    }
    h1 { color: #1e3a5f; }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="login-box">', unsafe_allow_html=True)
    st.title("🔐 Accès sécurisé")
    st.markdown("Entrez le mot de passe pour accéder à l'application.")
    st.text_input("Mot de passe", type="password", on_change=password_entered, key="password")

    if "password_correct" in st.session_state:
        st.error("❌ Mot de passe incorrect. Réessayez.")

    st.markdown('</div>', unsafe_allow_html=True)
    st.stop()  # Bloque tout le reste de la page
