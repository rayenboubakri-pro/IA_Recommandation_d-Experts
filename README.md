# 🔗 Innolink — Plateforme intelligente de gestion et de recommandation d'experts

> Trouvez l'expert académique adapté à votre besoin en le décrivant simplement en langage naturel.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![SentenceTransformers](https://img.shields.io/badge/NLP-SentenceTransformers-yellow)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)

Innolink est une application web développée avec **Streamlit** qui centralise les profils d'experts universitaires, analyse leurs compétences et recommande les profils les plus pertinents grâce à la **recherche sémantique (NLP)**.

Projet réalisé dans le cadre d'un **stage d'immersion en entreprise** chez **DOWOK Consulting** (Sousse, Tunisie) — ESPRIT, année universitaire 2025–2026.

---

## 📑 Sommaire

- [Contexte](#-contexte)
- [Fonctionnalités](#-fonctionnalités)
- [Fonctionnement du moteur de recommandation](#-fonctionnement-du-moteur-de-recommandation)
- [Architecture](#-architecture)
- [Technologies](#-technologies)
- [Installation](#-installation)
- [Utilisation](#-utilisation)
- [Captures d'écran](#-captures-décran)
- [Limites et perspectives](#-limites-et-perspectives)
- [Auteur](#-auteur)

---

## 🎯 Contexte

Les informations sur les chercheurs (publications, spécialités, projets, CV) sont dispersées entre sites universitaires, bases bibliographiques et documents non structurés. Identifier rapidement le bon expert pour un projet est donc long et difficile.

Innolink répond à ce problème avec cinq objectifs :

1. **Centraliser** les informations sur les experts universitaires
2. **Rechercher intelligemment** grâce à l'IA (compréhension du sens, pas seulement des mots-clés)
3. **Analyser** les données académiques
4. **Visualiser** les données de façon interactive
5. **Faciliter** la collaboration université–entreprise

---

## ✨ Fonctionnalités

| Module | Description |
|---|---|
| 🏠 **Accueil** | Page d'entrée, navigation par barre latérale et cartes interactives, chargement dynamique des modules |
| 📂 **Extraction** | Import de CV (PDF / DOCX), extraction automatique des informations et formulaire de correction avant enregistrement |
| 👁 **Classification** | Carte des experts par spécialité (projection t-SNE), nuage de mots, matrice de similarité entre spécialités (heatmap + clustermap), distribution par spécialité |
| 📈 **Statistiques / Dashboard** | Répartition par grade et type de contrat, distribution de l'expérience, boxplots de productivité (publications, projets), top 10 des chercheurs |
| 🤖 **Recommandation** | Recherche en langage naturel, classement des experts par score combiné, détail des scores pour chaque profil |
| ⚙️ **Paramètres** | Pondération des critères, filtres par défaut, préférences d'affichage, export des paramètres |

---

## 🧠 Fonctionnement du moteur de recommandation

```
Requête utilisateur ──► Embedding (all-MiniLM-L6-v2) ─┐
                                                       ├──► Similarité cosinus ─┐
Profils experts ─────► Embeddings des profils ────────┘                        ├──► Score combiné ──► Classement
                                                                                │
Expérience + Publications + Projets ──► MinMaxScaler ──► Score d'expertise ────┘
```

**1. Préparation des données** — chaque expert est représenté par un texte unifié (`Search_Text`) combinant nom, spécialité, grade, institution, années d'expérience et publications.

**2. Embeddings sémantiques** — la requête et les profils sont encodés avec le modèle `all-MiniLM-L6-v2` de SentenceTransformers.

```python
query_embedding = model.encode([query])
profile_embeddings = model.encode(df['Search_Text'].tolist())
sim_scores = cosine_similarity(query_embedding, profile_embeddings)[0]
```

**3. Score d'expertise** — les années d'expérience, le nombre de publications et le nombre de projets sont normalisés entre 0 et 1 puis moyennés.

```python
expertise_features = df[["Années d'expérience", "Nombre de publications",
                         "Nombre de projets de recherche"]]
df['Expertise_Score'] = MinMaxScaler().fit_transform(expertise_features).mean(axis=1)
```

**4. Score final**

```
Combined_Score = 0.7 × Similarity_Score + 0.3 × Expertise_Score
```

La pondération favorise l'adéquation thématique tout en valorisant l'expertise. Exemple : une recherche sur « réseaux de neurones » peut faire remonter des experts en « deep learning ».

---

## 🏗 Architecture

L'application suit une architecture modulaire en quatre couches :

| Couche | Rôle |
|---|---|
| **Données** | Chargement Excel avec Pandas, nettoyage, création du champ `Search_Text` |
| **NLP** | Modèle SentenceTransformer, génération d'embeddings, similarité cosinus |
| **Scoring** | Normalisation MinMax, pondération, classement |
| **Présentation** | Interface Streamlit, composants interactifs, graphiques Plotly |

Optimisations : mise en cache avec `@st.cache_data` (données) et `@st.cache_resource` (modèle), conservation des résultats dans `st.session_state`, gestion des erreurs avec messages explicites.

### Structure du projet

> ⚠️ À adapter aux noms réels de vos fichiers.

```
innolink/
├── app.py                  # Point d'entrée (accueil + navigation)
├── modules/
│   ├── extraction.py       # Import et extraction de CV
│   ├── classification.py   # t-SNE, nuage de mots, similarité
│   ├── stats.py            # Statistiques
│   ├── dashboard.py        # Dashboard analytique
│   ├── recommend.py        # Moteur de recommandation
│   └── settings.py         # Paramètres
├── data/
│   └── experts.xlsx        # Base des experts
├── assets/
│   ├── back.jpg
│   └── innolink.png
├── import.png              # Captures d'écran utilisées dans ce README
├── extraction.png
├── carte tsne.png
├── nlp IA.png
├── Résultats moteur de recerche.png
├── Dashboard.png
├── requirements.txt
└── README.md
```

---

## 🛠 Technologies

- **Langage** : Python
- **Interface web** : Streamlit
- **Données** : Pandas, NumPy
- **NLP** : SentenceTransformers (`all-MiniLM-L6-v2`)
- **Machine Learning** : scikit-learn (similarité cosinus, MinMaxScaler, t-SNE)
- **Visualisation** : Plotly, WordCloud, Seaborn
- **Outils** : Visual Studio Code, Git, GitHub

---

## ⚙️ Installation

**Prérequis** : Python 3.10+ et `pip`.

```bash
# 1. Cloner le dépôt
git clone https://github.com/<votre-utilisateur>/innolink.git
cd innolink

# 2. Créer un environnement virtuel
python -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate

# 3. Installer les dépendances
pip install -r requirements.txt
```

Exemple de `requirements.txt` :

```
streamlit
pandas
numpy
openpyxl
plotly
scikit-learn
sentence-transformers
wordcloud
seaborn
matplotlib
```

> Au premier lancement, le modèle `all-MiniLM-L6-v2` est téléchargé automatiquement (connexion Internet requise).

---

## ▶️ Utilisation

```bash
streamlit run app.py
```

L'application s'ouvre sur `http://localhost:8501`.

**Exemple de recherche** dans le module Recommandation :

> *« Professeur en informatique avec expérience en intelligence artificielle et publications récentes »*

Choisissez le nombre de résultats (5 à 20) puis cliquez sur **Lancer la recherche**. Chaque expert s'affiche avec son rang, son score total, son score de similarité, son score d'expertise et ses informations professionnelles.

---

## 📸 Captures d'écran

### Import de CV
![Import de CV](import.png)

### Extraction des informations
![Extraction](extraction.png)

### Carte des experts par spécialité (t-SNE)
![Carte t-SNE](carte%20tsne.png)

### Moteur de recherche IA (NLP)
![Moteur de recherche IA](nlp%20IA.png)

### Résultats du moteur de recherche
![Résultats du moteur de recherche](R%C3%A9sultats%20moteur%20de%20recerche.png)

### Dashboard
![Dashboard](Dashboard.png)

---

## 🚧 Limites et perspectives

**Limites actuelles**
- Les données sont stockées dans un fichier Excel, ce qui limite la scalabilité
- Pas encore de gestion des utilisateurs ni d'authentification
- Pas d'API pour l'intégration avec d'autres systèmes
- Les embeddings des profils sont recalculés à chaque recherche

**Évolutions envisagées**
- [ ] Migration vers PostgreSQL
- [ ] Authentification sécurisée
- [ ] API REST
- [ ] Pré-calcul et stockage des embeddings (index vectoriel)
- [ ] Déploiement sur une infrastructure cloud
- [ ] Modèles NLP plus avancés et multilingues

---

## 👤 Auteur

**Rayen Boubakri** — Étudiant ingénieur à ESPRIT

Stage d'immersion chez **DOWOK Consulting**, encadré par **Mme Oumayma Anizi**.

---

## 📄 Licence

À définir (par exemple MIT). Vérifiez avec DOWOK Consulting que la publication du code est autorisée.
