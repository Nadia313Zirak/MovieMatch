import streamlit as st
import pandas as pd
from recommender import recommend_movies


# Page configuration
st.set_page_config(
    page_title="MovieMatch",
    page_icon="🍿",
    layout="wide"
)

st.title("🍿 MovieMatch")
st.subheader("Find the perfect movie for you and your bestie!")

st.info("Prototype using sample movies and ratings.")


# Sample movie dataset
movies = pd.DataFrame({
    "movie_id": [1, 2, 3, 4, 5],
    "title": [
        "Hunger Games - Sunrise on the Reaping",
        "Obsession",
        "Spider-Man:Brand New Day",
        "The Backrooms",
        "The Odyssey"
    ],
    "genre": [
        "Adventure",
        "Horror",
        "Action",
        "Horror",
        "Adventure"
    ]
})


# Store ratings for both users
user1_ratings = []
user2_ratings = []

st.header("Rate your movies")

col1, col2 = st.columns(2)


# User 1 rating inputs
with col1:
    st.subheader("User 1")

    for movie in movies.itertuples():
        rating = st.slider(
            movie.title,
            min_value=1.0,
            max_value=5.0,
            value=3.0,
            step=0.5,
            key=f"user1_{movie.movie_id}"
        )

        user1_ratings.append(rating)


# User 2 rating inputs
with col2:
    st.subheader("User 2")

    for movie in movies.itertuples():
        rating = st.slider(
            movie.title,
            min_value=1.0,
            max_value=5.0,
            value=3.0,
            step=0.5,
            key=f"user2_{movie.movie_id}"
        )

        user2_ratings.append(rating)


# Add ratings to the DataFrame
movies["user1_rating"] = user1_ratings
movies["user2_rating"] = user2_ratings


# Recommendation settings
st.divider()
st.header("Recommendation Settings")

genre = st.selectbox(
    "Select a genre",
    ["All genres"] + sorted(movies["genre"].unique())
)

strategy = st.radio(
    "Choose a recommendation strategy",
    ["Average", "Least Misery"]
)

top_n = st.slider(
    "Number of recommendations",
    min_value=1,
    max_value=5,
    value=5
)


# Generate recommendations
if st.button("Find Our Movies"):

    filtered_movies = movies.copy()

    if genre != "All genres":
        filtered_movies = filtered_movies[
            filtered_movies["genre"] == genre
        ]

    if strategy == "Average":
        method = "average"
    else:
        method = "least_misery"

    results = recommend_movies(
        filtered_movies,
        method=method,
        top_n=top_n
    )

    st.header("Your Shared Recommendations")

    for movie in results.itertuples():
        st.subheader(movie.title)

        st.write(f"Genre: {movie.genre}")
        st.write(f"User 1 Rating: {movie.user1_rating}")
        st.write(f"User 2 Rating: {movie.user2_rating}")

        st.write(f"Match Score: {movie.score:.2f}/5")

        st.progress(float(movie.score / 5))

        st.divider()

    st.subheader("Recommendation Summary")

    st.dataframe(
        results[
            [
                "title",
                "genre",
                "user1_rating",
                "user2_rating",
                "score"
            ]
        ],
        hide_index=True
    )