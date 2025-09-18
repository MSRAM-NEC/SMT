import streamlit as st

def get_user_interests():
    """
    Creates a text input in the sidebar for the user to enter their interests
    and returns them as a cleaned list of keywords.
    """
    st.sidebar.markdown("---") # Visual separator
    st.sidebar.header("Personalization")
    
    interests_input = st.sidebar.text_input(
        "Enter keywords for topics you're interested in (e.g., AI, finance, health)",
        help="Separate keywords with commas."
    )
    
    if interests_input:
        # Split the input string by commas, strip whitespace, and filter out empty strings
        keywords = [keyword.strip().lower() for keyword in interests_input.split(',') if keyword.strip()]
        return keywords
    
    return []