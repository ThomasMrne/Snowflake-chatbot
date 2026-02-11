# 🤖 Helio — Streamlit + Snowflake Cortex Chatbot

## 📌 Description
Helio est une application web conversationnelle de type ChatGPT, développée avec **Streamlit** et hébergée dans **Snowflake (Streamlit in Snowflake)**.  
Elle s’appuie sur des **LLM exposés via Snowflake Cortex**, permettant d’interagir avec un modèle de langage **sans utiliser de clé API externe (ex : OpenAI)**.

## 🧱 Architecture
Le flux applicatif est intégré à l’écosystème Snowflake afin de limiter les dépendances externes :

## ⚙️ Stack technique

- **Langage** : Python  
- **Interface** : Streamlit (Streamlit in Snowflake)  
- **Traitement / Backend** : Snowflake SQL & Snowpark  
- **IA / LLM** : Snowflake Cortex  

## 🚀 Déploiement

### 1️⃣ Configuration SQL

Exécuter les commandes suivantes dans une **SQL Worksheet Snowflake** pour préparer l’environnement :

```sql
-- Création de l’infrastructure de base
CREATE OR REPLACE WAREHOUSE WH_LAB;
CREATE OR REPLACE DATABASE DB_LAB;
CREATE OR REPLACE SCHEMA DB_LAB.CHAT_APP;

-- Table de stockage des conversations
CREATE OR REPLACE TABLE DB_LAB.CHAT_APP.CONVERSATIONS (
  conversation_id STRING,
  timestamp TIMESTAMP,
  role STRING,
  content STRING
);

### 2️⃣ Interface Streamlit

- Créer une application **Streamlit in Snowflake**  
- Uploader le fichier `app/streamlit_app.py`  
- Lancer l’application depuis l’interface Snowflake  


## 🗂️ Gestion des données

### Historique & contexte
- **Session** : historique stocké dynamiquement dans `st.session_state`  
- **Optimisation** : le prompt est limité aux **N derniers messages** afin de réduire la latence et le coût de calcul

### 💾 Persistance
Contrairement à un chatbot éphémère, Helio enregistre les échanges dans la table :
`DB_LAB.CHAT_APP.CONVERSATIONS (conversation_id, timestamp, role, content)`

### 🔐 Sécurité
- **Souveraineté** : aucune clé API externe n’est requise  
- **Confinement** : les données restent dans l’environnement Snowflake  
- **Gouvernance** : contrôle d’accès via les rôles Snowflake (RBAC)

---

## ❓ Questions de validation

- **Modèle Cortex ?** `llama3.1-8b` ou `mistral-large` selon la disponibilité du tenant  
- **Taille de l’historique ?** Fenêtre glissante de N tours pour optimiser le nombre de tokens  
- **Construction du prompt ?** `System prompt + Historique + suffixe "Assistant:"`  
- **Difficultés ?** Signatures Cortex variables, disponibilité des modèles selon la région, latence des appels LLM  
- **Confidentialité ?** Données stockées dans Snowflake, accès contrôlé par RBAC, aucune API tierce
