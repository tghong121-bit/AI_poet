import os
import streamlit as st
from dotenv import load_dotenv
from pathlib import Path
from langchain_openai import ChatOpenAI

load_dotenv(Path(__file__).parent / ".env")

st.write("API KEY 확인:", os.getenv("OPENAI_API_KEY")[:15] + "...")

chat_model = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY")
)

st.title("인공지능 시인")

subject = st.text_input("시의 주제를 입력해주세요.")

if st.button("시 작성"):
    if not subject:
        st.warning("시의 주제를 입력해주세요.")
    else:
        with st.spinner("시 작성중..."):
            result = chat_model.invoke(
                f"{subject}에 대한 아름다운 시를 써줘."
            )
            st.subheader("생성된 시")
            st.write(result.content)