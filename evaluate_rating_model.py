import numpy as np
import pandas as pd

from data_loader import GENRES, load_movies, load_ratings
from rating_model import RatingModel


def main():
    ratings = load_ratings()
    test = ratings.groupby("user_id").sample(frac=0.2, random_state=42)
    train = ratings.drop(index=test.index)

    model = RatingModel(train)
    user_profiles = train.groupby("user_id")
    movie_averages = train.groupby("movie_id")["rating"].mean()
    overall_average = train["rating"].mean()

    results = []

    for user_id, held_out in test.groupby("user_id"):
        profile = user_profiles.get_group(user_id)
        known_ratings = profile.set_index("movie_id")["rating"].to_dict()
        predictions = model.predict(known_ratings, exclude_user_id=user_id)

        for movie_id, actual in held_out[["movie_id", "rating"]].itertuples(index=False, name=None):
            baseline = movie_averages.get(movie_id, overall_average)
            predicted = predictions.get(movie_id, baseline)
            results.append((actual, baseline, predicted))

    scores = pd.DataFrame(results, columns=["actual", "baseline", "model"])

    print(f"Training ratings: {len(train):,}")
    print(f"Held-out ratings: {len(scores):,}")

    for label, column in [
        ("Movie-average baseline", "baseline"),
        ("Collaborative filtering", "model"),
    ]:
        errors = scores[column] - scores["actual"]
        mae = errors.abs().mean()
        rmse = np.sqrt((errors ** 2).mean())
        print(f"{label}: MAE = {mae:.4f}, RMSE = {rmse:.4f}")


if __name__ == "__main__":
    main()