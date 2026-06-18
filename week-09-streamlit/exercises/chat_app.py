"""
============================================================
第9周 练习题：Streamlit AI聊天应用
============================================================

把之前的命令行聊天机器人改成带Web界面的聊天应用。

运行: streamlit run chat_app.py
"""

import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# ============================================================
# TODO: 页面配置
# ============================================================

st.set_page_config(page_title="AI聊天助手", page_icon="💬")
st.title("AI聊天助手")

# ============================================================
# TODO: 初始化API客户端
# ============================================================

@st.cache_resource
def get_client():
    return OpenAI(
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url="https://api.deepseek.com",
    )

client = get_client()

# ============================================================
# TODO: 初始化会话状态（st.session_state）
# ============================================================

# 1. 检查 "messages" 是否在 st.session_state 中
#    如果没有: st.session_state.messages = [{"role": "system", "content": "你是一个有帮助的AI助手"}]
# 2. 显示历史消息:
#    for msg in st.session_state.messages:
#        if msg["role"] != "system":
#            with st.chat_message(msg["role"]):
#                st.markdown(msg["content"])

# TODO: 聊天输入框
# prompt = st.chat_input("输入消息...")
# if prompt:
#     # 1. 显示用户消息
#     # 2. 把用户消息加入 st.session_state.messages
#     # 3. 调用API获取回复
#     # 4. 显示AI回复
#     # 5. 把AI回复加入 st.session_state.messages
