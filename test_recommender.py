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