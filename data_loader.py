import pandas as pd
from pathlib import Path


DATA_DIR = Path(__file__).resolve().parent / "data" / "ml-100k"


# MovieLens genre columns
GENRES = [
    "unknown", "Action", "Adventure", "Animation",
    "Children's", "Comedy", "Crime", "Documentary",
    "Drama", "Fantasy", "Film-Noir", "Horror",
    "Musical", "Mystery", "Romance", "Sci-Fi",
    "Thriller", "War", "Western"
]


def load_movies():

    columns = [
        "movie_id",
        "title",
        "release_date",
        "video_release_date",
        "IMDb_URL"
    ] + GENRES

    movies = pd.read_csv(
        DATA_DIR / "u.item",
        sep="|",
        names=columns,
        encoding="latin-1"
    )

    # Convert genre flags into a list of genre names
    movies["genres"] = movies.apply(
        lambda row: [
            genre for genre in GENRES
            if row[genre] == 1
        ],
        axis=1
    )

    return movies[["movie_id", "title", "genres"]]


def load_ratings():

    ratings = pd.read_csv(
        DATA_DIR / "u.data",
        sep="\t",
        names=[
            "user_id",
            "movie_id",
            "rating",
            "timestamp"
        ]
    )

    return ratings


# Test the data loader
if __name__ == "__main__":

    movies = load_movies()
    ratings = load_ratings()

    print("Total movies:", len(movies))
    print("Total ratings:", len(ratings))
    print("Total users:", ratings["user_id"].nunique())

    print("\nSample Movies:")
    print(movies.head().to_string(index=False))

    print("\nSample Ratings:")
    print(ratings.head().to_string(index=False))