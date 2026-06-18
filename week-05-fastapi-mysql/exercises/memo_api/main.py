"""
============================================================
第5周 练习题：FastAPI备忘录API
============================================================

把之前做的备忘录工具改造成HTTP API版本，数据存MySQL。

API设计 (RESTful):
  GET    /memos         → 获取所有备忘录
  GET    /memos/{id}    → 获取单条备忘录
  POST   /memos         → 创建新备忘录 (请求体: {"title": "...", "content": "..."})
  PUT    /memos/{id}    → 更新备忘录
  DELETE /memos/{id}    → 删除备忘录

要求:
1. 用FastAPI实现
2. 数据存MySQL
3. 用pytest写至少3个测试
4. 用logging替代print()
5. 有错误处理（404、500）

运行: uvicorn main:app --reload
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pymysql
import logging
import os
from dotenv import load_dotenv

load_dotenv()

# TODO: 配置logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="备忘录API")


# ============================================================
# TODO: 数据模型
# ============================================================

class MemoCreate(BaseModel):
    """创建备忘录的请求体"""
    title: str
    content: str


class MemoResponse(BaseModel):
    """返回的备忘录格式"""
    id: int
    title: str
    content: str


# ============================================================
# TODO: 数据库操作
# ============================================================

def get_db():
    """获取数据库连接"""
    return pymysql.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "memo"),
        charset="utf8mb4",
    )


# TODO: 实现下面4个端点
@app.get("/memos")
def list_memos():
    """获取所有备忘录"""
    # 1. 连接数据库，执行 SELECT * FROM memos
    # 2. 返回列表
    pass


@app.get("/memos/{memo_id}")
def get_memo(memo_id: int):
    """获取单条备忘录"""
    # 1. SELECT * FROM memos WHERE id = %s
    # 2. 找不到返回404
    pass


@app.post("/memos", status_code=201)
def create_memo(memo: MemoCreate):
    """创建新备忘录"""
    # 1. INSERT INTO memos (title, content) VALUES (%s, %s)
    # 2. 返回新创建的记录
    pass


@app.delete("/memos/{memo_id}")
def delete_memo(memo_id: int):
    """删除备忘录"""
    # 1. DELETE FROM memos WHERE id = %s
    # 2. 如果没删到任何行，返回404
    pass


# 启动: uvicorn main:app --reload
# 然后访问 http://localhost:8000/docs 看自动生成的API文档
