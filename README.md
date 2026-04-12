# AI News Pipeline

I built a pipeline that collects news, processes it, and generates concise summaries using an LLM.

---

## What it does

- Fetches news articles from NewsAPI
- Stores raw data as JSON files
- Loads structured data into PostgreSQL
- Combines article fields (title, description, content)
- Generates short summaries using the OpenAI API
- Handles duplicate articles using database constraints

---

## How it works
The pipeline is split into simple steps:

- `collect_news.py`  
  Fetches articles and saves them locally

- `load_news.py`  
  Loads data into PostgreSQL and generates summaries

- `summarizer.py`  
  Handles text preprocessing and LLM-based summarization

- `pipeline.py`  
  Runs the whole process end-to-end

---

## Why I built this
I wanted to go beyond basic data collection and try building something closer to a real data workflow.

This project helped me understand:
- How ETL pipelines are structured
- How to integrate APIs into a data workflow
- The difference between raw data and usable data
- How LLMs can be used in practical applications

---

## Tech Stack

- Python
- PostgreSQL
- NewsAPI
- OpenAI API

---