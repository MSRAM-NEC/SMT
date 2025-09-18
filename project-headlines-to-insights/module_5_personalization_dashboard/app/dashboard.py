import streamlit as st
import pandas as pd
import os
import random
from datetime import datetime

# Import our personalization functions from the other files in the 'app' directory
from user_profiles import get_user_interests
from recommendation import get_recommendations

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Insights Dashboard",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. ADVANCED CUSTOM CSS ---
# Enhanced CSS with improved sidebar visibility
st.markdown("""
<style>
    /* --- General Body & Font --- */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="st-"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    }

    /* Main background with subtle gradient */
    body {
        background: linear-gradient(135deg, #0E1117 0%, #1a1d25 100%);
    }

    /* Main content area styling */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        padding-left: 3rem;
        padding-right: 3rem;
    }

    /* --- SIDEBAR ENHANCEMENTS --- */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1c22 0%, #1e2028 100%);
        border-right: 1px solid #3f424b;
        box-shadow: 5px 0px 15px rgba(0, 0, 0, 0.3);
    }
    
    .sidebar-header {
        background: linear-gradient(90deg, #6366F1 0%, #8B5CF6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        font-size: 1.8rem;
        margin-bottom: 1.5rem;
        padding: 0.5rem 0;
        text-align: center;
    }
    
    .sidebar-section {
        background: rgba(42, 45, 54, 0.4);
        border-radius: 12px;
        padding: 1.2rem;
        margin: 1.2rem 0;
        border: 1px solid #3f424b;
    }
    
    .sidebar-section h3 {
        color: #e0e0e0;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
    }
    
    .sidebar-section h3::before {
        content: "•";
        color: #6366F1;
        font-size: 1.5rem;
        margin-right: 0.5rem;
    }
    
    /* Custom select box styling */
    .stSelectbox > div > div {
        background-color: #2a2d36;
        border: 1px solid #3f424b;
        border-radius: 12px;
        color: #e0e0e0;
    }
    
    /* Custom multiselect styling */
    .stMultiSelect > div > div {
        background-color: #2a2d36;
        border: 1px solid #3f424b;
        border-radius: 12px;
        color: #e0e0e0;
    }
    
    /* Custom radio button styling */
    .stRadio > div {
        background-color: #2a2d36;
        border: 1px solid #3f424b;
        border-radius: 12px;
        padding: 10px;
        color: #e0e0e0;
    }
    
    /* Label styling */
    .stRadio label, .stCheckbox label, .stSelectbox label, .stMultiselect label {
        color: #c9d1d9 !important;
        font-weight: 500;
    }
    
    /* Slider styling */
    .stSlider > div > div {
        color: #6366F1;
    }
    
    /* Button styling */
    .stButton button {
        background: linear-gradient(90deg, #6366F1 0%, #8B5CF6 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        width: 100%;
        transition: all 0.3s ease;
    }
    
    .stButton button:hover {
        background: linear-gradient(90deg, #7376F1 0%, #9B6EF6 100%);
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(99, 102, 241, 0.3);
    }
    
    /* User profile section */
    .user-profile {
        display: flex;
        align-items: center;
        padding: 1rem;
        background: linear-gradient(90deg, rgba(99, 102, 241, 0.1) 0%, rgba(139, 92, 246, 0.1) 100%);
        border-radius: 12px;
        margin-bottom: 1.5rem;
        border: 1px solid rgba(99, 102, 241, 0.2);
    }
    
    .user-avatar {
        width: 50px;
        height: 50px;
        border-radius: 50%;
        background: linear-gradient(90deg, #6366F1 0%, #8B5CF6 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        margin-right: 1rem;
        font-size: 1.5rem;
        color: white;
    }
    
    .user-info {
        flex: 1;
    }
    
    .user-name {
        color: #e0e0e0;
        font-weight: 600;
        margin-bottom: 0.2rem;
    }
    
    .user-status {
        color: #8b949e;
        font-size: 0.8rem;
    }

    /* --- Hide Streamlit Header/Footer --- */
    header {visibility: hidden;}
    footer {visibility: hidden;}
    #MainMenu {visibility: hidden;}

    /* --- WIDGET CARD STYLING --- */
    .widget-card {
        color: #ffffff !important;
        background: linear-gradient(145deg, #1a1c22 0%, #232631 100%);
        border-radius: 20px;
        height: 380px;
        margin-bottom: 1.5rem;
        border: 1px solid #2c2f38;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        background-size: cover;
        background-position: center;
        position: relative;
        overflow: hidden;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    
    .widget-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 15px 35px rgba(0,0,0,0.4);
        border: 1px solid #6366F1;
    }
    
    /* Gradient overlay for text readability */
    .widget-card-overlay {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(to top, rgba(0,0,0,0.95) 20%, rgba(0,0,0,0.3) 80%);
        border-radius: 20px;
        z-index: 1;
    }
    
    /* Subtle shine effect on hover */
    .widget-card::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(45deg, rgba(255,255,255,0) 0%, rgba(255,255,255,0.1) 50%, rgba(255,255,255,0) 100%);
        transform: rotate(45deg);
        z-index: 2;
        transition: all 0.6s;
        opacity: 0;
    }
    
    .widget-card:hover::before {
        animation: shine 1.5s forwards;
    }
    
    @keyframes shine {
        0% { opacity: 0; left: -50%; }
        10% { opacity: 0.8; }
        100% { opacity: 0; left: 100%; }
    }

    /* Content container within the card */
    .widget-card-content {
        position: relative;
        z-index: 3;
        padding: 1.5rem;
        display: flex;
        flex-direction: column;
        height: 100%;
    }

    .widget-card h3 {
        font-size: 1.3rem;
        font-weight: 600;
        margin-bottom: 0.8rem;
        line-height: 1.4;
        background: linear-gradient(90deg, #ffffff 0%, #c9d1d9 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .widget-card p {
        font-size: 0.95rem;
        flex-grow: 1;
        color: #c9d1d9;
        display: -webkit-box;
        -webkit-line-clamp: 3;
        -webkit-box-orient: vertical;
        overflow: hidden;
        line-height: 1.5;
    }
    
    .widget-card-footer {
        font-size: 0.85rem;
        color: #8b949e;
        display: flex;
        justify-content: space-between;
        align-items: center;
        width: 100%;
        margin-top: auto;
        padding-top: 15px;
        border-top: 1px solid rgba(255,255,255,0.1);
    }
    
    .topic-badge {
        background: linear-gradient(90deg, #6366F1 0%, #8B5CF6 100%);
        padding: 4px 10px;
        border-radius: 12px;
        font-size: 0.75rem;
        font-weight: 500;
    }
    
    .sentiment-indicator {
        display: inline-block;
        width: 10px;
        height: 10px;
        border-radius: 50%;
        margin-right: 5px;
    }
    
    .positive { background-color: #10B981; }
    .neutral { background-color: #F59E0B; }
    .negative { background-color: #EF4444; }
    
    .widget-card a {
        color: #58a6ff !important;
        text-decoration: none;
        font-weight: 600;
        transition: all 0.3s ease;
        display: block;
        height: 100%;
    }
    
    .widget-card a:hover {
        color: #93c5fd !important;
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(90deg, #6366F1 0%, #8B5CF6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    .sub-header {
        color: #c9d1d9;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    
    /* Custom divider */
    .custom-divider {
        height: 3px;
        background: linear-gradient(90deg, #6366F1 0%, #8B5CF6 100%);
        border-radius: 3px;
        margin: 1.5rem 0;
        width: 100px;
    }
    
    /* Stats at the top */
    .stats-container {
        display: flex;
        gap: 15px;
        margin-bottom: 2rem;
    }
    
    .stat-box {
        background: linear-gradient(145deg, #1a1c22 0%, #232631 100%);
        border-radius: 16px;
        padding: 15px 20px;
        flex: 1;
        border: 1px solid #2c2f38;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    
    .stat-value {
        font-size: 1.8rem;
        font-weight: 700;
        background: linear-gradient(90deg, #6366F1 0%, #8B5CF6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 5px;
    }
    
    .stat-label {
        font-size: 0.9rem;
        color: #8b949e;
    }

</style>
""", unsafe_allow_html=True)


# --- 3. DATA LOADING & CACHING ---
DATA_PATH = os.path.join("data", "02_analyzed", "final_analyzed_articles.csv")

@st.cache_data
def load_data():
    """Loads and preprocesses data, caching the result."""
    try:
        df = pd.read_csv(DATA_PATH)
        # Fill missing values to prevent errors
        df.fillna({
            'summary': 'Summary not available.',
            'top_image': '', # Default to empty string for image URL
            'cleaned_title': 'Untitled',
            'sentiment_label': 'neutral'
        }, inplace=True)
        df['published_at'] = pd.to_datetime(df['published_at'], errors='coerce')
        return df
    except FileNotFoundError:
        return None

df = load_data()


# --- 4. TOPIC KEY MAPPING ---
# This dictionary translates topic numbers into readable names.
topic_key = {
    0: "Global Affairs", 1: "Tech & Innovation", 2: "Business News", 3: "Social Issues",
    4: "Finance & Markets", 5: "US Politics", 6: "Economic Policy", 7: "AI Ethics",
    8: "Corporate Tech", 9: "International Relations", 10: "General"
}

# Color palette for topics
topic_colors = {
    0: "#EF4444", 1: "#10B981", 2: "#F59E0B", 3: "#6366F1", 
    4: "#8B5CF6", 5: "#EC4899", 6: "#06B6D4", 7: "#84CC16", 
    8: "#F97316", 9: "#0EA5E9", 10: "#64748B"
}


# --- 5. UI RENDERING ---
if df is None:
    st.error("🚨 Data file not found! Please run the full backend pipeline first (`python main.py`).")
else:
    # --- SIDEBAR CONTROLS ---
    st.sidebar.markdown('<p class="sidebar-header">🧠 Insights Engine</p>', unsafe_allow_html=True)
    
    # User profile section
    st.sidebar.markdown("""
    <div class="user-profile">
        <div class="user-avatar">👤</div>
        <div class="user-info">
            <div class="user-name">Alex Johnson</div>
            <div class="user-status">Premium Member</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Personalization section
    st.sidebar.markdown('<div class="sidebar-section"><h3>Personalization</h3></div>', unsafe_allow_html=True)
    user_keywords = get_user_interests()
    df = get_recommendations(df, user_keywords)
    
    # Filters section
    st.sidebar.markdown('<div class="sidebar-section"><h3>Filter Options</h3></div>', unsafe_allow_html=True)
    
    # Topic filter with human-readable names
    all_topics = {topic_key.get(i, f"Topic {i}"): i for i in sorted(df['topic_id'].unique())}
    selected_topic_names = st.sidebar.multiselect(
        "Filter by Topic",
        options=all_topics.keys(),
        default=list(all_topics.keys())[:3]  # Default to first 3 topics
    )
    selected_topic_ids = [all_topics[name] for name in selected_topic_names]

    # Sentiment and Source filters
    selected_sentiment = st.sidebar.selectbox("Filter by Sentiment", ["All"] + list(df['sentiment_label'].unique()))
    selected_source = st.sidebar.selectbox("Filter by Source", ["All"] + sorted(df['source'].unique()))
    
    # Date range filter
    if 'published_at' in df.columns and pd.api.types.is_datetime64_any_dtype(df['published_at']):
        min_date = df['published_at'].min()
        max_date = df['published_at'].max()
        if pd.notna(min_date) and pd.notna(max_date):
            date_range = st.sidebar.slider(
                "Date Range",
                min_value=min_date.to_pydatetime(),
                max_value=max_date.to_pydatetime(),
                value=(min_date.to_pydatetime(), max_date.to_pydatetime()),
                format="MMM DD, YYYY"
            )

    # Display options section
    st.sidebar.markdown('<div class="sidebar-section"><h3>Display Options</h3></div>', unsafe_allow_html=True)
    sort_option = st.sidebar.radio("Sort Articles By", ['Most Relevant', 'Newest First'], disabled=(not user_keywords))
    
    # Results per page
    results_per_page = st.sidebar.slider("Results per page", 6, 30, 12, 3)
    
    # Additional actions
    st.sidebar.markdown('<div class="sidebar-section"><h3>Actions</h3></div>', unsafe_allow_html=True)
    if st.sidebar.button("🔄 Refresh Recommendations"):
        st.rerun()
    
    if st.sidebar.button("📥 Export Results"):
        st.sidebar.success("Export functionality would be implemented here")

    # --- DATA FILTERING LOGIC ---
    filtered_df = df.copy()
    if selected_topic_ids:
        filtered_df = filtered_df[filtered_df['topic_id'].isin(selected_topic_ids)]
    if selected_sentiment != "All":
        filtered_df = filtered_df[filtered_df['sentiment_label'] == selected_sentiment]
    if selected_source != "All":
        filtered_df = filtered_df[filtered_df['source'] == selected_source]
    
    # Date filtering if available
    if 'published_at' in df.columns and pd.api.types.is_datetime64_any_dtype(df['published_at']) and 'date_range' in locals():
        filtered_df = filtered_df[
            (filtered_df['published_at'] >= date_range[0]) & 
            (filtered_df['published_at'] <= date_range[1])
        ]

    # --- DATA SORTING LOGIC ---
    if sort_option == 'Most Relevant' and user_keywords:
        filtered_df = filtered_df.sort_values(by='relevance_score', ascending=False)
    else:
        # Fallback to sorting by date if 'published_at' column exists and has valid dates
        if 'published_at' in filtered_df.columns and pd.api.types.is_datetime64_any_dtype(filtered_df['published_at']):
            filtered_df = filtered_df.sort_values(by='published_at', ascending=False)
    
    # --- MAIN CONTENT ---
    st.markdown('<h1 class="main-header">Today\'s Top Stories</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Curated insights based on your interests</p>', unsafe_allow_html=True)
    
    # Stats overview
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f'''
        <div class="stat-box">
            <div class="stat-value">{len(filtered_df)}</div>
            <div class="stat-label">Articles Found</div>
        </div>
        ''', unsafe_allow_html=True)
    
    with col2:
        sources_count = filtered_df['source'].nunique()
        st.markdown(f'''
        <div class="stat-box">
            <div class="stat-value">{sources_count}</div>
            <div class="stat-label">Sources</div>
        </div>
        ''', unsafe_allow_html=True)
    
    with col3:
        if 'sentiment_label' in filtered_df.columns:
            positive_count = len(filtered_df[filtered_df['sentiment_label'] == 'positive'])
            st.markdown(f'''
            <div class="stat-box">
                <div class="stat-value">{positive_count}</div>
                <div class="stat-label">Positive Articles</div>
            </div>
            ''', unsafe_allow_html=True)
    
    with col4:
        if 'published_at' in filtered_df.columns and pd.api.types.is_datetime64_any_dtype(filtered_df['published_at']):
            latest_date = filtered_df['published_at'].max()
            if pd.notna(latest_date):
                date_str = latest_date.strftime('%b %d')
                st.markdown(f'''
                <div class="stat-box">
                    <div class="stat-value">{date_str}</div>
                    <div class="stat-label">Latest Update</div>
                </div>
                ''', unsafe_allow_html=True)
    
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    
    if filtered_df.empty:
        st.warning("No articles match your criteria. Please adjust the filters in the sidebar.")
    else:
        # Pagination
        total_pages = (len(filtered_df) // results_per_page) + (1 if len(filtered_df) % results_per_page else 0)
        if total_pages > 1:
            page = st.number_input("Page", min_value=1, max_value=total_pages, value=1)
            start_idx = (page - 1) * results_per_page
            end_idx = min(start_idx + results_per_page, len(filtered_df))
            page_df = filtered_df.iloc[start_idx:end_idx]
        else:
            page_df = filtered_df
        
        # Create columns for the grid
        cols = st.columns(3)
        
        # Iterate through the filtered data and display each article in a card
        for i, row in page_df.iterrows():
            # Use the modulo operator to cycle through the three columns
            with cols[i % 3]:
                # Define the background style for the card. Use the article's top image.
                # If no image is available, it will fall back to the dark background color.
                bg_image_style = f"background-image: url('{row['top_image']}');" if row['top_image'] else ""
                
                # Format the date nicely, handle cases where date is not available
                date_str = row['published_at'].strftime('%b %d, %Y') if pd.notna(row['published_at']) else 'Date not available'
                
                # Get sentiment indicator
                sentiment_class = ""
                if 'sentiment_label' in row:
                    if row['sentiment_label'] == 'positive':
                        sentiment_class = "positive"
                    elif row['sentiment_label'] == 'negative':
                        sentiment_class = "negative"
                    else:
                        sentiment_class = "neutral"
                
                # Get topic name and color
                topic_id = row['topic_id']
                topic_name = topic_key.get(topic_id, f"Topic {topic_id}")
                topic_color = topic_colors.get(topic_id, "#64748B")
                
                # Use st.markdown with unsafe_allow_html=True to render our custom HTML card
                st.markdown(f"""
                <a href="{row['url']}" target="_blank" style="text-decoration: none;">
                    <div class="widget-card" style="{bg_image_style}">
                        <div class="widget-card-overlay"></div>
                        <div class="widget-card-content">
                            <div>
                                <span class="topic-badge" style="background: {topic_color} !important;">{topic_name}</span>
                                <h3>{row['cleaned_title']}</h3>
                                <p>{row['summary']}</p>
                            </div>
                            <div class="widget-card-footer">
                                <span>{row['source']}</span>
                                <span>
                                    <span class="sentiment-indicator {sentiment_class}"></span>
                                    {date_str}
                                </span>
                            </div>
                        </div>
                    </div>
                </a>
                """, unsafe_allow_html=True)
        
        # Show pagination info
        if total_pages > 1:
            st.markdown(f"**Page {page} of {total_pages}** - Showing {start_idx+1}-{end_idx} of {len(filtered_df)} articles")