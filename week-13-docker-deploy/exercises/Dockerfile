# 第13周 Dockerfile 模板

# ============================================================
# 用于第10周的AI对话助手项目
# 使用方式: docker build -t chat-app . && docker run -p 8501:8501 chat-app
# ============================================================

FROM python:3.11-slim

# 设置工作目录
WORKDIR /app

# TODO: 复制依赖文件并安装
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# TODO: 复制项目代码
# COPY . .

# TODO: 暴露Streamlit默认端口
# EXPOSE 8501

# TODO: 启动命令
# CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]

# ============================================================
# docker-compose.yml 模板（放在同目录）
# ============================================================
# version: '3.8'
# services:
#   app:
#     build: .
#     ports:
#       - "8501:8501"
#     environment:
#       - DEEPSEEK_API_KEY=${DEEPSEEK_API_KEY}
#     depends_on:
#       - db
#   db:
#     image: mysql:8.0
#     environment:
#       MYSQL_ROOT_PASSWORD: yourpassword
#       MYSQL_DATABASE: chat_app
#     ports:
#       - "3306:3306"
#     volumes:
#       - mysql_data:/var/lib/mysql
# volumes:
#   mysql_data:
