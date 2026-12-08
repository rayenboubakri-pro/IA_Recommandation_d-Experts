import streamlit as st
import plotly.graph_objects as go

# Configuration de la page
st.set_page_config(
    page_title="Uber Analytics Dashboard",
    page_icon="🚕",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé - Design moderne
st.markdown("""
<style>
    /* Police moderne */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* En-tête principal */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3.2rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
        letter-spacing: -0.5px;
    }
    
    .main-subtitle {
        color: #6b7280;
        font-size: 1.2rem;
        font-weight: 400;
        margin-bottom: 2rem;
    }
    
    /* Sections */
    .section-header {
        color: #1f2937;
        font-size: 1.8rem;
        font-weight: 700;
        margin: 2.5rem 0 1.5rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid #667eea;
        display: inline-block;
    }
    
    /* Cartes modernes */
    .modern-card {
        background: white;
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 24px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        border: 1px solid #e5e7eb;
        transition: all 0.3s ease;
        height: 100%;
    }
    
    .modern-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
    }
    
    .card-title {
        color: #374151;
        font-size: 1.3rem;
        font-weight: 600;
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    
    /* Badges */
    .model-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 6px 16px;
        border-radius: 20px;
        margin: 4px 6px 4px 0;
        font-size: 0.85rem;
        font-weight: 500;
        box-shadow: 0 2px 4px rgba(102, 126, 234, 0.2);
    }
    
    /* Statistiques */
    .stat-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 16px;
        padding: 20px;
        text-align: center;
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: 700;
        margin: 10px 0;
    }
    
    .stat-label {
        font-size: 0.9rem;
        opacity: 0.9;
    }
    
    /* Listes */
    .benefit-list li {
        margin-bottom: 12px;
        padding-left: 10px;
        position: relative;
    }
    
    .benefit-list li:before {
        content: "✓";
        position: absolute;
        left: -20px;
        color: #10b981;
        font-weight: bold;
    }
    
    /* Pied de page */
    .footer {
        text-align: center;
        color: #6b7280;
        font-size: 0.9rem;
        margin-top: 3rem;
        padding-top: 1.5rem;
        border-top: 1px solid #e5e7eb;
    }
    
    /* Sidebar */
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%);
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("<h1 style='text-align: center; color: #667eea;'>🚕</h1>", unsafe_allow_html=True)
    st.markdown("## Navigation")
    
    page = st.radio(
        "Choisissez une vue:",
        ["👥 Vue Client", "📊 Vue Analytique", "🤖 Modèles IA"]
    )
    
    st.markdown("---")
    st.markdown("### 📊 Métriques Globales")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Réservations", "148.7K", "+12%")
    with col2:
        st.metric("Satisfaction", "4.2", "⭐")
    
    st.markdown("---")
    st.markdown("### 🔧 Fonctionnalités")
    
    features = {
        "📱 Service adapté": "Personnalisation selon vos besoins",
        "⚡ Rapidité garantie": "Temps d'attente réduits",
        "💎 Tarification juste": "Prix transparents et équitables",
        "🛡️ Sécurité optimale": "Chauffeurs vérifiés et notés"
    }
    
    for feature, desc in features.items():
        st.markdown(f"**{feature}**")
        st.caption(desc)

# Contenu principal basé sur la sélection
if page == "👥 Vue Client":
    # En-tête principal
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown('<div class="main-header">Expérience Client Premium</div>', unsafe_allow_html=True)
        st.markdown('<div class="main-subtitle">Personnalisée, rapide et transparente - L\'excellence à chaque trajet</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">4.8</div>
            <div class="stat-label">Note moyenne clients</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Section 1: Avantages clients
    st.markdown('<div class="section-header">🎯 Vos Avantages Exclusifs</div>', unsafe_allow_html=True)
    
    cols = st.columns(3)
    
    with cols[0]:
        st.markdown("""
        <div class="modern-card">
            <div class="card-title">⚡ Service Ultra-Rapide</div>
            <ul class="benefit-list">
                <li>Attente moyenne réduite à 4 min</li>
                <li>Prédiction précise des temps</li>
                <li>Itinéraires optimisés en temps réel</li>
                <li>Notifications proactives</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with cols[1]:
        st.markdown("""
        <div class="modern-card">
            <div class="card-title">💰 Tarification Équitable</div>
            <ul class="benefit-list">
                <li>Prix transparents avant réservation</li>
                <li>Promotions personnalisées</li>
                <li>Garantie meilleur prix</li>
                <li>Alertes tarifaires avantageuses</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with cols[2]:
        st.markdown("""
        <div class="modern-card">
            <div class="card-title">🎨 Expérience Personnalisée</div>
            <ul class="benefit-list">
                <li>Type de véhicule préféré détecté</li>
                <li>Trajets fréquents mémorisés</li>
                <li>Préférences chauffeur respectées</li>
                <li>Recommandations adaptées</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Section 2: Comment ça marche
    st.markdown('<div class="section-header">✨ Comment Nous Optimisons Votre Expérience</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        <div class="modern-card">
            <div class="card-title">🔍 Notre Intelligence Artificielle</div>
            <p>Nos algorithmes avancés analysent en temps réel :</p>
            <div style="margin: 20px 0;">
                <span class="model-badge">Machine Learning</span>
                <span class="model-badge">Analyse Prédictive</span>
                <span class="model-badge">Segmentation Intelligente</span>
            </div>
            <p>Pour vous offrir :</p>
            <ul class="benefit-list">
                <li><strong>Prédiction précise</strong> de l'heure d'arrivée</li>
                <li><strong>Détection automatique</strong> de vos préférences</li>
                <li><strong>Allocation optimale</strong> des chauffeurs proches</li>
                <li><strong>Tarification dynamique</strong> équitable</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Graphique simple de satisfaction
        fig = go.Figure()
        
        categories = ['Rapidité', 'Prix', 'Sécurité', 'Confort', 'Service']
        values = [4.7, 4.5, 4.8, 4.6, 4.7]
        
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            fillcolor='rgba(102, 126, 234, 0.3)',
            line_color='#667eea',
            name='Satisfaction Client'
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 5]
                )),
            showlegend=False,
            height=300,
            margin=dict(l=50, r=50, t=30, b=30)
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # Section 3: Témoignages
    st.markdown('<div class="section-header">💬 Ce Que Disent Nos Clients</div>', unsafe_allow_html=True)
    
    testimonials = st.columns(3)
    
    testimonial_data = [
        {"name": "Marie D.", "role": "Utilisatrice quotidienne", "text": "Depuis les optimisations, mon temps d'attente a été réduit de 40%. Service exceptionnel !", "rating": "⭐⭐⭐⭐⭐"},
        {"name": "Thomas L.", "role": "Trajets professionnels", "text": "La prédiction des prix est incroyablement précise. Plus de surprises désagréables.", "rating": "⭐⭐⭐⭐⭐"},
        {"name": "Sophie M.", "role": "Cliente VIP", "text": "Le système reconnaît toujours mon véhicule préféré. Une expérience vraiment personnalisée.", "rating": "⭐⭐⭐⭐⭐"}
    ]
    
    for i, col in enumerate(testimonials):
        with col:
            testimonial = testimonial_data[i]
            st.markdown(f"""
            <div class="modern-card">
                <div style="font-size: 2rem; color: #fbbf24; margin-bottom: 10px;">{testimonial['rating']}</div>
                <p style="font-style: italic; color: #4b5563; margin-bottom: 15px;">"{testimonial['text']}"</p>
                <div style="border-top: 1px solid #e5e7eb; padding-top: 15px;">
                    <strong>{testimonial['name']}</strong><br>
                    <small style="color: #6b7280;">{testimonial['role']}</small>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    # Section 4: Engagement qualité
    st.markdown('<div class="section-header">🛡️ Notre Engagement Qualité</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="modern-card">
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px;">
            <div>
                <h4>✅ Service Garanti</h4>
                <p>Annulation gratuite sous 5 minutes</p>
            </div>
            <div>
                <h4>📱 Support 24/7</h4>
                <p>Assistance disponible à tout moment</p>
            </div>
            <div>
                <h4>🔒 Sécurité Maximum</h4>
                <p>Chauffeurs vérifiés et notés</p>
            </div>
            <div>
                <h4>💎 Transparence Totale</h4>
                <p>Détail complet de chaque trajet</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

elif page == "📊 Vue Analytique":
    st.markdown('<div class="main-header">Tableau de Bord Analytique</div>', unsafe_allow_html=True)
    
    # Métriques
    col1, col2, col3, col4 = st.columns(4)
    
    metrics = [
        {"value": "148.7K", "label": "Réservations totales", "change": "+12%"},
        {"value": "92.4%", "label": "Taux de réussite", "change": "+3.2%"},
        {"value": "4.2", "label": "Note moyenne", "change": "+0.4"},
        {"value": "18.5K", "label": "Clients actifs", "change": "+8%"}
    ]
    
    for i, col in enumerate([col1, col2, col3, col4]):
        with col:
            st.metric(
                label=metrics[i]["label"],
                value=metrics[i]["value"],
                delta=metrics[i]["change"]
            )
    
    st.markdown('<div class="section-header">📈 Performances par Segment</div>', unsafe_allow_html=True)
    
    # Segments clients
    segments = st.columns(3)
    
    segment_data = [
        {"title": "🎯 Clients Fidèles", "desc": "Trajets fréquents >20/mois", "value": "24%", "color": "#667eea"},
        {"title": "💰 Sensibles Prix", "desc": "Recherche promotions", "value": "38%", "color": "#10b981"},
        {"title": "⚡ Recherche Rapidité", "desc": "Priorité temps d'attente", "value": "28%", "color": "#f59e0b"}
    ]
    
    for i, col in enumerate(segments):
        with col:
            seg = segment_data[i]
            st.markdown(f"""
            <div class="modern-card">
                <div class="card-title" style="color: {seg['color']}">{seg['title']}</div>
                <div style="font-size: 2.5rem; font-weight: 700; color: {seg['color']}; margin: 10px 0;">
                    {seg['value']}
                </div>
                <p style="color: #6b7280; margin: 0;">{seg['desc']}</p>
            </div>
            """, unsafe_allow_html=True)

else:  # Page Modèles IA
    st.markdown('<div class="main-header">Intelligence Artificielle</div>', unsafe_allow_html=True)
    st.markdown('<div class="main-subtitle">Nos algorithmes au service de votre expérience</div>', unsafe_allow_html=True)
    
    # Modèles orientés client
    st.markdown('<div class="section-header">🤖 Modèles Client-Centric</div>', unsafe_allow_html=True)
    
    models_client = [
        {
            "title": "🎯 Segmentation Clients",
            "models": ["K-Means", "DBSCAN", "ACP"],
            "desc": "Identifier vos préférences et comportements pour personnaliser votre expérience",
            "icon": "🎯",
            "benefits": ["Offres personnalisées", "Service adapté", "Recommandations pertinentes"]
        },
        {
            "title": "🚗 Prédiction Véhicule",
            "models": ["SVM", "Arbre de Décision", "Régression Logistique"],
            "desc": "Anticiper le type de véhicule que vous préférez pour une allocation optimale",
            "icon": "🚗",
            "benefits": ["Véhicule préféré disponible", "Temps d'attente réduit", "Confort optimal"]
        },
        {
            "title": "💰 Prédiction Prix",
            "models": ["Régression Linéaire", "XGBoost"],
            "desc": "Estimer précisément le coût de votre trajet pour une tarification transparente",
            "icon": "💰",
            "benefits": ["Transparence tarifaire", "Meilleur rapport qualité-prix", "Budget maîtrisé"]
        }
    ]
    
    cols = st.columns(3)
    for i, col in enumerate(cols):
        model = models_client[i]
        with col:
            st.markdown(f"""
            <div class="modern-card">
                <div class="card-title">
                    <span style="font-size: 1.5rem;">{model['icon']}</span>
                    {model['title']}
                </div>
                <div style="margin: 15px 0;">
                    {''.join([f'<span class="model-badge">{m}</span>' for m in model['models']])}
                </div>
                <p style="color: #4b5563; margin-bottom: 15px;">{model['desc']}</p>
                <div style="background: #f8fafc; padding: 15px; border-radius: 10px;">
                    <strong>Vos bénéfices :</strong>
                    <ul style="margin: 10px 0 0 0; padding-left: 20px;">
                        {''.join([f'<li>{benefit}</li>' for benefit in model['benefits']])}
                    </ul>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-header">⚙️ Architecture Technique</div>', unsafe_allow_html=True)
    
    # Pipeline
    st.markdown("""
    <div class="modern-card">
        <div style="text-align: center; margin-bottom: 20px;">
            <div style="display: inline-block; background: #667eea; color: white; padding: 10px 20px; border-radius: 20px; font-weight: 600;">
                Pipeline de Traitement
            </div>
        </div>
        
        <div style="display: flex; justify-content: space-between; align-items: center; margin: 30px 0;">
            <div style="text-align: center;">
                <div style="background: #10b981; width: 60px; height: 60px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin: 0 auto 10px; color: white; font-size: 1.5rem;">
                    1️⃣
                </div>
                <strong>Collecte Données</strong>
                <p style="font-size: 0.9rem; color: #6b7280;">148K réservations analysées</p>
            </div>
            
            <div style="flex-grow: 1; height: 3px; background: linear-gradient(to right, #10b981, #3b82f6); margin: 0 20px;"></div>
            
            <div style="text-align: center;">
                <div style="background: #3b82f6; width: 60px; height: 60px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin: 0 auto 10px; color: white; font-size: 1.5rem;">
                    2️⃣
                </div>
                <strong>Traitement IA</strong>
                <p style="font-size: 0.9rem; color: #6b7280;">Algorithmes optimisés</p>
            </div>
            
            <div style="flex-grow: 1; height: 3px; background: linear-gradient(to right, #3b82f6, #8b5cf6); margin: 0 20px;"></div>
            
            <div style="text-align: center;">
                <div style="background: #8b5cf6; width: 60px; height: 60px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin: 0 auto 10px; color: white; font-size: 1.5rem;">
                    3️⃣
                </div>
                <strong>Expérience Client</strong>
                <p style="font-size: 0.9rem; color: #6b7280;">Service personnalisé</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Footer commun
st.markdown("""
<div class="footer">
    <p>🚀 Dashboard Uber Analytics • Optimisation intelligente de la mobilité urbaine</p>
    <p style="font-size: 0.8rem; color: #9ca3af;">148,770 réservations analysées • Multiples types de véhicules • Expérience client centrée</p>
</div>
""", unsafe_allow_html=True)