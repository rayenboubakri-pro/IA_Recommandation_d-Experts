import streamlit as st
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import MinMaxScaler

# Configuration
st.set_page_config(page_title="Moteur de Recherche Intelligent d'Experts", layout="wide")

# Style personnalisé avec Markdown
st.markdown("""
<style>
div[data-testid="stExpander"] details summary p {
    font-size: 1.5em !important;
    font-weight: bold !important;
}

/* Style pour les cartes pleine largeur */
.full-width-card {
    width: 100%;
    margin-bottom: 1.5rem;
    border: 1px solid rgba(49, 51, 63, 0.2);
    border-radius: 0.5rem;
    padding: 1.5rem;
    background-color: white;
}

/* Style pour les en-têtes de cartes */
.big-card-header {
    font-size: 1.6rem !important;
    padding: 1rem;
}

/* Amélioration de l'apparence des expanders */
.streamlit-expanderHeader {
    font-size: 1.4rem;
    font-weight: bold;
    background-color: #f0f2f6;
    padding: 1rem;
    border-radius: 0.5rem;
}

/* Agrandir la taille du texte dans les résultats */
.result-container h3 {
    font-size: 1.8rem !important;
}

.result-container h4 {
    font-size: 1.5rem !important;
}

.result-container .stMetric {
    font-size: 1.2rem;
}

/* Agrandir les éléments de la barre de recherche */
.search-section {
    margin-bottom: 2rem;
}

.search-section textarea {
    font-size: 1.2rem !important;
    padding: 1rem !important;
}
</style>
""", unsafe_allow_html=True)

# Chargement des données
@st.cache_data
def load_data():
    try:
        df = pd.read_excel("data.xlsx", engine='openpyxl')
        
        # Nettoyage des données
        text_cols = ['Nom complet', 'Spécialité', 'Grade académique', 'Institution / Université']
        for col in text_cols:
            df[col] = df[col].astype(str).str.strip()
            
        num_cols = ['Années d\'expérience', 'Nombre de publications', 'Nombre de projets de recherche']
        for col in num_cols:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
        
        # Création d'un champ de recherche complet
        df['Search_Text'] = (
            df['Nom complet'] + " " + 
            df['Spécialité'] + " " + 
            df['Grade académique'] + " " + 
            df['Institution / Université'] + " " + 
            df['Années d\'expérience'].astype(str) + " ans " +
            df['Nombre de publications'].astype(str) + " publications"
        )
        
        return df
    except Exception as e:
        st.error(f"Erreur de chargement: {str(e)}")
        return pd.DataFrame()

# Chargement du modèle
@st.cache_resource
def load_model():
    return SentenceTransformer('all-MiniLM-L6-v2')

# Fonction de recherche intelligente
def smart_search(df, query, model, top_n=10):
    # Embedding de la requête et des profils
    query_embedding = model.encode([query])
    profile_embeddings = model.encode(df['Search_Text'].tolist())
    
    # Calcul de similarité
    sim_scores = cosine_similarity(query_embedding, profile_embeddings)[0]
    df['Similarity_Score'] = sim_scores
    
    # Score d'expertise normalisé
    scaler = MinMaxScaler()
    expertise_features = df[['Années d\'expérience', 'Nombre de publications', 'Nombre de projets de recherche']].copy()
    expertise_features = expertise_features.fillna(0)
    
    if not expertise_features.empty:
        df['Expertise_Score'] = scaler.fit_transform(expertise_features).mean(axis=1)
    else:
        df['Expertise_Score'] = 0
    
    # Score combiné pondéré
    df['Combined_Score'] = 0.7 * df['Similarity_Score'] + 0.3 * df['Expertise_Score']
    
    # Tri et sélection
    results = df.sort_values('Combined_Score', ascending=False).head(top_n)
    
    # Conversion des scores en pourcentages
    results['Similarity_Percent'] = results['Similarity_Score'] * 100
    results['Expertise_Percent'] = results['Expertise_Score'] * 100
    results['Combined_Percent'] = results['Combined_Score'] * 100
    
    return results

# Fonction pour créer une barre de score visuelle
def create_score_bar(score, max_score=100):
    width = int(score / max_score * 100)
    return f"`{'█' * width}{'░' * (100 - width)}` {score:.1f}%"

# Affichage des résultats avec Streamlit natif
def display_results(results, query):
    if not results.empty:
        # En-tête de recherche
        st.success(f"🔍 **{len(results)} experts trouvés pour :** \"{query}\"")
        
        # Statistiques
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("📊 Meilleur score", f"{results['Combined_Percent'].max():.1f}%")
        with col2:
            st.metric("📈 Score moyen", f"{results['Combined_Percent'].mean():.1f}%")
        with col3:
            st.metric("👥 Experts trouvés", len(results))
        
        st.divider()
        
        # Conteneur pour les résultats
        results_container = st.container()
        
        with results_container:
            # Affichage des profils sur toute la largeur
            for i, (_, row) in enumerate(results.iterrows()):
                rank = i + 1
                
                # Créer une expander pour chaque expert
                with st.expander(f"🏆 #{rank} - {row['Nom complet']} - Score: {row['Combined_Percent']:.1f}%", expanded=(rank==1)):
                    
                    # Header
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.markdown(f"### {row['Nom complet']}")
                        st.markdown(f"**{row['Spécialité']}**")
                    with col2:
                        st.metric("Rang", f"#{rank}")
                        st.metric("Score total", f"{row['Combined_Percent']:.1f}%")
                    
                    # Informations détaillées
                    st.subheader("📋 Informations professionnelles")
                    
                    info_cols = st.columns(4)
                    with info_cols[0]:
                        st.info(f"**🎓 Grade**\n{row['Grade académique']}")
                    with info_cols[1]:
                        st.info(f"**🏛️ Institution**\n{row['Institution / Université']}")
                    with info_cols[2]:
                        st.info(f"**⏳ Expérience**\n{int(row['Années d\'expérience'])} ans")
                    with info_cols[3]:
                        st.info(f"**📧 Email**\n{row.get('Email professionnel', 'Non disponible')}")
                    
                    # Statistiques de recherche
                    st.subheader("📊 Métriques de recherche")
                    
                    stats_cols = st.columns(3)
                    with stats_cols[0]:
                        st.metric("Publications", int(row['Nombre de publications']))
                    with stats_cols[1]:
                        st.metric("Projets recherche", int(row['Nombre de projets de recherche']))
                    with stats_cols[2]:
                        st.metric("Années expérience", int(row['Années d\'expérience']))
                    
                    # Scores détaillés
                    st.subheader("🎯 Scores de matching")
                    
                    score_cols = st.columns(3)
                    with score_cols[0]:
                        st.progress(row['Combined_Score'], text=f"**Score total: {row['Combined_Percent']:.1f}%**")
                    with score_cols[1]:
                        st.progress(row['Similarity_Score'], text=f"**Similarité: {row['Similarity_Percent']:.1f}%**")
                    with score_cols[2]:
                        st.progress(row['Expertise_Score'], text=f"**Expertise: {row['Expertise_Percent']:.1f}%**")
                    
                    # Barres de score visuelles
                    st.markdown("**📊 Détail des scores:**")
                    st.markdown(f"- **Total**: {create_score_bar(row['Combined_Percent'])}")
                    st.markdown(f"- **Similarité**: {create_score_bar(row['Similarity_Percent'])}")
                    st.markdown(f"- **Expertise**: {create_score_bar(row['Expertise_Percent'])}")
                    
                    st.divider()

# Interface utilisateur
def main():
    st.title("🎯 Moteur de Recherche d'Experts Universitaires")
    
    # Section de recherche
    with st.container():
        st.markdown('<div class="search-section">', unsafe_allow_html=True)
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("""
            ### 🔍 Recherche avancée par intelligence artificielle
            
            Trouvez les experts les plus pertinents en décrivant simplement vos besoins.
            """)
            
            query = st.text_area(
                "**Décrivez le profil recherché :**",
                height=120,
                placeholder="Exemple : 'Professeur en informatique avec expérience en intelligence artificielle et publications récentes'"
            )
            
            col_a, col_b = st.columns([2, 1])
            with col_a:
                top_n = st.slider("Nombre de résultats à afficher", 5, 20, 10, help="Choisissez le nombre de résultats à afficher")
            with col_b:
                st.write("")  # Espacement
                st.write("")  # Espacement
                if st.button("🚀 Lancer la recherche", type="primary", use_container_width=True):
                    if query:
                        with st.spinner("🔎 Analyse sémantique en cours..."):
                            df = load_data()
                            model = load_model()
                            
                            if not df.empty:
                                results = smart_search(df, query, model, top_n)
                                # Stocker les résultats dans l'état de session
                                st.session_state.results = results
                                st.session_state.query = query
                            else:
                                st.error("❌ Erreur de chargement des données")
                    else:
                        st.warning("⚠️ Veuillez entrer une description de recherche")
        
        with col2:
            st.markdown("""
            ### 📊 Comment ça marche ?
            
            **1. 🔍 Analyse sémantique**
            - Compréhension naturelle de votre requête
            - Matching intelligent avec les profils
            
            **2. ⚖️ Scoring intelligent**
            - **70% Similarité** : Adéquation avec votre recherche
            - **30% Expertise** : Expérience et réalisations
            
            **3. 🎯 Classement**
            - Résultats triés par pertinence
            - Scores détaillés transparents
            """)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Section des résultats (toujours visible mais vide au début)
    st.markdown("---")
    st.markdown("## 📋 Résultats de la recherche")
    
    # Afficher les résultats s'ils existent dans l'état de session
    if hasattr(st.session_state, 'results') and not st.session_state.results.empty:
        display_results(st.session_state.results, st.session_state.query)
    else:
        st.info("💡 Entrez une description de recherche ci-dessus et cliquez sur 'Lancer la recherche' pour voir les résultats.")

if __name__ == "__main__":
    main()