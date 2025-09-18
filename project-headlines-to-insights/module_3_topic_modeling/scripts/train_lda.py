import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import LatentDirichletAllocation
import joblib

# --- Configuration ---
project_dir = os.path.join(os.path.dirname(__file__), '..', '..')
PROCESSED_DATA_PATH = os.path.join(project_dir, 'data', '01_processed', 'cleaned_articles.csv')
ANALYZED_DATA_DIR = os.path.join(project_dir, 'data', '02_analyzed')
MODEL_DIR = os.path.join(project_dir, 'module_3_topic_modeling', 'models')

# Ensure output directories exist
os.makedirs(ANALYZED_DATA_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)

# Model parameters
N_TOPICS = 10  # The number of topics we want to find
N_TOP_WORDS = 10 # The number of top words to display for each topic

def display_topics(model, feature_names, n_top_words):
    """Prints the top words for each topic found by the LDA model."""
    print("--- Top words for each topic ---")
    for topic_idx, topic in enumerate(model.components_):
        message = f"Topic #{topic_idx}: "
        message += " ".join([feature_names[i]
                             for i in topic.argsort()[:-n_top_words - 1:-1]])
        print(message)
    print("---------------------------------")

def train_topic_model():
    """Trains and saves an LDA topic model."""
    print("--- Starting Topic Modeling ---")

    # 1. Load the cleaned data
    try:
        df = pd.read_csv(PROCESSED_DATA_PATH)
        # Drop rows with missing content, as they cannot be processed
        df.dropna(subset=['cleaned_content'], inplace=True)
    except FileNotFoundError:
        print(f"Error: Cleaned data file not found at {PROCESSED_DATA_PATH}. Please run Module 2 first.")
        return

    print(f"Loaded {len(df)} articles for topic modeling.")
    documents = df['cleaned_content']

    # 2. Vectorize the text data using TF-IDF
    # TF-IDF (Term Frequency-Inverse Document Frequency) reflects how important a word is to a document in a collection.
    # We ignore very common words (max_df) and very rare words (min_df).
    print("Vectorizing text data with TF-IDF...")
    vectorizer = TfidfVectorizer(max_df=0.95, min_df=2, stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(documents)
    
    # 3. Train the LDA model
    print(f"Training LDA model to find {N_TOPICS} topics...")
    lda = LatentDirichletAllocation(n_components=N_TOPICS, random_state=42)
    lda.fit(tfidf_matrix)

    # 4. Display the topics found
    tfidf_feature_names = vectorizer.get_feature_names_out()
    display_topics(lda, tfidf_feature_names, N_TOP_WORDS)

    # 5. Save the trained model and the vectorizer
    model_path = os.path.join(MODEL_DIR, 'lda_model.pkl')
    vectorizer_path = os.path.join(MODEL_DIR, 'tfidf_vectorizer.pkl')
    joblib.dump(lda, model_path)
    joblib.dump(vectorizer, vectorizer_path)
    print(f"LDA model saved to: {model_path}")
    print(f"TF-IDF vectorizer saved to: {vectorizer_path}")
    
    # 6. Assign topic to each article and save the result
    print("Assigning topics to articles...")
    topic_results = lda.transform(tfidf_matrix)
    # Find the most likely topic for each article
    df['topic_id'] = topic_results.argmax(axis=1)

    output_path = os.path.join(ANALYZED_DATA_DIR, 'articles_with_topics.csv')
    df.to_csv(output_path, index=False)
    print(f"Analyzed data with topic IDs saved to: {output_path}")

    print("--- Topic Modeling Finished ---")

if __name__ == "__main__":
    train_topic_model()