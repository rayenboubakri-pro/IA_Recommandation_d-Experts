import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import seaborn as sns

# Configuration de la page
st.set_page_config(page_title="Statistiques Experts", layout="wide")

@st.cache_data
def load_data():
    """Charge et prépare les données"""
    df = pd.read_excel("data.xlsx")
    
    # Nettoyage des données
    if 'Spécialité' in df.columns:
        df['Spécialité'] = df['Spécialité'].str.strip()
        df['Spécialité'] = df['Spécialité'].fillna('Non spécifié')
    
    # Gestion des valeurs manquantes
    if 'Grade académique' in df.columns:
        df['Grade académique'] = df['Grade académique'].fillna('Non spécifié')
    
    if 'Institution / Université' in df.columns:
        df['Institution / Université'] = df['Institution / Université'].fillna('Non spécifié')
    
    if 'Pays' in df.columns:
        df['Pays'] = df['Pays'].fillna('Non spécifié')
    
    if 'Type de contrat' in df.columns:
        df['Type de contrat'] = df['Type de contrat'].fillna('Non spécifié')
    
    # Nettoyage des colonnes numériques
    numeric_columns = ['Années d\'expérience', 'Nombre de publications', 'Nombre de projets de recherche']
    for col in numeric_columns:
        if col in df.columns:
            # Convertir en numérique et gérer les erreurs
            df[col] = pd.to_numeric(df[col], errors='coerce')
            df[col] = df[col].fillna(0)
    
    # Supprimer la dernière ligne qui semble corrompue
    df = df[df['Nom complet'] != 'CONTACTPROFIL']
    
    return df

def show_demographic_stats(df):
    """Affiche les statistiques démographiques"""
    st.header("📊 Statistiques des Experts")
    
    cols = st.columns(3)
    
    with cols[0]:
        if 'Grade académique' in df.columns:
            grade_counts = df['Grade académique'].value_counts()
            fig = px.pie(grade_counts, 
                        names=grade_counts.index, 
                        values=grade_counts.values,
                        title="Répartition par Grade Académique",
                        hole=0.3)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Colonne 'Grade académique' non trouvée")
    
    with cols[1]:
        if 'Type de contrat' in df.columns:
            contract_counts = df['Type de contrat'].value_counts()
            fig = px.bar(contract_counts, 
                        x=contract_counts.index,
                        y=contract_counts.values,
                        title="Distribution des Types de Contrat",
                        color=contract_counts.index)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Colonne 'Type de contrat' non trouvée")
    
    with cols[2]:
        if 'Années d\'expérience' in df.columns:
            # Filtrer les valeurs extrêmes
            df_exp = df[(df['Années d\'expérience'] > 0) & (df['Années d\'expérience'] <= 50)]
            fig = px.histogram(df_exp, x='Années d\'expérience', nbins=15, 
                             title="Distribution des Années d'Expérience",
                             color_discrete_sequence=['#636EFA'])
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Colonne 'Années d\'expérience' non trouvée")

def show_geographic_stats(df):
    """Affiche les statistiques géographiques"""
    st.header("🌍 Répartition par Institution")
    
    if 'Institution / Université' in df.columns:
        cols = st.columns(2)
        
        with cols[0]:
            # Top institutions
            institution_counts = df['Institution / Université'].value_counts().nlargest(10)
            fig = px.bar(institution_counts,
                        x=institution_counts.values,
                        y=institution_counts.index,
                        orientation='h',
                        title="Top 10 Institutions",
                        color=institution_counts.values)
            st.plotly_chart(fig, use_container_width=True)
        
        with cols[1]:
            # Répartition par institution
            fig = px.pie(df, 
                        names='Institution / Université',
                        title="Répartition par Institution",
                        hole=0.4)
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Colonne 'Institution / Université' non trouvée")

def show_specialty_stats(df):
    """Affiche les statistiques par spécialité"""
    st.header("🔬 Analyse par Spécialité")
    
    if 'Spécialité' in df.columns:
        cols = st.columns(2)
        
        with cols[0]:
            # Top spécialités
            specialty_counts = df['Spécialité'].value_counts().nlargest(15)
            fig = px.bar(specialty_counts,
                        x=specialty_counts.values,
                        y=specialty_counts.index,
                        orientation='h',
                        title="Top 15 Spécialités",
                        color=specialty_counts.values)
            st.plotly_chart(fig, use_container_width=True)
        
        with cols[1]:
            # Treemap spécialités et institutions
            filtered_df = df[(df['Spécialité'] != 'Non spécifié') & 
                           (df['Institution / Université'] != 'Non spécifié')]
            
            if len(filtered_df) > 0:
                fig = px.treemap(filtered_df,
                                path=['Spécialité', 'Institution / Université'],
                                title="Hiérarchie Spécialités/Institutions")
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("Données insuffisantes pour le treemap")
    else:
        st.info("Colonne 'Spécialité' non trouvée")

def show_publication_stats(df):
    """Affiche les statistiques de publications et projets"""
    st.header("📈 Statistiques de Productivité")
    
    cols = st.columns(2)
    
    with cols[0]:
        if 'Nombre de publications' in df.columns:
            # Boxplot des publications
            fig = px.box(df, y='Nombre de publications', 
                        title="Distribution des Publications",
                        points="all")
            st.plotly_chart(fig, use_container_width=True)
            
            # Top chercheurs par publications
            top_publishers = df.nlargest(10, 'Nombre de publications')[['Nom complet', 'Nombre de publications', 'Spécialité']]
            st.subheader("Top 10 chercheurs par publications")
            st.dataframe(top_publishers, use_container_width=True)
    
    with cols[1]:
        if 'Nombre de projets de recherche' in df.columns:
            # Boxplot des projets
            fig = px.box(df, y='Nombre de projets de recherche', 
                        title="Distribution des Projets de Recherche",
                        points="all")
            st.plotly_chart(fig, use_container_width=True)
            
            # Top chercheurs par projets
            top_projects = df.nlargest(10, 'Nombre de projets de recherche')[['Nom complet', 'Nombre de projets de recherche', 'Spécialité']]
            st.subheader("Top 10 chercheurs par projets")
            st.dataframe(top_projects, use_container_width=True)

def show_correlation_analysis(df):
    """Affiche l'analyse de corrélation"""
    st.header("📊 Analyse de Corrélation")
    
    # Colonnes numériques disponibles
    numeric_cols = ['Années d\'expérience', 'Nombre de publications', 'Nombre de projets de recherche']
    available_numeric = [col for col in numeric_cols if col in df.columns]
    
    if len(available_numeric) >= 2:
        # Matrice de corrélation
        corr_matrix = df[available_numeric].corr()
        fig = px.imshow(corr_matrix,
                       text_auto=True,
                       color_continuous_scale='RdBu',
                       range_color=[-1, 1],
                       title="Matrice de Corrélation",
                       labels=dict(x="Variables", y="Variables", color="Corrélation"))
        st.plotly_chart(fig, use_container_width=True)
        
        # Scatter plot expérience vs publications
        if 'Années d\'expérience' in df.columns and 'Nombre de publications' in df.columns:
            fig = px.scatter(df, 
                           x='Années d\'expérience', 
                           y='Nombre de publications',
                           color='Grade académique',
                           title="Expérience vs Publications",
                           hover_data=['Nom complet', 'Spécialité'])
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Pas assez de données numériques pour l'analyse de corrélation")

def show_language_stats(df):
    """Affiche les statistiques des langues parlées"""
    if 'Langues parlées' in df.columns:
        st.header("🗣️ Langues Parlées")
        
        # Compter les langues
        languages = []
        for lang_string in df['Langues parlées'].dropna():
            if isinstance(lang_string, str):
                langs = [lang.strip() for lang in lang_string.split(',')]
                languages.extend(langs)
        
        if languages:
            lang_counts = pd.Series(languages).value_counts()
            fig = px.bar(lang_counts,
                        x=lang_counts.index,
                        y=lang_counts.values,
                        title="Langues les Plus Parlées",
                        color=lang_counts.values)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Aucune donnée de langue disponible")

def show_data_overview(df):
    """Affiche un aperçu des données"""
    st.sidebar.markdown("### 🔍 Aperçu des Données")
    st.sidebar.write(f"**Nombre total d'experts:** {len(df)}")
    
    if 'Spécialité' in df.columns:
        unique_specialties = df[df['Spécialité'] != 'Non spécifié']['Spécialité'].nunique()
        st.sidebar.write(f"**Nombre de spécialités:** {unique_specialties}")
    
    if 'Institution / Université' in df.columns:
        unique_institutions = df[df['Institution / Université'] != 'Non spécifié']['Institution / Université'].nunique()
        st.sidebar.write(f"**Nombre d'institutions:** {unique_institutions}")
    
    if 'Nombre de publications' in df.columns:
        total_pubs = df['Nombre de publications'].sum()
        avg_pubs = df['Nombre de publications'].mean()
        st.sidebar.write(f"**Publications totales:** {int(total_pubs)}")
        st.sidebar.write(f"**Moyenne par expert:** {avg_pubs:.1f}")
    
    if 'Nombre de projets de recherche' in df.columns:
        total_projects = df['Nombre de projets de recherche'].sum()
        st.sidebar.write(f"**Projets de recherche total:** {int(total_projects)}")

def main():
    st.title("📊 Tableau de Bord des Experts Universitaires")
    
    # Chargement des données
    try:
        df = load_data()
        st.sidebar.success("✅ Données chargées avec succès")
    except Exception as e:
        st.error(f"Erreur lors du chargement des données: {e}")
        st.stop()
    
    # Aperçu des données
    show_data_overview(df)
    
    # Menu des analyses
    analysis_options = {
        "📊 Vue d'ensemble": show_demographic_stats,
        "🏫 Institutions": show_geographic_stats,
        "🔬 Spécialités": show_specialty_stats,
        "📈 Productivité": show_publication_stats,
        "📊 Corrélations": show_correlation_analysis,
        "🗣️ Langues": show_language_stats
    }
    
    selected_analysis = st.sidebar.selectbox(
        "**Sélectionnez l'analyse:**",
        options=list(analysis_options.keys()),
        index=0
    )
    
    # Affichage de l'analyse sélectionnée
    st.sidebar.markdown("---")
    st.sidebar.info("ℹ️ Données nettoyées et prétraitées")
    
    analysis_function = analysis_options[selected_analysis]
    analysis_function(df)
    
    # Aperçu des données brutes
    if st.sidebar.checkbox("Afficher les données brutes"):
        st.subheader("📋 Données Brutes")
        st.dataframe(df, use_container_width=True, height=400)

if __name__ == "__main__":
    main()