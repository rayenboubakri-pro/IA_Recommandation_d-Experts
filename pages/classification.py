import streamlit as st
import pandas as pd
import numpy as np

from sklearn.manifold import TSNE
import plotly.express as px
import plotly.figure_factory as ff
from sentence_transformers import SentenceTransformer
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from wordcloud import WordCloud
import seaborn as sns
from sklearn.metrics.pairwise import cosine_similarity

# Configuration de la page
st.set_page_config(page_title="Classification par Spécialité", layout="wide")

@st.cache_data
def load_data():
    """Charge et prépare les données"""
    df = pd.read_excel("data.xlsx")
    df['Spécialité'] = df['Spécialité'].str.lower().str.strip()
    
    # Création de la description
    df['Description'] = df.apply(lambda x: 
        f"{x.get('Grade académique', '')} {x['Spécialité']} "
        f"{x.get('Institution / Université', '')}", 
        axis=1)
    return df

@st.cache_resource
def load_model():
    """Charge le modèle SentenceTransformer"""
    return SentenceTransformer('all-MiniLM-L6-v2')

def get_distinct_colors(n):
    """Génère n couleurs distinctes"""
    if n <= 10:
        return [mcolors.to_hex(c) for c in plt.cm.tab10.colors[:n]]
    elif n <= 20:
        return [mcolors.to_hex(c) for c in plt.cm.tab20.colors[:n]]
    else:
        return [mcolors.to_hex(plt.cm.hsv(h)) for h in np.linspace(0, 1, n)]

def calculate_tsne(embeddings, perplexity=30):
    """Calcule t-SNE avec perplexity adaptative"""
    n_samples = len(embeddings)
    safe_perplexity = min(perplexity, n_samples - 1)
    return TSNE(n_components=2, perplexity=safe_perplexity, random_state=42).fit_transform(embeddings)

def generate_wordcloud(text):
    """Génère un nuage de mots à partir du texte"""
    wordcloud = WordCloud(width=800, height=400, 
                         background_color='white').generate(text)
    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis("off")
    return plt

def calculate_specialty_similarity(df, model):
    """Calcule la similarité entre spécialités"""
    # Moyenne des embeddings par spécialité
    specialty_embeddings = df.groupby('Spécialité')['Description'].apply(
        lambda x: np.mean(model.encode(x.tolist()), axis=0))
    
    # Matrice de similarité cosinus
    embedding_matrix = np.vstack(specialty_embeddings.values)
    similarity_matrix = cosine_similarity(embedding_matrix)
    
    return pd.DataFrame(similarity_matrix,
                       index=specialty_embeddings.index,
                       columns=specialty_embeddings.index)

def main():
    # Chargement des données et modèle
    st.title("🌍 Carte des Experts par Spécialité")
    df = load_data()
    model = load_model()
    
    # Section Paramètres
    with st.expander("⚙️ Paramètres", expanded=False):
        col1, col2 = st.columns(2)
        with col1:
            perplexity = st.slider("Perplexité t-SNE", 5, 100, 30)
        with col2:
            min_specialites = st.slider("Seuil minimum d'experts par spécialité", 1, 20, 5)

    # Filtrage des données
    specialite_counts = df['Spécialité'].value_counts()
    common_specialites = specialite_counts[specialite_counts >= min_specialites].index
    df_filtered = df[df['Spécialité'].isin(common_specialites)].copy()
    
    if len(df_filtered) == 0:
        st.warning("Aucune spécialité ne correspond au seuil sélectionné")
        return
    
    # Ajustement de la perplexité si nécessaire
    if perplexity >= len(df_filtered):
        safe_perplexity = max(1, len(df_filtered) - 1)
        st.warning(f"Perplexité réduite à {safe_perplexity} (nombre d'experts filtrés: {len(df_filtered)})")
        perplexity = safe_perplexity
    
    # Calcul des embeddings et projection t-SNE
    with st.spinner("Analyse des données en cours..."):
        embeddings = model.encode(df_filtered['Description'].tolist())
        tsne_results = calculate_tsne(embeddings, perplexity)
        df_filtered['x'] = tsne_results[:, 0]
        df_filtered['y'] = tsne_results[:, 1]
        
        # Préparation des couleurs
        unique_specialites = sorted(df_filtered['Spécialité'].unique())
        colors = get_distinct_colors(len(unique_specialites))
        color_map = dict(zip(unique_specialites, colors))
    
    # Visualisation t-SNE
    st.subheader(f"Projection t-SNE des Spécialités ({len(df_filtered)} experts)")
    fig = px.scatter(
        df_filtered, 
        x='x', y='y',
        color='Spécialité',
        color_discrete_map=color_map,
        hover_name='Nom complet',
        hover_data=['Grade académique', 'Institution / Université'],
        width=1000, height=700
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Nuage de mots
    st.subheader("☁️ Nuage de mots des Spécialités")
    text = ' '.join(df_filtered['Spécialité'].astype(str))
    wordcloud_plot = generate_wordcloud(text)
    st.pyplot(wordcloud_plot)
    
    # Matrice de similarité entre spécialités
    st.subheader("🔍 Matrice de similarité entre spécialités")
    
    with st.spinner("Calcul des similarités entre spécialités..."):
        similarity_df = calculate_specialty_similarity(df_filtered, model)
        
        # Heatmap Plotly (interactive)
        fig_heatmap = px.imshow(
            similarity_df,
            labels=dict(x="Spécialité", y="Spécialité", color="Similarité"),
            x=similarity_df.columns,
            y=similarity_df.index,
            color_continuous_scale='Viridis',
            aspect="auto"
        )
        fig_heatmap.update_layout(width=800, height=800)
        st.plotly_chart(fig_heatmap, use_container_width=True)
        
        # Clustermap Seaborn (statique avec clustering)
        st.subheader("Clustering des similarités")
        plt.figure(figsize=(10, 8))
        sns.clustermap(
            similarity_df,
            cmap='viridis',
            figsize=(10, 10),
            row_cluster=True,
            col_cluster=True,
            dendrogram_ratio=0.1
        )
        st.pyplot(plt)
    
    # Histogramme de distribution
    st.subheader("📊 Distribution des experts par spécialité")
    specialite_counts = df_filtered['Spécialité'].value_counts().reset_index()
    specialite_counts.columns = ['Spécialité', 'Nombre d\'experts']
    
    fig_hist = px.bar(
        specialite_counts, 
        x='Spécialité', 
        y='Nombre d\'experts',
        color='Spécialité',
        color_discrete_map=color_map,
        text='Nombre d\'experts',
        height=500
    )
    
    fig_hist.update_layout(
        xaxis_title="Spécialité",
        yaxis_title="Nombre d'experts",
        showlegend=False,
        xaxis={'categoryorder':'total descending'}
    )
    fig_hist.update_traces(texttemplate='%{text}', textposition='outside')
    st.plotly_chart(fig_hist, use_container_width=True)
    
    # Statistiques résumées
    st.subheader("📌 Statistiques clés")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Nombre total d'experts", len(df_filtered))
    with col2:
        st.metric("Nombre de spécialités", len(unique_specialites))
    with col3:
        st.metric("Spécialité la plus commune", specialite_counts.iloc[0]['Spécialité'])

if __name__ == "__main__":
    main()