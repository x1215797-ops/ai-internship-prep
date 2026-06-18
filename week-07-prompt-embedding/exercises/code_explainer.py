"""
============================================================
第7周 练习题：代码解释助手
============================================================

做一个"耐心编程老师"——用户贴一段代码，AI用中文解释它做了什么。

关键: 设计好的system prompt + 多轮对话支持
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

# TODO: 设计system prompt
SYSTEM_PROMPT = """
你是一个耐心的编程老师，专门给初学者解释代码。
要求:
1. 用简单的中文解释，假设对方只学过Python基础
2. 分步骤解释，不要一次扔一大段
3. 如果代码有错误，先指出错误再解释
4. 用生活中的例子类比
"""


def explain_code(code, history=None):
    """
    解释一段代码
    history: 之前的对话记录（用于多轮对话）
    """
    # TODO:
    # 1. 构造messages列表，第一条是system prompt
    # 2. 如果有历史对话，加入history
    # 3. 加入当前用户消息: f"请解释这段代码:\n{code}"
    # 4. 调用API，返回解释
    pass


def main():
    print("===== 代码解释助手 =====")
    print("贴一段Python代码，我给你解释。输入 q 退出")
    print("支持多轮追问，比如 '这里为什么用self？'")
    history = []  # 存对话历史
    # TODO: 实现多轮对话循环
    pass


if __name__ == "__main__":
    main()
