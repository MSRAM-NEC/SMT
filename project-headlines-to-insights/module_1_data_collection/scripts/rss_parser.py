import os
import json
import feedparser
from datetime import datetime
import time
from newspaper import Article, ArticleException
from newspaper import Config # <<< 1. IMPORT THE CONFIG OBJECT

# --- Configuration ---
project_dir = os.path.join(os.path.dirname(__file__), '..', '..')
config_path = os.path.join(project_dir, 'module_1_data_collection', 'configs', 'sources.json')
with open(config_path, 'r') as f:
    config_data = json.load(f)
output_dir = os.path.join(project_dir, 'data', '00_raw')
os.makedirs(output_dir, exist_ok=True)

# --- NEW: Create a configuration object for newspaper3k ---
newspaper_config = Config()
newspaper_config.browser_user_agent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36'
newspaper_config.request_timeout = 10

def get_full_article_content(url):
    """Uses newspaper3k with a browser user-agent to get text and top image."""
    if not url: return "", ""
    try:
        # <<< 2. PASS THE CONFIG TO THE ARTICLE OBJECT ---
        article = Article(url, config=newspaper_config)
        article.download()
        article.parse()
        return article.text, article.top_image
    except Exception:
        print(f"-> Failed to process URL (might be a paywall/block): {url}")
        return "", ""

def parse_rss_feed(feed_url):
    print(f"Parsing RSS feed from: {feed_url}")
    try:
        feed = feedparser.parse(feed_url)
        articles = []
        entries = feed.entries
        print(f"Found {len(entries)} stubs. Now getting full content and images...")
        for i, entry in enumerate(entries):
            print(f"  [{i+1}/{len(entries)}] Processing: {entry.get('title')}")
            article_url = entry.get('link', '')
            full_text, top_image = get_full_article_content(article_url)
            article_data = {
                'title': entry.get('title', ''), 'link': article_url,
                'description': entry.get('summary', ''), 'published_date': entry.get('published', ''),
                'source_feed': feed.feed.get('title', feed_url),
                'full_text': full_text, 'top_image': top_image
            }
            articles.append(article_data)
        return articles
    except Exception as e:
        print(f"An error occurred while parsing feed {feed_url}: {e}")
        return []

def save_data(data, source_name):
    if not data:
        print(f"No data to save for {source_name}.")
        return
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"rss_{source_name}_{timestamp}.json"
    filepath = os.path.join(output_dir, filename)
    output_data = {'source': source_name, 'articles': data}
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, ensure_ascii=False, indent=4)
    print(f"Data saved successfully to {filepath}")

def run_parser():
    print("--- Starting RSS Feed Parsing (with Full Text Extraction) ---")
    rss_configs = config_data.get('rss_feeds', {})
    for source_name, details in rss_configs.items():
        if details.get('enabled'):
            articles = parse_rss_feed(details.get('url'))
            if articles:
                save_data(articles, source_name)
            time.sleep(1) 
    print("--- RSS Feed Parsing Finished ---")

if __name__ == "__main__":
    run_parser()