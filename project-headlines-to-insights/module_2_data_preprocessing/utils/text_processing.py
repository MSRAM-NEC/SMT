import re
from bs4 import BeautifulSoup

def clean_text(text):
    """
    Applies a series of cleaning steps to a raw string of text.
    
    - Removes HTML tags.
    - Converts to lowercase.
    - Removes punctuation and special characters (keeps basic sentence structure).
    - Normalizes whitespace.
    """
    if not isinstance(text, str):
        return ""

    # 1. Remove HTML tags using BeautifulSoup
    # Using 'lxml' is faster than 'html.parser'
    soup = BeautifulSoup(text, "lxml")
    text = soup.get_text(separator=" ")

    # 2. Convert to lowercase
    text = text.lower()

    # 3. Remove punctuation and special characters, but keep letters, numbers, and basic punctuation.
    # This regex keeps letters, numbers, spaces, and the characters . , ! ?
    text = re.sub(r'[^a-z0-9\s.,!?]', '', text)

    # 4. Normalize whitespace (replace multiple spaces/newlines with a single space)
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

# Example of how you might add more functions later
# def remove_stopwords(text):
#     # (Implementation using NLTK or SpaCy would go here)
#     return text