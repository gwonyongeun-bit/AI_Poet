
import os
import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# API KEY 설정
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["OPENAI_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    st.error("OpenAI API KEY를 설정해주세요.")
    st.stop()

# AI 모델 설정
chat_model = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=api_key
)

# 웹사이트 제목
st.title("인공지능 시인")

# 주제 입력
subject = st.text_input("시의 주제를 입력해주세요.")

st.write("시의 주제 : " + subject)

# 시 작성 버튼
if st.button("시 작성"):
    if subject.strip():
        with st.spinner("시 작성중 ..."):
            result = chat_model.invoke(
                subject + "에 대한 시를 써줘"
            )
            st.write(result.content)
    else:
        st.warning("시의 주제를 입력해주세요.")
