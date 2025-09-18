import os
import json
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time

# --- Configuration ---
project_dir = os.path.join(os.path.dirname(__file__), '..', '..')
config_path = os.path.join(project_dir, 'module_1_data_collection', 'configs', 'sources.json')
with open(config_path, 'r') as f:
    config = json.load(f)

output_dir = os.path.join(project_dir, 'data', '00_raw')
os.makedirs(output_dir, exist_ok=True)

# --- Web Scraping Logic ---

def scrape_site(url):
    """
    A template function to scrape a website.
    This function MUST be customized for each target site.
    """
    print(f"Attempting to scrape: {url}")
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status() # Check for HTTP errors
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL {url}: {e}")
        return []

    soup = BeautifulSoup(response.content, 'html.parser')
    articles = []

    # --- CUSTOMIZABLE SECTION ---
    # TODO: This is where you must write site-specific logic.
    # You need to inspect the target website's HTML to find the correct tags and classes for articles.
    # The following is a GENERIC EXAMPLE and will not work on a real site without changes.
    
    # Example: Find all 'div' elements with the class 'news-article-preview'
    for item in soup.find_all('div', class_='article-preview'): 
        # Example: Find the title within an 'h2' tag
        title_element = item.find('h2', class_='article-title')
        # Example: Find the link within an 'a' tag
        link_element = item.find('a')
        # Example: Find the description within a 'p' tag
        desc_element = item.find('p', class_='article-summary')

        if title_element and link_element:
            title = title_element.get_text(strip=True)
            link = link_element['href']
            # Make sure the link is absolute
            if not link.startswith('http'):
                from urllib.parse import urljoin
                link = urljoin(url, link)
            
            description = desc_element.get_text(strip=True) if desc_element else ""
            
            articles.append({
                'title': title,
                'link': link,
                'description': description,
                'source_url': url
            })
    
    # --- END CUSTOMIZABLE SECTION ---
    
    if not articles:
        print(f"Warning: No articles found for {url}. The scraper logic may need to be updated.")
    else:
        print(f"Successfully scraped {len(articles)} articles from {url}")
        
    return articles

def save_data(data, source_name):
    """Saves the scraped data to a timestamped JSON file."""
    if not data:
        print(f"No data to save for {source_name}.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"scrape_{source_name}_{timestamp}.json"
    filepath = os.path.join(output_dir, filename)

    output_data = {'source': source_name, 'articles': data}
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, ensure_ascii=False, indent=4)
    print(f"Scraped data saved successfully to {filepath}")

def run_scraper():
    """Main function to run the web scraping process."""
    print("--- Starting Web Scraping ---")
    
    scrape_configs = config.get('web_scrape_targets', {})
    
    for source_name, details in scrape_configs.items():
        if details.get('enabled'):
            url = details.get('url')
            if not url:
                print(f"Skipping '{source_name}': URL is not defined.")
                continue
            
            articles = scrape_site(url)
            if articles:
                save_data(articles, source_name)
            
            time.sleep(1) # Be polite to the server
            
    print("--- Web Scraping Finished ---")

if __name__ == "__main__":
    run_scraper()