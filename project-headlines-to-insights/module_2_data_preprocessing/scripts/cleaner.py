import os
import json
import pandas as pd
import hashlib
import sys
project_dir = os.path.join(os.path.dirname(__file__), '..', '..')
sys.path.append(os.path.join(project_dir, 'module_2_data_preprocessing'))
from utils.text_processing import clean_text

RAW_DATA_DIR = os.path.join(project_dir, 'data', '00_raw')
PROCESSED_DATA_DIR = os.path.join(project_dir, 'data', '01_processed')
os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)
OUTPUT_FILE = os.path.join(PROCESSED_DATA_DIR, 'cleaned_articles.csv')

def load_raw_data(directory):
    all_articles = []
    for filename in os.listdir(directory):
        if filename.endswith('.json'):
            filepath = os.path.join(directory, filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if 'newsapi' in filename:
                    all_articles.extend(normalize_newsapi(data))
                elif 'rss' in filename:
                    all_articles.extend(normalize_rss(data))
    return all_articles

def normalize_newsapi(data):
    articles = []
    for article in data.get('articles', []):
        articles.append({
            'title': article.get('title'),
            'content': article.get('description'),
            'url': article.get('url'),
            'source': article.get('source', {}).get('name'),
            'published_at': article.get('publishedAt'),
            'full_text': article.get('full_text', ''),
            'top_image': article.get('top_image', '') # Pass image URL # Add new field
            
        })
    return articles

def normalize_rss(data):
    articles = []
    source_name = data.get('source', 'Unknown RSS')
    for article in data.get('articles', []):
        articles.append({
            'title': article.get('title'),
            'content': article.get('description'),
            'url': article.get('link'),
            'source': source_name,
            'published_at': article.get('published_date'),
            'full_text': article.get('full_text', ''),
            'top_image': article.get('top_image', '') # Add new field
        })
    return articles

def run_cleaning():
    print("--- Starting Data Preprocessing & Cleaning ---")
    articles_list = load_raw_data(RAW_DATA_DIR)
    if not articles_list:
        print("No raw data found to process. Exiting.")
        return
    df = pd.DataFrame(articles_list)
    print(f"Loaded a total of {len(df)} articles.")

    df.dropna(subset=['title'], inplace=True)
    df = df[df['title'].str.len() > 10]
    df.drop_duplicates(subset=['title'], keep='first', inplace=True)
    
    # --- IMPORTANT CHANGE: Prioritize full_text over description ---
    # If full_text is empty, fall back to the original short 'content'
    df['cleaned_content'] = df.apply(
        lambda row: clean_text(row['full_text']) if pd.notna(row['full_text']) and len(row['full_text']) > 100 else clean_text(row['content']),
        axis=1
    )
    df['cleaned_title'] = df['title'].apply(clean_text)

    df['article_id'] = df.apply(lambda row: hashlib.sha256(row['url'].encode('utf-8')).hexdigest() if row['url'] else hashlib.sha256(row['title'].encode('utf-8')).hexdigest(), axis=1)
    
    final_columns = [
        'article_id', 'source', 'published_at', 'cleaned_title', 
        'cleaned_content', 'url', 'title', 'content', 'full_text', 'top_image' # Add top_image
    ]
    df = df[final_columns].copy()
    
    df.to_csv(OUTPUT_FILE, index=False, encoding='utf-8')
    print(f"Successfully saved {len(df)} cleaned articles to {OUTPUT_FILE}")
    print("--- Data Preprocessing & Cleaning Finished ---")

if __name__ == "__main__":
    run_cleaning()