"""
============================================================
第6周 练习题（一）：命令行翻译助手
============================================================

调用LLM API做一个命令行翻译工具。
用户输入中文 → 输出英文

要求: 用DeepSeek API（和OpenAI格式兼容，国内更方便）
"""

import os
from dotenv import load_dotenv

load_dotenv()

# TODO: 安装 openai 库 (pip install openai)
# 然后配置DeepSeek的base_url
from openai import OpenAI

# DeepSeek配置
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)


def translate(text):
    """中文翻译成英文"""
    # TODO:
    # 1. 构造messages:
    #    [{"role": "system", "content": "你是一个专业的中英翻译助手，只输出翻译结果，不要解释"},
    #     {"role": "user", "content": f"请翻译: {text}"}]
    # 2. 调用 client.chat.completions.create(model="deepseek-chat", messages=..., temperature=0.3)
    # 3. 返回 response.choices[0].message.content
    pass


def main():
    print("===== 中英翻译助手 =====")
    print("输入中文，返回英文。输入 q 退出")
    # TODO: 循环读取用户输入，调用translate，打印结果
    pass


if __name__ == "__main__":
    main()
