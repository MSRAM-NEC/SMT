import nltk
from textblob.download_corpora import download_all

print("Downloading NLTK 'punkt' model...")
nltk.download('punkt')
print("Finished downloading 'punkt'.")

print("\nDownloading all TextBlob corpora...")
download_all()
print("Finished downloading TextBlob corpora.")