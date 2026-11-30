from pathlib import Path

import matplotlib.pyplot as plt

from data_loader import load_movies, load_ratings


def main():
    movies = load_movies()
    ratings = load_ratings()

    print(f"Users: {ratings['user_id'].nunique():,}")
    print(f"Movies: {len(movies):,}")
    print(f"Ratings: {len(ratings):,}")
    print(f"Average rating: {ratings['rating'].mean():.2f}")
    print(f"Missing values in ratings: {ratings.isna().sum().sum()}")
    print(f"Duplicate user/movie pairs: {ratings.duplicated(['user_id', 'movie_id']).sum()}")
    print(f"Ratings outside 1–5: {(~ratings['rating'].between(1, 5)).sum()}")

    output_dir = Path(__file__).resolve().parent / "charts"
    output_dir.mkdir(exist_ok=True)

    rating_counts = ratings["rating"].value_counts().reindex(range(1, 6), fill_value=0)
    ax = rating_counts.plot.bar(color="steelblue", rot=0)
    ax.set(title="MovieLens Rating Distribution", xlabel="Rating", ylabel="Number of ratings")
    ax.figure.savefig(output_dir / "rating_distribution.png", bbox_inches="tight")
    plt.close(ax.figure)

    most_rated = (
        ratings.groupby("movie_id").size()
        .rename("rating_count").reset_index()
        .merge(movies[["movie_id", "title"]], on="movie_id")
        .nlargest(10, "rating_count")
    )
    print("\nMost-rated movies")
    print(most_rated[["title", "rating_count"]].to_string(index=False))

    ax = most_rated.iloc[::-1].plot.barh(
        x="title", y="rating_count", legend=False, color="teal", figsize=(9, 5)
    )
    ax.set(title="10 Movies with the Most Ratings", xlabel="Number of ratings", ylabel="")
    ax.figure.savefig(output_dir / "most_rated_movies.png", bbox_inches="tight")
    plt.close(ax.figure)


if __name__ == "__main__":
    main()