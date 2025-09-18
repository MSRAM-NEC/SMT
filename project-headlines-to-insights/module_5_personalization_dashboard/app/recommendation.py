import pandas as pd

def calculate_relevance(row, keywords):
    """
    Calculates a relevance score for a single article (row) based on user keywords.
    Gives more weight to keywords found in the title.
    """
    score = 0
    text_to_search = str(row['cleaned_title']) + " " + str(row['cleaned_content'])
    text_to_search = text_to_search.lower()
    
    title_to_search = str(row['cleaned_title']).lower()

    for keyword in keywords:
        # Score based on occurrences in the full text
        score += text_to_search.count(keyword)
        # Add a bonus for appearing in the title
        if keyword in title_to_search:
            score += 3 # Title match bonus
            
    return score

def get_recommendations(df, keywords):
    """
    Takes a dataframe and a list of keywords, adds a 'relevance_score' column,
    and returns the updated dataframe.
    """
    if not keywords:
        # If no keywords are provided, all articles have a score of 0
        df['relevance_score'] = 0
        return df

    # Apply the scoring function to each row of the dataframe
    df['relevance_score'] = df.apply(lambda row: calculate_relevance(row, keywords), axis=1)
    
    return df