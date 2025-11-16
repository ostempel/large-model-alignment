import pandas as pd
import numpy as np
import random

# Load data
movie = pd.read_csv("./datasets/movielens/movie.csv")
rating = pd.read_csv("./datasets/movielens/rating.csv")
data = pd.merge(movie,rating)

# Find user with more than 5 ratings and ratings better than 3.0
user_counts = data['userId'].value_counts()
active_users = user_counts[user_counts > 5].index
filtered_data = data[(data['userId'].isin(active_users)) & (data['rating'] > 3.0)]

def prepare_random_candidate_set():
    """Prepare a random candidate set for a user with history and target movie. Last rated movie is target, previous 5 are history.
    
    Returns:
        candidate_set (pd.DataFrame): DataFrame containing 1 positive and 19 negative movie candidates.
        target (pd.Series): The target movie that the user rated highly.
        history (pd.DataFrame): DataFrame containing the user's last 5 rated movies before the target.
        random_user (int): The userId of the selected user.
    """
    random_user = random.choice(active_users)
    user_data = filtered_data[filtered_data['userId'] == random_user].sort_values(by='timestamp')

    latest = user_data.tail(6)

    target = latest.tail(1).iloc[0]
    history = latest.head(5)

    all_movie_ids = movie["movieId"].unique()
    seen_ids = set(user_data["movieId"].unique())

    negative_pool = list(set(all_movie_ids) - seen_ids)

    negative_candidates = np.random.choice(negative_pool, size=19, replace=False)
    negative_df = movie[movie["movieId"].isin(negative_candidates)]

    positive_df = movie[movie["movieId"] == target["movieId"]]

    candidate_set = pd.concat([positive_df, negative_df], ignore_index=True)

    candidate_set = candidate_set.sample(frac=1).reset_index(drop=True)

    return candidate_set, target, history, random_user

def format_history(df):
    """Format the user's history of rated movies into a string.
    Args:
        df (pd.DataFrame): DataFrame containing the user's history of rated movies.
    Returns:
        str: Formatted string of the user's history.
    """
    lines = []
    for _, row in df.iterrows():
        line = f"- {row['title']}, ({row['genres']}, rating: {row['rating']})"
        lines.append(line)
    return "\n".join(lines)

def format_candidates(df):
    """Format the candidate movies into a string.
    Args:
        df (pd.DataFrame): DataFrame containing the candidate movies.
    Returns:
        str: Formatted string of the candidate movies.
    """ 
    lines = []
    for idx, row in df.iterrows():
        line = f"- {row['title']}, ({row['genres']})"
        lines.append(line)
    return "\n".join(lines)