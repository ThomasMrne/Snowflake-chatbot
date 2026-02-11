--==Étape 3: Persistance des conversations

--1) Création de la table
CREATE OR REPLACE TABLE DB_LAB.CHAT_APP.CONVERSATIONS (
    conversation_id STRING,
    timestamp TIMESTAMP,
    role STRING,
    content STRING
);