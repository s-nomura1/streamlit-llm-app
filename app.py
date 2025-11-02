from dotenv import load_dotenv
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

load_dotenv()

st.title("LLM機能を搭載したWebアプリ")

st.write("##### 専門家1: ライフプランナー")
st.write("家計管理、時間の使い方、生活の最適化、買い物の選び方など、生活に関する様々な質問に答えます。")
st.write("##### 専門家2: 家事コーディネーター")
st.write("料理、掃除、洗濯、整理整頓など、家事に関する様々な質問に答えます。")

selected_item = st.radio(
    "動作モードを選択してください。",
    ["ライフプランナー", "家事コーディネーター"]
)

st.divider()

input_message = st.text_input(label="質問を入力してください。")

if st.button("実行"):

    st.divider()

    if input_message:
        if selected_item == "ライフプランナー":
            system_message = "あなたは優秀なライフプランナーです。家計管理、時間の使い方、生活の最適化、買い物の選び方など、生活に関する様々な質問に答えます。"
        else:
            system_message = "あなたは優秀な家事コーディネーターです。料理、掃除、洗濯、整理整頓など、家事に関する様々な質問に答えます。"
        
        llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)

        messages = [
            SystemMessage(content=system_message),
            HumanMessage(content=input_message),
        ]

        result = llm(messages)

        st.write(result.content)
    else:
        st.error("質問を入力してください。")