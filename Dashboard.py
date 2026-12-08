"""
Dashboard.py - Moteur de recherche de profils chercheurs avec Streamlit

Fonction principale: app()
Usage: 
- Dans un terminal: streamlit run Dashboard.py
- Depuis un autre script: from Dashboard import app
"""

import streamlit as st
import pandas as pd
import difflib
import io
from typing import Dict

def app():
    """Fonction principale de l'application Dashboard"""
    st.set_page_config(page_title="Moteur de recherche profils", layout="wide")

    # --------- Configuration ---------
    COLUMN_MAP = {
        'nom': ['Nom complet', 'noms', 'name'],
        'specialite': ['Spécialité', 'Spécialite', 'Spécialty', 'compétences détectées', 'compétences detectees', 'compétences'],
        'grade': ['Grade académique', 'grade', 'titre'],
        'institution': ['Institution / Université', 'organisations', 'organisation'],
        'publications': ['Nombre de publications', 'publications', 'Publications'],
        'projets': ['Nombre de projets de recherche', 'projets', 'Projets'],
        'experience': ["Années d'expérience", 'Années d\'expérience (ans)', 'extraits expérience', 'experience']
    }

    # --------- Helpers ---------
    def find_column(df: pd.DataFrame, possible_names: list):
        for name in possible_names:
            if name in df.columns:
                return name
        return None

    def map_columns(df: pd.DataFrame) -> pd.DataFrame:
        mapped = pd.DataFrame()
        mapped['Nom complet'] = df[find_column(df, COLUMN_MAP['nom'])] if find_column(df, COLUMN_MAP['nom']) else df.index.astype(str)
        mapped['Spécialité'] = df[find_column(df, COLUMN_MAP['specialite'])] if find_column(df, COLUMN_MAP['specialite']) else ''
        mapped['Grade académique'] = df[find_column(df, COLUMN_MAP['grade'])] if find_column(df, COLUMN_MAP['grade']) else ''
        mapped['Institution / Université'] = df[find_column(df, COLUMN_MAP['institution'])] if find_column(df, COLUMN_MAP['institution']) else ''
        mapped['Nombre de publications'] = df[find_column(df, COLUMN_MAP['publications'])] if find_column(df, COLUMN_MAP['publications']) else 0
        mapped['Nombre de projets de recherche'] = df[find_column(df, COLUMN_MAP['projets'])] if find_column(df, COLUMN_MAP['projets']) else 0
        mapped['Années d\'expérience'] = df[find_column(df, COLUMN_MAP['experience'])] if find_column(df, COLUMN_MAP['experience']) else 0
        
        mapped['Spécialité'] = mapped['Spécialité'].fillna('').astype(str)
        for c in ['Nombre de publications','Nombre de projets de recherche','Années d\'expérience']:
            mapped[c] = pd.to_numeric(mapped[c], errors='coerce').fillna(0).astype(int)
        mapped['Grade académique'] = mapped['Grade académique'].fillna('').astype(str)
        return mapped

    def normaliser_minmax(series: pd.Series) -> pd.Series:
        if series.max() == series.min():
            return pd.Series([0.0]*len(series), index=series.index)
        return (series - series.min()) / (series.max() - series.min())

    def domain_similarity(req: str, spec: str) -> float:
        if not isinstance(spec, str):
            return 0.0
        r = req.lower().strip()
        s = spec.lower().strip()
        if r == '' or s == '':
            return 0.0
        if r in s or s in r:
            return 1.0
        return difflib.SequenceMatcher(None, r, s).ratio()

    def grade_score(grade_text: str) -> float:
        g = grade_text.lower()
        if 'professeur' in g and 'associ' in g:
            return 0.9
        if 'professeur' in g and 'assistant' in g:
            return 0.8
        if 'professeur' in g:
            return 1.0
        if 'ingénieur' in g or 'ingenieur' in g:
            return 0.7
        if 'doctorant' in g or 'phd' in g:
            return 0.5
        return 0.4

    @st.cache_data
    def load_demo_dataset(n=50):
        import random
        random.seed(42)
        prenoms = ["Ahmed","Youssef","Amina","Safa","Houssem","Rayen","Leila","Nadia","Mohamed","Karim"]
        noms = ["Ben Ali","Boubaker","Saidi","Hammami","Mansouri","Chebbi","Benzarti","Khlifi","Charfi","Fakhfakh"]
        specialites = ["Intelligence Artificielle","Apprentissage automatique","Vision par ordinateur","Biotechnologie"]
        grades = ["Doctorant","Professeur Assistant","Professeur Associé","Professeur","Ingénieur de Recherche"]
        institutions = ["Université de Tunis","Université de Sousse","Université de Sfax","Université de Carthage"]
        
        rows = []
        for i in range(n):
            p = random.choice(prenoms)
            s = random.choice(noms)
            rows.append({
                'Nom complet': f"{p} {s}",
                'Spécialité': random.choice(specialites),
                'Grade académique': random.choices(grades, weights=[0.4,0.25,0.15,0.05,0.15])[0],
                'Institution / Université': random.choice(institutions),
                'Nombre de publications': random.randint(0,120),
                'Nombre de projets de recherche': random.randint(0,20),
                "Années d\'expérience": random.randint(0,25)
            })
        return pd.DataFrame(rows)

    # --------- Interface Utilisateur ---------
    st.title("🔍 Moteur de recherche de profils chercheurs")
    
    # Barre de recherche principale
    search_col, _ = st.columns([4, 1])
    with search_col:
        domaine_recherche = st.text_input("Rechercher par domaine", value='intelligence artificielle')

    # Section Paramètres
    st.subheader("⚙️ Paramètres de recherche")
    upload_col, filter_col, weight_col = st.columns(3)

    with upload_col:
        st.markdown("**Chargement des données**")
        uploaded_file = st.file_uploader("Upload fichier Excel/CSV", type=['xlsx','xls','csv'])
        use_demo = st.checkbox("Utiliser dataset de démonstration", value=True)
        page_size = st.number_input("Profils par page", min_value=1, max_value=20, value=5)
        top_n = st.number_input("Top N à récupérer", min_value=1, value=50)

    with filter_col:
        st.markdown("**Filtres minimum**")
        min_pubs = st.number_input("Publications minimum", min_value=0, value=0)
        min_projects = st.number_input("Projets minimum", min_value=0, value=0)
        min_years = st.number_input("Années expérience minimum", min_value=0, value=0)

    with weight_col:
        st.markdown("**Poids des critères**")
        w_domain = st.slider("Domaine", 0.0, 1.0, 0.5, 0.05)
        w_pubs = st.slider("Publications", 0.0, 1.0, 0.2, 0.05)
        w_proj = st.slider("Projets", 0.0, 1.0, 0.15, 0.05)
        w_exp = st.slider("Expérience", 0.0, 1.0, 0.1, 0.05)
        w_grade = st.slider("Grade", 0.0, 1.0, 0.05, 0.05)

    run_search = st.button("🔎 Lancer la recherche", type="primary")

    # --------- Chargement des données ---------
    if uploaded_file is not None and not use_demo:
        try:
            if uploaded_file.name.endswith('.csv'):
                raw_df = pd.read_csv(uploaded_file)
            else:
                raw_df = pd.read_excel(uploaded_file)
            st.success(f"Fichier chargé: {uploaded_file.name}")
        except Exception as e:
            st.error(f"Erreur lecture fichier: {e}")
            raw_df = load_demo_dataset()
    else:
        raw_df = load_demo_dataset()

    df = map_columns(raw_df)

    # --------- Recherche et résultats ---------
    if run_search:
        req = domaine_recherche.strip()
        st.info(f"Recherche pour: '{req}'")

        mask = (df['Nombre de publications'] >= min_pubs) & \
               (df['Nombre de projets de recherche'] >= min_projects) & \
               (df["Années d\'expérience"] >= min_years)
        df_filtered = df[mask].copy()

        if df_filtered.empty:
            st.warning("Aucun profil après filtrage")
        else:
            df_filtered['domain_sim'] = df_filtered['Spécialité'].apply(lambda s: domain_similarity(req, s))
            df_filtered['pubs_norm'] = normaliser_minmax(df_filtered['Nombre de publications'])
            df_filtered['projects_norm'] = normaliser_minmax(df_filtered['Nombre de projets de recherche'])
            df_filtered['exp_norm'] = normaliser_minmax(df_filtered["Années d\'expérience"])
            df_filtered['grade_score'] = df_filtered['Grade académique'].apply(grade_score)

            total_weights = (w_domain + w_pubs + w_proj + w_exp + w_grade)
            if total_weights == 0:
                st.error("Tous les poids sont à 0")
            else:
                df_filtered['score'] = (
                    df_filtered['domain_sim'] * w_domain +
                    df_filtered['pubs_norm'] * w_pubs +
                    df_filtered['projects_norm'] * w_proj +
                    df_filtered['exp_norm'] * w_exp +
                    df_filtered['grade_score'] * w_grade
                ) / total_weights

                df_filtered = df_filtered.sort_values(by='score', ascending=False).reset_index(drop=True)
                st.session_state['results'] = df_filtered
                st.session_state['page'] = 0

    # Affichage des résultats
    if 'results' in st.session_state:
        results = st.session_state['results']
        page = st.session_state.get('page', 0)
        per_page = int(page_size)
        total = len(results)
        start = page * per_page
        end = start + per_page

        st.markdown(f"## 🔎 Résultats ({total} profils trouvés)")
        to_display = results.iloc[start:end][['Nom complet','Spécialité','Grade académique','Institution / Université','Nombre de publications','Nombre de projets de recherche',"Années d\'expérience",'score']]
        to_display['score'] = to_display['score'].round(3)
        st.dataframe(to_display.style.highlight_max(axis=0, subset=['score']))

        # Pagination
        col1, col2, col3, _ = st.columns([1,1,2,4])
        with col1:
            if st.button('← Précédent', disabled=(page == 0)):
                st.session_state['page'] -= 1
        with col2:
            if st.button('Suivant →', disabled=((page+1) * per_page >= total)):
                st.session_state['page'] += 1
        with col3:
            top_for_download = results.head(int(top_n)).copy()
            top_for_download['score'] = top_for_download['score'].round(4)
            towrite = io.BytesIO()
            top_for_download.to_excel(towrite, index=False, engine='openpyxl')
            towrite.seek(0)
            st.download_button(
                label='💾 Télécharger Top ' + str(top_n),
                data=towrite,
                file_name='top_profiles.xlsx'
            )

        # Recherche spécifique
        st.markdown("---")
        st.markdown("### 🔍 Visualiser un profil")
        sel = st.text_input("Entrez un nom ou partie du nom")
        if sel:
            found = results[results['Nom complet'].str.contains(sel, case=False, na=False)]
            if not found.empty:
                st.write(found.head(5).to_dict(orient='records'))

    # Footer
    st.markdown("---")
    st.caption("Application développée avec Streamlit")

# Point d'entrée pour l'exécution directe
if __name__ == "__main__":
    app()