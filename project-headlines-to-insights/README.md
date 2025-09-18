# From Headlines to Insights

This project transforms scattered news from multiple sources into clear, organized, and meaningful updates. It aims to reduce information overload and provide users with a personalized and coherent understanding of current affairs.

## Project Structure

- **/data**: Contains all raw, processed, and analyzed data.
- **/module_1_data_collection**: Scripts for gathering news from APIs, websites, and RSS feeds.
- **/module_2_data_preprocessing**: Scripts for cleaning and standardizing the collected data.
- **/module_3_topic_modeling**: Scripts and models for clustering articles into topics.
- **/module_4_insight_extraction**: Scripts for summarization, sentiment analysis, and event linking.
- **/module_5_personalization_dashboard**: The front-end Streamlit/Dash application.
- **/module_6_credibility_detection**: Scripts and models for detecting fake news and assessing source credibility.

## Setup

1.  Clone the repository:
    ```bash
    git clone <your-repo-url>
    cd project-headlines-to-insights
    ```
2.  Install the required libraries:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the main pipeline:
    ```bash
    python main.py
    ```