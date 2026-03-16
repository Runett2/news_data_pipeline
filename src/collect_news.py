import os
import json
from datetime import datetime
import requests
from dotenv import load_dotenv

def fetch_news(api_key, country="us", category="technology"):
	url = "https://newsapi.org/v2/top-headlines"
	params = {
		"country": country,
		"category": category,
		"apikey": api_key,
		"pageSize": 20
	}	

	response = requests.get(url, params=params, timeout=30)
	response.raise_for_status()
	data = response.json()
	
	if data.get("status") != "ok":
		raise ValueError("NewsAPI request failed: {}".format(data))

	return data.get("articles", [])


def clean_articles(articles):
	cleaned = []

	for article in articles:
		cleaned.append({
			"title": article.get("title"),
			"description": article.get("description"),
			"content": article.get("content"),
			"source": article.get("source", {}).get("name"),
			"author": article.get("author"),
			"published_at": article.get("publishedAt"),
			"url": article.get("url")
		})

	return cleaned


def save_articles(articles, output_dir="../data"):
	os.makedirs(output_dir, exist_ok=True)

	timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
	filename = os.path.join(output_dir, "news_{}.json".format(timestamp))


	with open(filename, "w", encoding="utf-8") as f:
		json.dump(articles, f, ensure_ascii=False, indent=2)

	return filename


def main():
	load_dotenv()

	api_key = os.getenv("NEWS_API_KEY")
	country = os.getenv("NEWS_COUNTRY", "us")
	category = os.getenv("NEWS_CATEGORY", "technology")

	if not api_key:
		raise ValueError("NEWS_API_KEY is missing in your .env file.")

	articles = fetch_news(api_key, country, category)
	cleaned_art = clean_articles(articles)
	save_file = save_articles(cleaned_art)

	print("Fetched {} articles".format(len(cleaned_art)))
	print("Save file: {}".format(save_file))


if __name__ == "__main__":
    main()