import pandas as pd


# Calculate the average of both users' predicted ratings
def average_strategy(rating1, rating2):
    return (rating1 + rating2) / 2


# Prioritize the lower predicted rating
def least_misery_strategy(rating1, rating2):
    return min(rating1, rating2)


# Generate shared movie recommendations
def recommend_movies(movies, method="average", top_n=10):
    movies = movies.copy()

    if method == "average":
        movies["score"] = movies.apply(
            lambda row: average_strategy(
                row["user1_rating"],
                row["user2_rating"]
            ),
            axis=1
        )

    elif method == "least_misery":
        movies["score"] = movies.apply(
            lambda row: least_misery_strategy(
                row["user1_rating"],
                row["user2_rating"]
            ),
            axis=1
        )

    else:
        raise ValueError("Invalid recommendation method")

    # Sort movies from highest to lowest score
    movies = movies.sort_values(
        by="score", ascending=False
    )

    return movies.head(top_n)

def generate_group_recommendations(
    movies,
    user1_predictions,
    user2_predictions,
    user1_ratings,
    user2_ratings,
    genre="All genres",
    method="average",
    top_n=10
):

    candidates = movies.copy()

    # Exclude movies already watched by either user
    watched_movies = set(user1_ratings) | set(user2_ratings)

    candidates = candidates[
        ~candidates["movie_id"].isin(watched_movies)
    ].copy()

    # Add predicted ratings for both users
    candidates["user1_rating"] = candidates["movie_id"].map(
        user1_predictions
    )

    candidates["user2_rating"] = candidates["movie_id"].map(
        user2_predictions
    )

    # Remove movies without predictions for both users
    candidates = candidates.dropna(
        subset=["user1_rating", "user2_rating"]
    )

    # Filter by genre
    if genre != "All genres":
        candidates = candidates[
            candidates["genres"].apply(
                lambda genres: genre in genres
            )
        ]

    # Handle empty results
    if candidates.empty:
        return candidates.assign(score=pd.Series(dtype=float))

    # Apply group recommendation strategy
    return recommend_movies(
        candidates,
        method=method,
        top_n=top_n
    )