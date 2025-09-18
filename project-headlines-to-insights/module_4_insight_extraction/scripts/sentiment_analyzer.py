import os
import pandas as pd
from textblob import TextBlob

# --- Configuration ---
project_dir = os.path.join(os.path.dirname(__file__), '..', '..')
INPUT_PATH = os.path.join(project_dir, 'data', '02_analyzed', 'articles_with_topics.csv')
OUTPUT_PATH = os.path.join(project_dir, 'data', '02_analyzed', 'articles_with_sentiment.csv')

def analyze_sentiment(text):
    """
    Analyzes the sentiment of a piece of text and returns polarity and a label.
    Polarity is a float within the range [-1.0, 1.0].
    -1.0 is very negative, 1.0 is very positive.
    """
    if not isinstance(text, str) or not text.strip():
        return 0.0, 'Neutral'

    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    
    if polarity > 0.1:
        sentiment = 'Positive'
    elif polarity < -0.1:
        sentiment = 'Negative'
    else:
        sentiment = 'Neutral'
        
    return polarity, sentiment

def run_sentiment_analysis():
    """
    Loads data, performs sentiment analysis, and saves the results.
    """
    print("--- Starting Sentiment Analysis ---")
    
    try:
        df = pd.read_csv(INPUT_PATH)
    except FileNotFoundError:
        print(f"Error: Input file not found at {INPUT_PATH}. Please run Module 3 first.")
        return

    print(f"Loaded {len(df)} articles for sentiment analysis.")
    
    # Apply the sentiment analysis function to the cleaned content
    # The result is a tuple (polarity, sentiment), which we split into two new columns
    sentiments = df['cleaned_content'].apply(analyze_sentiment)
    df[['sentiment_polarity', 'sentiment_label']] = pd.DataFrame(sentiments.tolist(), index=df.index)

    # Save the enriched dataframe
    df.to_csv(OUTPUT_PATH, index=False)
    
    print(f"Sentiment analysis complete. Results saved to {OUTPUT_PATH}")
    print(df['sentiment_label'].value_counts()) # Show a summary of the sentiment distribution
    
    print("--- Sentiment Analysis Finished ---")

if __name__ == "__main__":
    run_sentiment_analysis()