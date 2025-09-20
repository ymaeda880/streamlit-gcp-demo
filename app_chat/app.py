import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Chat", page_icon="💬")
st.title("💬 Simple Chat")

api_key = st.secrets["openai"]["api_key"]
model = st.secrets.get("openai", {}).get("chat_model", "gpt-4o-mini")

prompt = st.text_input("モデルに聞いてみる：", "こんにちは！要約して。")
if st.button("送信"):
    client = OpenAI(api_key=api_key)
    r = client.chat.completions.create(
        model=model,
        messages=[{"role":"user","content":prompt}],
        max_tokens=200,
        temperature=0.2
    )
    st.write("**回答:**")
    st.write(r.choices[0].message.content)
