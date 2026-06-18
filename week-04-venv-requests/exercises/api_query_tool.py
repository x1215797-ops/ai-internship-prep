"""
============================================================
第4周 练习题：命令行API查询工具
============================================================

调用一个免费API，做一个命令行查询工具。

推荐API（选一个，注册拿Key）:
- 高德天气API: https://lbs.amap.com/api/webservice/guide/api/weatherinfo
- 聚合数据: https://www.juhe.cn (有各种免费API)

要求:
1. 用 python-dotenv 管理API Key（不要硬编码）
2. 用 requests 发送请求
3. 有 try/except 错误处理
4. 命令行交互: 用户输入城市名 → 返回天气

目录结构:
  week-04-venv-requests/exercises/
    .env          ← API_KEY=你的key (不要提交到Git!)
    api_query_tool.py
    requirements.txt  ← requests, python-dotenv
"""

import os
import requests
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()

# TODO: 从环境变量读API Key
API_KEY = os.getenv("API_KEY", "")


# TODO: 查询天气的函数
def get_weather(city):
    """
    调用天气API，参数: 城市名
    返回: 天气描述字符串，如果失败返回错误信息
    """
    # 1. 构造请求URL和参数
    # 2. try: response = requests.get(url, params=params)
    # 3. 检查 response.status_code == 200
    # 4. 解析JSON，返回天气信息
    # 5. except requests.RequestException as e: 返回错误信息
    pass


def main():
    print("===== 天气查询工具 =====")
    if not API_KEY:
        print("错误: 请在 .env 文件中设置 API_KEY")
        return

    # TODO: 循环，用户输入城市名，调用get_weather，打印结果
    # 输入 "q" 退出
    pass


if __name__ == "__main__":
    main()
