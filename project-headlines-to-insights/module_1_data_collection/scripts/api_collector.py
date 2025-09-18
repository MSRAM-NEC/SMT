import os
import json
import requests
from dotenv import load_dotenv
from datetime import datetime
from newspaper import Article, ArticleException
from newspaper import Config # <<< 1. IMPORT THE CONFIG OBJECT

# --- Configuration ---
project_dir = os.path.join(os.path.dirname(__file__), '..', '..')
load_dotenv(os.path.join(project_dir, '.env'))
config_path = os.path.join(project_dir, 'module_1_data_collection', 'configs', 'sources.json')
with open(config_path, 'r') as f:
    config_data = json.load(f)
output_dir = os.path.join(project_dir, 'data', '00_raw')
os.makedirs(output_dir, exist_ok=True)

# --- NEW: Create a configuration object for newspaper3k ---
# This tells newspaper3k to pretend it's a real browser
newspaper_config = Config()
newspaper_config.browser_user_agent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36'
newspaper_config.request_timeout = 10 # Set a timeout for requests

def get_full_article_content(url):
    """Uses newspaper3k with a browser user-agent to get text and top image."""
    if not url: return "", ""
    try:
        # <<< 2. PASS THE CONFIG TO THE ARTICLE OBJECT ---
        article = Article(url, config=newspaper_config)
        article.download()
        article.parse()
        return article.text, article.top_image
    except Exception: # Catch any exception, not just ArticleException
        print(f"-> Failed to process URL (might be a paywall/block): {url}")
        return "", ""

def fetch_from_newsapi(api_key, base_url, query='current events'):
    print(f"Fetching data from NewsAPI for query: '{query}'...")
    params = {'q': query, 'apiKey': api_key, 'language': 'en', 'pageSize': 25}
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        data = response.json()
        articles = data.get('articles', [])
        print(f"Fetched {len(articles)} stubs. Now getting full content and images...")
        for i, article_stub in enumerate(articles):
            print(f"  [{i+1}/{len(articles)}] Processing: {article_stub.get('title')}")
            full_text, top_image = get_full_article_content(article_stub.get('url'))
            article_stub['full_text'] = full_text
            article_stub['top_image'] = top_image
        return data
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from NewsAPI: {e}")
        return None

def save_data(data, source_name):
    if not data:
        print(f"No data to save for {source_name}.")
        return
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{source_name}_{timestamp}.json"
    filepath = os.path.join(output_dir, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    print(f"Data saved successfully to {filepath}")

def run_collection():
    print("--- Starting API Data Collection (with Full Text Extraction) ---")
    newsapi_config = config_data['apis'].get('newsapi')
    if newsapi_config and newsapi_config['enabled']:
        api_key = os.getenv(newsapi_config['api_key_env'])
        if not api_key:
            print(f"API key for NewsAPI not found.")
        else:
            news_data = fetch_from_newsapi(api_key, newsapi_config['base_url'], query="technology OR politics OR business")
            if news_data:
                save_data(news_data, 'newsapi')
    print("--- API Data Collection Finished ---")

if __name__ == "__main__":
    run_collection()