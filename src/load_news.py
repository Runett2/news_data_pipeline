import os
import json
from db import get_connection
from summarizer import combine_article, llm_summary

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data


def insert_article(articles):
    conn = get_connection()
    curs = conn.cursor()

    insert_query = """
    INSERT INTO news (title, description, content, source, author, published_at, url, summary)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    ON CONFLICT (url)
    DO UPDATE SET summary = EXCLUDED.summary;
    """

    for article in articles:
        curs.execute(
            insert_query,
            (
                article.get("title"),
                article.get("description"),
                article.get("content"),
                article.get("source"),
                article.get("author"),
                article.get("published_at"),
                article.get("url"),
                article.get("summary"),
            ),
        )
    
    conn.commit()
    curs.close()
    conn.close()


def main():
    data_dir = "../data"
    files = sorted([f for f in os.listdir(data_dir) if f.endswith(".json")])

    if not files:
        raise FileNotFoundError("No JSON files found in ../data")
    
    latest_file = files[-1]
    path = os.path.join(data_dir, latest_file)

    articles = load_json(path)

    for article in articles:
        text = combine_article(article)
        article["summary"] = llm_summary(text)

    insert_article(articles)

    print("Loaded {} articles from {} into PostgreSQL".format(len(articles), path))

if __name__ == "__main__":
    main()