import os
import pandas as pd
from transformers import pipeline
import torch

# --- Configuration ---
project_dir = os.path.join(os.path.dirname(__file__), '..', '..')
INPUT_PATH = os.path.join(project_dir, 'data', '02_analyzed', 'articles_with_sentiment.csv')
OUTPUT_PATH = os.path.join(project_dir, 'data', '02_analyzed', 'final_analyzed_articles.csv')

# --- Model Loading ---
print("Loading summarization model (t5-small). This might take a few minutes on the first run...")
device = 0 if torch.cuda.is_available() else -1
summarizer = pipeline("summarization", model="t5-small", tokenizer="t5-small", device=device)
print("Summarization model loaded.")

def generate_summary_transformer(text):
    """Generates a summary using the T5 transformer model."""
    if not isinstance(text, str) or len(text.split()) < 40:
        return "Content was too short to generate a meaningful summary."

    try:
        summary_output = summarizer(text, max_length=80, min_length=25, do_sample=False)
        return summary_output[0]['summary_text']
    except Exception as e:
        print(f"Could not summarize article due to an error: {e}")
        return "Summary generation failed due to an error."

def run_summarization():
    """Loads data, generates summaries, and saves the final result."""
    print("--- Starting Article Summarization using Transformers ---")

    try:
        df = pd.read_csv(INPUT_PATH)
    except FileNotFoundError:
        print(f"Error: Input file not found at {INPUT_PATH}. Please run sentiment analysis first.")
        return

    print(f"Loaded {len(df)} articles. Generating summaries for ALL articles...")
    print("⚠️ This process will take a significant amount of time on a CPU. Please be patient.")
    
    # --- MODIFICATION ---
    # We now apply the summarization function to the ENTIRE 'content' column.
    # No more sampling.
    df['summary'] = df['cleaned_content'].apply(generate_summary_transformer)

    df.to_csv(OUTPUT_PATH, index=False)

    df['summary'] = df['content'].apply(generate_summary_transformer)

    df.to_csv(OUTPUT_PATH, index=False)

    print(f"✅ Summarization complete. Final data with all summaries saved to {OUTPUT_PATH}")
    print("--- Article Summarization Finished ---")

if __name__ == "__main__":
    run_summarization()