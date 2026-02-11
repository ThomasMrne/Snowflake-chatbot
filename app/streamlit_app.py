import streamlit as st
import uuid
from datetime import datetime
from snowflake.snowpark.context import get_active_session

session = get_active_session()

st.set_page_config(page_title="Helio", page_icon="🤖")
st.title("🤖 Helio")
st.caption("Chatbot Streamlit hébergé dans Snowflake • Powered by Snowflake Cortex")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = str(uuid.uuid4())

with st.sidebar:
    st.header("Settings")
    model = st.selectbox(
        "Cortex model",
        ["llama3.1-8b", "mistral-large"]  # claude-3-sonnet retiré car indisponible
    )
    temperature = st.slider("Temperature (UI only)", 0.0, 1.5, 0.7)
    if st.button("New chat"):
        st.session_state.messages = []
        st.session_state.conversation_id = str(uuid.uuid4())
        st.rerun()

for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

user_input = st.chat_input("Message Helio...")

if user_input:
    conversation_id = st.session_state.conversation_id
    now = datetime.utcnow()

    st.session_state.messages.append({"role": "user", "content": user_input})

    safe_user = user_input.replace("'", "''")
    session.sql(f"""
        INSERT INTO DB_LAB.CHAT_APP.CONVERSATIONS (conversation_id, timestamp, role, content)
        VALUES ('{conversation_id}', TO_TIMESTAMP_NTZ('{now}'), 'user', '{safe_user}')
    """).collect()

    MAX_TURNS = 6
    recent_messages = st.session_state.messages[-MAX_TURNS:]

    system_prompt = "Tu es Helio, un assistant utile."
    history_text = "\n".join(
        [f"{m['role'].capitalize()}: {m['content']}" for m in recent_messages]
    )
    full_prompt = f"System: {system_prompt}\n{history_text}\nAssistant:"
    safe_prompt = full_prompt.replace("'", "''")

    try:
        with st.spinner("Helio réfléchit..."):
            query = f"""
                SELECT SNOWFLAKE.CORTEX.COMPLETE(
                    '{model}',
                    '{safe_prompt}'
                ) AS answer
            """
            res = session.sql(query).collect()[0]["ANSWER"]

    except Exception as e:
        res = f"⚠️ Erreur Cortex avec le modèle `{model}`. Essaie un autre modèle.\n\nDétail: {str(e)}"

    assistant_reply_sql_safe = res.replace("'", "''")

    session.sql(f"""
        INSERT INTO DB_LAB.CHAT_APP.CONVERSATIONS (conversation_id, timestamp, role, content)
        VALUES ('{conversation_id}', TO_TIMESTAMP_NTZ('{now}'), 'assistant', '{assistant_reply_sql_safe}')
    """).collect()

    st.session_state.messages.append({"role": "assistant", "content": res})
    st.rerun()
