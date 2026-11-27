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