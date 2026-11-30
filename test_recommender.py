from recommender import generate_group_recommendations
import pandas as pd
from recommender import (
    average_strategy,
    least_misery_strategy,
    recommend_movies
)


# Sample predicted ratings for testing
movies = pd.DataFrame({
    "movie_id": [1, 2, 3, 4, 5],
    "title": [
        "Hunger Games - Sunrise on the Reaping",
        "Obsession",
        "Spider-Man:Brand New Day",
        "The Backrooms",
        "The Odyssey"
    ],
    "user1_rating": [5.0, 4.0, 5.0, 4.0, 4.5],
    "user2_rating": [3.0, 4.0, 4.0, 4.0, 2.5]
})


# Test individual scoring functions
assert average_strategy(5, 3) == 4
assert least_misery_strategy(5, 3) == 3

# Test recommendation ranking
average_results = recommend_movies(
    movies, method="average", top_n=5
)

least_misery_results = recommend_movies(
    movies, method="least_misery", top_n=5
)

# Verify the highest-ranked movie
assert average_results.iloc[0]["title"] == "Spider-Man:Brand New Day"

# Verify the highest scores
assert average_results.iloc[0]["score"] == 4.5
assert least_misery_results.iloc[0]["score"] == 4.0

# Verify that recommendations are sorted correctly
assert average_results["score"].is_monotonic_decreasing
assert least_misery_results["score"].is_monotonic_decreasing

# Verify the number of recommendations
assert len(average_results) == 5
assert len(least_misery_results) == 5

print("All tests passed!")

print("\nAverage Strategy:")
print(average_results.to_string(index=False))

print("\nLeast Misery Strategy:")
print(least_misery_results.to_string(index=False))

# Test group recommendation function

test_movies = pd.DataFrame({
    "movie_id": [1, 2, 3, 4, 5],
    "title": [
        "Toy Story",
        "GoldenEye",
        "Four Rooms",
        "Get Shorty",
        "Copycat"
    ],
    "genres": [
        ["Animation", "Comedy"],
        ["Action", "Adventure"],
        ["Thriller"],
        ["Comedy"],
        ["Crime", "Thriller"]
    ]
})

# Simulated predicted ratings
user1_predictions = {
    1: 5.0,
    2: 4.5,
    3: 3.0,
    4: 4.0,
    5: 3.5
}

user2_predictions = {
    1: 4.5,
    2: 4.0,
    3: 2.5,
    4: 5.0,
    5: 4.0
}

# Previously watched movies
user1_ratings = {1: 5}
user2_ratings = {3: 4}


# Test watched movie exclusion
results = generate_group_recommendations(
    test_movies,
    user1_predictions,
    user2_predictions,
    user1_ratings,
    user2_ratings
)

assert 1 not in results["movie_id"].values
assert 3 not in results["movie_id"].values
assert len(results) == 3

print("Watched movie exclusion test passed!")


# Test average strategy
assert results.iloc[0]["movie_id"] == 4
assert results.iloc[0]["score"] == 4.5

print("Group average strategy test passed!")


# Test genre filtering
genre_results = generate_group_recommendations(
    test_movies,
    user1_predictions,
    user2_predictions,
    user1_ratings,
    user2_ratings,
    genre="Action"
)

assert len(genre_results) == 1
assert genre_results.iloc[0]["movie_id"] == 2

print("Genre filtering test passed!")


# Test least misery strategy
least_results = generate_group_recommendations(
    test_movies,
    user1_predictions,
    user2_predictions,
    user1_ratings,
    user2_ratings,
    method="least_misery"
)

assert least_results.iloc[0]["score"] == 4.0

print("Group least misery test passed!")


# Test recommendation limit
limited_results = generate_group_recommendations(
    test_movies,
    user1_predictions,
    user2_predictions,
    user1_ratings,
    user2_ratings,
    top_n=2
)

assert len(limited_results) == 2

print("Recommendation limit test passed!")


# Test empty results
empty_results = generate_group_recommendations(
    test_movies,
    user1_predictions,
    user2_predictions,
    user1_ratings,
    user2_ratings,
    genre="Horror"
)

assert empty_results.empty

print("Empty results test passed!")


# Test missing predictions
missing_results = generate_group_recommendations(
    test_movies,
    {2: 4.5},
    {4: 5.0},
    user1_ratings,
    user2_ratings
)

assert missing_results.empty

print("Missing predictions test passed!")

print("\nAll group recommendation tests passed!")