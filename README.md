# News Data Pipeline

An ETL pipeline that collects news articles from NewsAPI,
stores them as JSON files, and loads them into PostgreSQL.

## Architecture

NewsAPI
   ↓
collect_news.py
   ↓
JSON (data/)
   ↓
load_news.py
   ↓
PostgreSQL

## Setup

### 1 Install dependencies

pip install -r requirements.txt

### 2 Create .env

Copy .env.example

NEWS_API_KEY=your_api_key
NEWS_COUNTRY=us
NEWS_CATEGORY=technology

### 3 Run pipeline

python src/pipeline.py

## Database schema

Table: news

id
title
description
content
source
author
published_at
url
