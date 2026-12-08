import streamlit as st
from PIL import Image
import os
import base64
import time
import importlib

# --- Configuration générale ---
st.set_page_config(
    page_title="Innolink", 
    page_icon="🌐", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Fonction pour l'arrière-plan ---
def set_background(image_file):
    with open(image_file, "rb") as f:
        img_data = f.read()
    b64_encoded = base64.b64encode(img_data).decode()
    style = f"""
        <style>
        .stApp {{
            background-image: url(data:image/jpg;base64,{b64_encoded});
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        </style>
    """
    st.markdown(style, unsafe_allow_html=True)

# --- Appliquer l'arrière-plan ---
background_path = "back.jpg"
if os.path.exists(background_path):
    set_background(background_path)
else:
    st.warning("Image de fond non trouvée")

# --- CSS Personnalisé ---
st.markdown("""
    <style>
    /* Style du header */
    header[data-testid="stHeader"] {
        background-color: rgba(0, 31, 63, 0.9);
        color: white;
        padding: 1rem;
    }
    
    /* Style de la sidebar */
    [data-testid="stSidebar"] {
        background-color: #001f3f;
        opacity: 0.9;
        padding: 1rem;
    }
    
    /* Style du footer */
    footer[data-testid="stFooter"] {
        background-color: rgba(0, 31, 63, 0.9);
        color: white;
        padding: 1rem;
    }
    
    /* Style des boutons de navigation modernes */
    .nav-button {
        display: flex;
        align-items: center;
        padding: 0.75rem 1rem;
        margin: 0.5rem 0;
        border-radius: 8px;
        background-color: rgba(255, 255, 255, 0.1);
        color: white;
        cursor: pointer;
        transition: all 0.3s ease;
        border: none;
        width: 100%;
        text-align: left;
        font-size: 0.95rem;
    }
    .nav-button:hover {
        background-color: #007BFF;
        transform: translateX(5px);
        box-shadow: 0 4px 8px rgba(0, 123, 255, 0.2);
    }
    .nav-button.active {
        background-color: #007BFF;
        font-weight: 600;
        box-shadow: 0 4px 12px rgba(0, 123, 255, 0.3);
    }
    .nav-icon {
        margin-right: 10px;
        font-size: 1.1rem;
    }
    
    /* Style du contenu principal */
    .main .block-container {
        background-color: rgba(255, 255, 255, 0.9);
        padding: 2rem;
        border-radius: 10px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        margin-bottom: 2rem;
    }
    
    /* Animation IA */
    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
        100% { transform: translateY(0px); }
    }
    .ai-animation {
        animation: float 3s ease-in-out infinite;
        text-align: center;
        font-size: 1.2rem;
        color: #007BFF;
        margin: 20px 0;
    }
    .ai-icon {
        font-size: 2rem;
        margin-bottom: 10px;
    }
    
    /* Style pour les cartes de navigation */
    .nav-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 10px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .nav-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.15);
    }
    .nav-card h3 {
        color: #001f3f;
        margin-top: 0;
    }
    .nav-card p {
        color: #555;
    }
    
    /* Conserver le menu principal visible */
    #MainMenu {visibility: visible;}
    .st-emotion-cache-1wbqy5l {
        color: white !important;
    }
    </style>
""", unsafe_allow_html=True)

# --- Header personnalisé ---
st.markdown("""
    <header style='text-align: center;'>
        <h1 style='color: white;'>Innolink Platform</h1>
    </header>
""", unsafe_allow_html=True)

# --- Initialisation de l'état de session ---
if "selected_menu" not in st.session_state:
    st.session_state.selected_menu = "home"

# --- Sidebar avec Logo et Navigation ---
with st.sidebar:
    # Logo centré
    logo_path = "innolink.png"
    if os.path.exists(logo_path):
        logo = Image.open(logo_path)
        st.image(logo, use_container_width=True)
    else:
        st.warning("Logo non trouvé")
    
    # Titre de la sidebar
    st.markdown("## Menu Principal")
    
    # Navigation avec boutons modernes
    menu_options = {
        "🏠 Accueil": "home",
        "📊 Dashboard": "dashboard", 
        "📈 Statistiques": "stats",
        "🤖 Recommandation": "recommend",
        "👁️ Classification": "classify",
        "⚙️ Paramètres": "settings",
        "📂 Extraction": "extraction"
    }
    
    # Création des boutons de navigation
    for label, key in menu_options.items():
        if st.button(label, key=key, use_container_width=True):
            st.session_state.selected_menu = key
            st.rerun()

# --- Fonction pour charger un module ---
def load_module(module_name, file_path, function_name="main"):
    try:
        # Vérifier si le fichier existe
        if os.path.exists(file_path):
            # Réinitialiser le module pour permettre le rechargement
            if module_name in globals():
                del globals()[module_name]
            if module_name in st.session_state:
                del st.session_state[module_name]
            
            # Réimporter le module
            spec = importlib.util.spec_from_file_location(module_name, file_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            # Exécuter la fonction principale
            if hasattr(module, function_name):
                getattr(module, function_name)()
            else:
                st.error(f"La fonction '{function_name}' n'existe pas dans {file_path}")
        else:
            st.error(f"⚠️ Le fichier '{file_path}' est introuvable.")
    except Exception as e:
        st.error(f"⚠️ Erreur lors du chargement de {module_name}: {str(e)}")

# --- Contenu principal ---
selected = st.session_state.selected_menu

if selected == "home":
    st.title("🌐 Bienvenue sur la plateforme Innolink")
    st.write("""
    Cette plateforme vous permet d'accéder à différents outils et fonctionnalités pour analyser,
    visualiser et recommander des données.
    """)
    
    # Animation IA
    st.markdown("""
    <div class="ai-animation">
        <div class="ai-icon">⚡</div>
        <div>L'intelligence artificielle au service de votre innovation</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Cartes de navigation
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📊 Dashboard", use_container_width=True):
            st.session_state.selected_menu = "dashboard"
            st.rerun()
        
        if st.button("📈 Statistiques", use_container_width=True):
            st.session_state.selected_menu = "stats"
            st.rerun()
        
    with col2:
        if st.button("🤖 Recommandation", use_container_width=True):
            st.session_state.selected_menu = "recommend"
            st.rerun()
        
        if st.button("📂 Extraction", use_container_width=True):
            st.session_state.selected_menu = "extraction"
            st.rerun()
    
    # Effet de texte animé
    ai_message = st.empty()
    messages = [
        "Analyse des données en temps réel...",
        "Optimisation des modèles IA...",
        "Préparation des recommandations...",
        "Système prêt à l'emploi!"
    ]
    
    for message in messages:
        ai_message.info(f"🔍 {message}")
        time.sleep(1.5)

elif selected == "dashboard":
    try:
        # Vérifier si le fichier existe
        dashboard_path = "pages/Dashboard.py"
        if os.path.exists(dashboard_path):
            # Réinitialiser le module pour permettre le rechargement
            if "Dashboard" in globals():
                del globals()["Dashboard"]
            import importlib.util
            spec = importlib.util.spec_from_file_location("Dashboard", dashboard_path)
            dashboard_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(dashboard_module)
            dashboard_module.app()
        else:
            st.error("⚠️ Le fichier 'pages/Dashboard.py' est introuvable.")
    except Exception as e:
        st.error(f"⚠️ Erreur lors du chargement du Dashboard: {str(e)}")

elif selected == "stats":
    load_module("stats", "pages/stats.py", "main")

elif selected == "recommend":
    load_module("recommendation", "pages/recommandation.py", "main")

elif selected == "classify":
    load_module("classification", "pages/classification.py", "main")

elif selected == "settings":
    load_module("parameters", "pages/parametres.py", "show_page")

elif selected == "extraction":
    load_module("extract_data", "pages/extract_data.py", "main")

# --- Footer personnalisé ---
st.markdown("""
    <footer style='text-align: center; padding: 1rem;'>
        <p>© 2025 Innolink - Tous droits réservés</p>
        <p>Contact: contact@innolink.com | Version 1.0.0</p>
    </footer>
""", unsafe_allow_html=True)