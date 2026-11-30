import pandas as pd
import numpy as np

from itertools import combinations
from data_loader import load_ratings
from rating_model import RatingModel
from recommender import recommend_movies
from evaluation import calculate_metrics, plot_comparison


def main():
    ratings = load_ratings()

    # Split data into training and testing sets
    test = ratings.groupby("user_id").sample(
        frac=0.2, random_state=42
    )

    train = ratings.drop(index=test.index)

    model = RatingModel(train)

    print("Training ratings:", len(train))
    print("Testing ratings:", len(test))

    # Create user profiles
    train_profiles = {
        user_id: group.set_index("movie_id")["rating"].to_dict()
        for user_id, group in train.groupby("user_id")
    }

    test_profiles = {
        user_id: group.set_index("movie_id")["rating"].to_dict()
        for user_id, group in test.groupby("user_id")
    }

    # Generate individual predictions
    predictions = {}

    for user_id, profile in train_profiles.items():
        predictions[user_id] = model.predict(
            profile, exclude_user_id=user_id
        )

    print("User predictions generated:", len(predictions))

    # Filter movies with insufficient ratings
    rating_counts = train.groupby("movie_id").size()

    eligible_movies = set(
        rating_counts[rating_counts >= 10].index
    )

    print("Eligible movies:", len(eligible_movies))

    # Prepare group evaluation
    results = []
    pair_count = 0

    user_ids = list(test_profiles.keys())

    rng = np.random.default_rng(42)
    rng.shuffle(user_ids)

    # Evaluate pairs of users
    for user1, user2 in combinations(user_ids, 2):

        common_movies = (
            set(test_profiles[user1])
            & set(test_profiles[user2])
            & eligible_movies
            & set(predictions[user1])
            & set(predictions[user2])
        )

        if len(common_movies) < 5:
            continue

        candidates = pd.DataFrame([
            {
                "movie_id": movie_id,
                "user1_rating": predictions[user1][movie_id],
                "user2_rating": predictions[user2][movie_id]
            }
            for movie_id in sorted(common_movies)
        ])

        # Compare both recommendation strategies
        for method in ["average", "least_misery"]:

            recommended = recommend_movies(
                candidates, method=method, top_n=3
            ).copy()

            # Replace predicted ratings with actual ratings
            recommended["user1_rating"] = recommended[
                "movie_id"
            ].map(test_profiles[user1])

            recommended["user2_rating"] = recommended[
                "movie_id"
            ].map(test_profiles[user2])

            metrics = calculate_metrics(recommended)

            results.append({
                "strategy": method,
                **metrics
            })

        pair_count += 1

        if pair_count == 50:
            break

    # Display the final number of evaluated pairs
    print("\nUser pairs evaluated:", pair_count)

    if not results:
        print("No eligible user pairs found.")
        return

    # Calculate average evaluation metrics
    comparison = pd.DataFrame(results)

    comparison = comparison.groupby(
        "strategy", as_index=False
    ).mean()

    comparison["strategy"] = comparison["strategy"].replace({
        "average": "Average",
        "least_misery": "Least Misery"
    })

    # Display final results
    print("\nFinal Group Strategy Comparison:")
    print(comparison.to_string(index=False))

    # Display comparison graph
    plot_comparison(comparison)


if __name__ == "__main__":
    main()