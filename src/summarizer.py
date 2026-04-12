import re
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

def preprocess_text(text: str) -> str:
    text = text or ""
    text = text.replace("\n", " ").replace("\r", " ").strip()
    text = re.sub(r"\[\+\d+\schars\]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text


def combine_article(article: dict) -> str:
    title = article.get("title") or ""
    description = article.get("description") or ""
    content = article.get("content") or ""

    text = f"{title} {description} {content}"
    return preprocess_text(text)


def llm_summary(text: str) -> str:
    if not text:
        return ""

    response = client.responses.create(
        model="gpt-4.1-mini",  # 비용 줄이기 위해 이걸 추천
        instructions=(
            "You are a concise news summarizer. "
            "Summarize in 2-3 sentences focusing on the main event and importance."
        ),
        input=text,
    )

    return response.output_text.strip()