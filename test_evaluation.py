import pandas as pd
from math import isclose
from evaluation import calculate_metrics, compare_strategies


# Sample predicted ratings
movies = pd.DataFrame({
    "movie_id": [1, 2, 3, 4, 5],
    "title": [
        "Toy Story",
        "GoldenEye",
        "Four Rooms",
        "Get Shorty",
        "Copycat"
    ],
    "user1_rating": [5.0, 4.0, 5.0, 4.0, 3.5],
    "user2_rating": [4.0, 4.0, 2.0, 4.0, 3.5]
})


# Test evaluation metrics
metrics = calculate_metrics(movies)

assert isclose(metrics["average_satisfaction"], 3.9)
assert isclose(metrics["minimum_satisfaction"], 3.5)
assert isclose(metrics["rating_difference"], 0.8)

print("Evaluation metrics test passed!")


# Compare recommendation strategies
comparison = compare_strategies(movies, top_n=3)

assert len(comparison) == 2

print("Strategy comparison test passed!")

print("\nStrategy Comparison:")
print(comparison.to_string(index=False))


# Test empty results
empty_metrics = calculate_metrics(pd.DataFrame())

assert empty_metrics["average_satisfaction"] is None
assert empty_metrics["minimum_satisfaction"] is None
assert empty_metrics["rating_difference"] is None

print("\nEmpty results test passed!")

print("\nAll evaluation tests passed!")

from evaluation import plot_comparison

plot_comparison(comparison)

# Test different recommendation outcomes

different_movies = pd.DataFrame({
    "movie_id": [1, 2, 3, 4, 5],
    "title": [
        "Toy Story",
        "GoldenEye",
        "Four Rooms",
        "Get Shorty",
        "Copycat"
    ],
    "user1_rating": [5.0, 4.0, 5.0, 3.5, 3.0],
    "user2_rating": [3.5, 4.0, 3.0, 3.5, 3.0]
})

different_comparison = compare_strategies(
    different_movies,
    top_n=1
)

print("\nDifferent Strategy Outcomes:")
print(different_comparison.to_string(index=False))

assert isclose(
    different_comparison.iloc[0]["average_satisfaction"], 4.25
)

assert isclose(
    different_comparison.iloc[1]["minimum_satisfaction"], 4.0
)

print("\nDifferent strategy outcomes test passed!")

plot_comparison(different_comparison)