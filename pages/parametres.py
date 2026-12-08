import pandas as pd
import streamlit as st

def init_session_state():
    """Initialise les paramètres dans session_state"""
    if 'params' not in st.session_state:
        st.session_state.params = {
            'weights': {
                'domain': 0.5,
                'pubs': 0.2,
                'projects': 0.15,
                'experience': 0.1,
                'grade': 0.05
            },
            'filters': {
                'min_pubs': 0,
                'min_projects': 0,
                'min_experience': 0
            },
            'display': {
                'results_per_page': 5,
                'export_limit': 50
            }
        }

def show_page():
    """Affiche la page des paramètres"""
    st.title("⚙️ Paramètres de l'Application")
    init_session_state()

    with st.expander("🔧 Pondérations des critères", expanded=True):
        st.markdown("Définissez l'importance relative de chaque critère dans le calcul du score")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.session_state.params['weights']['domain'] = st.slider(
                "Domaine de recherche",
                min_value=0.0,
                max_value=1.0,
                value=st.session_state.params['weights']['domain'],
                step=0.05,
                help="Poids accordé à la correspondance du domaine de recherche"
            )
            
            st.session_state.params['weights']['pubs'] = st.slider(
                "Publications scientifiques",
                min_value=0.0,
                max_value=1.0,
                value=st.session_state.params['weights']['pubs'],
                step=0.05
            )
            
        with col2:
            st.session_state.params['weights']['projects'] = st.slider(
                "Projets de recherche",
                min_value=0.0,
                max_value=1.0,
                value=st.session_state.params['weights']['projects'],
                step=0.05
            )
            
            st.session_state.params['weights']['experience'] = st.slider(
                "Expérience académique",
                min_value=0.0,
                max_value=1.0,
                value=st.session_state.params['weights']['experience'],
                step=0.05
            )
    
    with st.expander("🔍 Filtres par défaut"):
        st.markdown("Définissez les seuils minimums pour les résultats")
        
        st.session_state.params['filters']['min_pubs'] = st.number_input(
            "Nombre minimum de publications",
            min_value=0,
            value=st.session_state.params['filters']['min_pubs']
        )
        
        st.session_state.params['filters']['min_projects'] = st.number_input(
            "Nombre minimum de projets",
            min_value=0,
            value=st.session_state.params['filters']['min_projects']
        )
        
        st.session_state.params['filters']['min_experience'] = st.number_input(
            "Années minimum d'expérience",
            min_value=0,
            value=st.session_state.params['filters']['min_experience']
        )
    
    with st.expander("📊 Préférences d'affichage"):
        st.session_state.params['display']['results_per_page'] = st.number_input(
            "Résultats par page",
            min_value=1,
            max_value=20,
            value=st.session_state.params['display']['results_per_page']
        )
        
        st.session_state.params['display']['export_limit'] = st.number_input(
            "Nombre maximum de résultats à exporter",
            min_value=1,
            value=st.session_state.params['display']['export_limit']
        )
    
    # Boutons d'action
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("💾 Sauvegarder"):
            st.success("Paramètres sauvegardés avec succès!")
    
    with col2:
        if st.button("🔄 Réinitialiser aux valeurs par défaut"):
            init_session_state()
            st.experimental_rerun()
    
    with col3:
        st.download_button(
            label="📤 Exporter les paramètres",
            data=pd.DataFrame(st.session_state.params).to_csv().encode('utf-8'),
            file_name="recherche_profils_params.csv",
            mime="text/csv"
        )

def main():
    """Fonction principale pour exécution depuis l'application principale"""
    show_page()

if __name__ == "__main__":
    st.set_page_config(page_title="Paramètres", page_icon="⚙️", layout="wide")
    show_page()