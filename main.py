import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import nltk

# Download required NLTK data (only needs to be done once)
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

# Sample news articles data (replace with a real dataset)
articles_data = {
    'article_id': [1, 2, 3, 4, 5],
    'title': ['Tech Giant Unveils New AI Chip', 'Local Bakery Wins National Award', 'Stock Market Reaches Record High', 'Scientists Discover New Species of Fish', 'City Council Approves New Housing Project'],
    'content': [
        'A major technology company has announced the release of its latest artificial intelligence chip, promising significant performance improvements.',
        'A small bakery in town has received national recognition for its delicious pastries and community involvement.',
        'The stock market surged to an all-time high today, driven by strong earnings reports and investor optimism.',
        'Researchers have identified a previously unknown species of fish in a remote river, highlighting the importance of conservation efforts.',
        'The city council voted in favor of a new housing development, aiming to address the growing housing shortage in the area.'
    ],
    'category': ['Technology', 'Local News', 'Business', 'Science', 'Politics']
}

articles_df = pd.DataFrame(articles_data)

# Sample user data (replace with real user data)
user_data = {
    'user_id': [101],
    'reading_history': ['Tech Giant Unveils New AI Chip', 'Stock Market Reaches Record High'],
    'social_media_activity': ['artificial intelligence', 'stock market', 'technology'],
    'explicit_feedback': ['Technology', 'Business'] # Categories the user likes
}

user_df = pd.DataFrame(user_data)

# Preprocessing function
def preprocess_text(text):
    text = text.lower()
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    tokens = [w for w in tokens if not w in stop_words and w.isalnum()]
    return ' '.join(tokens)

# Apply preprocessing to article content
articles_df['processed_content'] = articles_df['content'].apply(preprocess_text)

# Combine user interests from different sources
def combine_user_interests(user_row):
    interests = user_row['reading_history'] + user_row['social_media_activity'] + user_row['explicit_feedback']
    return ' '.join(interests)

user_df['combined_interests'] = user_df.apply(combine_user_interests, axis=1)
user_df['processed_interests'] = user_df['combined_interests'].apply(preprocess_text)

# TF-IDF Vectorization
tfidf_vectorizer = TfidfVectorizer()
tfidf_matrix = tfidf_vectorizer.fit_transform(articles_df['processed_content'])

# User profile vectorization
user_profile_vector = tfidf_vectorizer.transform(user_df['processed_interests'])

# Calculate cosine similarity between user profile and articles
cosine_similarities = cosine_similarity(user_profile_vector, tfidf_matrix)

# Get article recommendations
def get_recommendations(user_id, top_n=3):
    user_index = user_df[user_df['user_id'] == user_id].index[0]
    similarities = cosine_similarities[user_index]
    similar_articles_indices = similarities.argsort()[::-1][0:top_n] # Get top N indices
    recommended_articles = articles_df.iloc[similar_articles_indices]
    return recommended_articles

# Example usage: Get recommendations for user 101
user_id = 101
recommendations = get_recommendations(user_id)

# Print the recommendations
print(f"Recommended articles for user {user_id}:")
print(recommendations[['article_id', 'title', 'category']])