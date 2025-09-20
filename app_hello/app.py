import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Hello", page_icon="👋")
st.title("👋 Hello (Streamlit)")

st.write("これは最小のテストアプリです。")

# OpenAI キーは secrets から（.streamlit/secrets.toml）
api_key = st.secrets["openai"]["api_key"]

if st.button("OpenAIに 'ping' "):
    client = OpenAI(api_key=api_key)
    # 軽いAPI呼び出し（モデル名は契約プランに合わせて）
    model = st.secrets.get("openai", {}).get("chat_model", "gpt-4o-mini")
    r = client.chat.completions.create(
        model=model,
        messages=[{"role":"user","content":"Just say: pong"}],
        max_tokens=5,
        temperature=0
    )
    st.success(r.choices[0].message.content)
