import streamlit as st

# Configuration de la page
st.set_page_config(
    page_title="Dashboard Uber Analytics",
    page_icon="🚗",
    layout="wide"
)

# CSS personnalisé
st.markdown("""
<style>
    .main-header {
        color: #00a862;
        font-size: 2.8rem;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .sub-header {
        color: #333333;
        font-size: 1.8rem;
        font-weight: 600;
        margin-top: 2rem;
        margin-bottom: 1rem;
        border-left: 5px solid #00a862;
        padding-left: 15px;
    }
    .card {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 20px;
        border-left: 4px solid #00a862;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .target-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
    }
    .metric-box {
        background-color: #ffffff;
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        border: 1px solid #e0e0e0;
    }
    .model-badge {
        display: inline-block;
        background-color: #e8f5e9;
        color: #2e7d32;
        padding: 5px 15px;
        border-radius: 20px;
        margin: 5px;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

# En-tête principal
col1, col2 = st.columns([3, 1])
with col1:
    st.markdown('<div class="main-header">🚗 Dashboard Analytics - Projet Uber</div>', unsafe_allow_html=True)
    st.markdown("**Optimisation de la mobilité urbaine par l'analyse de données**")
with col2:
    st.metric("Réservations analysées", "148.770", "Dataset complet")

# Introduction
st.markdown("""
<div class="card">
    <h3 style="color: #00a862; margin-top: 0;">📊 Aperçu du Projet</h3>
    <p>Cette plateforme utilise l'analyse de données et le machine learning pour optimiser les opérations de mobilité urbaine. 
    Notre objectif est d'améliorer l'expérience client, optimiser les ressources et maximiser la rentabilité.</p>
</div>
""", unsafe_allow_html=True)

# Section 1: Cibles principales
st.markdown('<div class="sub-header">🎯 Cibles Principales du Projet</div>', unsafe_allow_html=True)

cols = st.columns(4)
with cols[0]:
    st.markdown("""
    <div class="target-card">
        <h4 style="color: #00a862;">🏢 Entreprises</h4>
        <ul style="font-size: 0.9rem;">
            <li>Optimisation de flotte</li>
            <li>Ajustement des tarifs</li>
            <li>Stratégie globale</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with cols[1]:
    st.markdown("""
    <div class="target-card">
        <h4 style="color: #00a862;">👨‍✈️ Chauffeurs</h4>
        <ul style="font-size: 0.9rem;">
            <li>Anticipation de demande</li>
            <li>Trajets rentables</li>
            <li>Planning optimisé</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with cols[2]:
    st.markdown("""
    <div class="target-card">
        <h4 style="color: #00a862;">👥 Clients</h4>
        <ul style="font-size: 0.9rem;">
            <li>Service plus rapide</li>
            <li>Adaptation aux besoins</li>
            <li>Tarification juste</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with cols[3]:
    st.markdown("""
    <div class="target-card">
        <h4 style="color: #00a862;">📈 Gestionnaires</h4>
        <ul style="font-size: 0.9rem;">
            <li>Identification zones</li>
            <li>Optimisation disponibilité</li>
            <li>Logistique améliorée</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Section 2: Business Objectives
st.markdown('<div class="sub-header">🎯 Objectifs Business</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="metric-box">
        <h4 style="color: #00a862;">📊 Amélioration Satisfaction</h4>
        <p><strong>Relie DS :</strong> Analyse des notes</p>
        <p><strong>Objectif :</strong> Identifier les trajets à risque, proposer des promotions</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-box">
        <h4 style="color: #00a862;">💰 Stratégie Tarifaire</h4>
        <p><strong>Relie DS :</strong> Prédiction prix/durée</p>
        <p><strong>Objectif :</strong> Ajustement dynamique des prix</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-box">
        <h4 style="color: #00a862;">🔍 Patterns Opérationnels</h4>
        <p><strong>Relie DS :</strong> ACP et clustering</p>
        <p><strong>Objectif :</strong> Optimisation ressources</p>
    </div>
    """, unsafe_allow_html=True)

# Section 3: Modèles Data Science
st.markdown('<div class="sub-header">🤖 Modèles Data Science</div>', unsafe_allow_html=True)

# Sous-section pour DSO
st.markdown("#### 📊 Data Science Objectives (DSO)")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="metric-box">
        <h5>Segmentation trajets/utilisateurs</h5>
        <p><strong>Modèles :</strong> 
        <span class="model-badge">K-Means</span>
        <span class="model-badge">DBSCAN</span>
        <span class="model-badge">ACP</span>
        </p>
        <p><small>Identifier types de trajets pour adapter les services</small></p>
    </div>
    
    <div class="metric-box">
        <h5>Prédiction type de véhicule</h5>
        <p><strong>Modèles :</strong> 
        <span class="model-badge">SVM</span>
        <span class="model-badge">KNN</span>
        <span class="model-badge">Arbre décision</span>
        </p>
        <p><small>Anticiper le véhicule réservé pour optimiser la flotte</small></p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-box">
        <h5>Prédiction prix/distance</h5>
        <p><strong>Modèles :</strong> 
        <span class="model-badge">Régression Linéaire</span>
        </p>
        <p><small>Estimer coût/durée pour ajuster prix et flotte</small></p>
    </div>
    
    <div class="metric-box">
        <h5>Réduction dimension & visualisation</h5>
        <p><strong>Modèles :</strong> 
        <span class="model-badge">ACP</span>
        </p>
        <p><small>Simplifier et visualiser l'information pour interprétation</small></p>
    </div>
    """, unsafe_allow_html=True)

# Section 4: Tableau des modèles de prédiction
st.markdown('<div class="sub-header">📈 Modèles de Prédiction Implémentés</div>', unsafe_allow_html=True)

# Création d'un tableau avec les modèles
models_data = [
    {"Modèle": "KNN", "Objectif": "Prédire les annulations de trajets", "Usage": "Optimisation opérations"},
    {"Modèle": "Régression Linéaire", "Objectif": "Prédire montant réservation", "Usage": "Analyse financière"},
    {"Modèle": "Arbre de Décision", "Objectif": "Prédire statut réservation", "Usage": "Gestion réservations"},
    {"Modèle": "Random Forest", "Objectif": "Prédire statut réservation", "Usage": "Gestion réservations"},
    {"Modèle": "SVM (Linear)", "Objectif": "Recommander type véhicule", "Usage": "Optimisation flotte"},
    {"Modèle": "XGBoost", "Objectif": "Recommander Uber ou non", "Usage": "Stratégie acquisition"}
]

# Affichage sous forme de cartes
cols = st.columns(3)
for idx, model in enumerate(models_data):
    with cols[idx % 3]:
        st.markdown(f"""
        <div class="metric-box" style="min-height: 180px;">
            <h5 style="color: #00a862;">{model['Modèle']}</h5>
            <p><strong>Objectif:</strong> {model['Objectif']}</p>
            <p><strong>Usage:</strong> {model['Usage']}</p>
        </div>
        """, unsafe_allow_html=True)

# Section 5: Insights clés
st.markdown('<div class="sub-header">💡 Insights Clés</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="card">
        <h5 style="color: #00a862;">📊 Utilisation des données</h5>
        <ul>
            <li>Notes chauffeurs/clients pour détecter risques</li>
            <li>Optimisation stratégie tarifaire dynamique</li>
            <li>Identification zones/périodes haute demande</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <h5 style="color: #00a862;">🎯 Résultats attendus</h5>
        <ul>
            <li>Amélioration satisfaction client</li>
            <li>Optimisation placement chauffeurs</li>
            <li>Maximisation chiffre d'affaires</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Pied de page
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; font-size: 0.9rem;">
    <p>🚀 Dashboard Uber Analytics - Projet d'optimisation de la mobilité urbaine</p>
    <p>Dataset: 148,770 réservations | Multiple types de véhicules | Analyses complètes</p>
</div>
""", unsafe_allow_html=True)