"""
============================================================
第11周 练习题：PyTorch情感分析Demo
============================================================

使用预训练的BERT模型做中文情感分析。

1. pip install torch transformers
2. 运行: python sentiment_demo.py
"""

from transformers import pipeline

# TODO: 加载预训练情感分析模型
# 中文情感分析推荐模型: "uer/roberta-base-finetuned-jd-binary-chinese"
# 或者用英文的: "distilbert-base-uncased-finetuned-sst-2-english"
classifier = None  # TODO: pipeline("sentiment-analysis", model="...")


def analyze(text):
    """
    输入文本 → 返回情感分析结果
    返回格式: {"label": "正面/负面", "score": 0.95}
    """
    # TODO: result = classifier(text)
    # 返回结果
    pass


def main():
    print("===== 情感分析Demo =====")
    print("输入一段文字，分析情感倾向。输入 q 退出")

    # TODO: 交互循环
    pass


if __name__ == "__main__":
    main()
