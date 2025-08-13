import streamlit as st
from langchain_community.chat_models import ChatOpenAI  # 修正箇所
from langchain.prompts import PromptTemplate
from langchain.schema import HumanMessage, SystemMessage  # 修正箇所

# ---------- 環境変数の読み込み ---------- #
from dotenv import load_dotenv
load_dotenv()

# ---------- LLM応答関数の定義 ---------- #
def get_llm_response(input_text, expert_type):
    """
    入力テキストと専門家の種類を基にLLMからの回答を取得する関数。

    Args:
        input_text (str): ユーザーが入力したテキスト。
        expert_type (str): 選択された専門家の種類。

    Returns:
        str: LLMからの回答。
    """
    # 専門家の種類に応じたシステムメッセージ
    if expert_type == "育児":
        system_message = "あなたは育児に関する情報を提供する専門家です。育児に関すること以外は答えません。"
    else:
        system_message = "あなたは仕事に関する情報を提供する専門家です。仕事に関すること以外は答えません。"

    # メッセージのリストを作成
    messages = [
        SystemMessage(content=system_message),
        HumanMessage(content=input_text)
    ]

    # OpenAI LLMを使用して応答を生成
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=1) 
    response = llm.invoke(messages) 
    return response.content

# ---------- Streamlitアプリの構築 ---------- #
st.title("育児と仕事の質問アプリ")
st.write("このアプリでは、生成AIを利用して育児や仕事に関する質問に答えることができます。")

st.divider()

# ラジオボタンで専門家の種類を選択
expert_type = st.radio(
    "専門家の種類を選択してください:",
    ["育児", "仕事"]
)

# 入力フォーム
user_input = st.text_input("質問を入力してください:")

# ボタンが押されたときにLLMからの回答を取得
if st.button("送信"):
    if user_input.strip():
        with st.spinner("回答を生成中..."):
            response = get_llm_response(user_input, expert_type)
        st.success("回答:")
        st.write(response)
    else:
        st.warning("質問を入力してください。")




