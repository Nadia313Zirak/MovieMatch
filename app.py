import streamlit as st
import pandas as pd
from recommender import generate_group_recommendations
from data_loader import load_movies, GENRES


st.set_page_config(
    page_title="MovieMatch",
    page_icon="🍿",
    layout="wide"
)

st.title("🍿 MovieMatch")
st.subheader("Find the perfect movie for you and your bestie!")


# Load MovieLens dataset
@st.cache_data
def get_movies():
    return load_movies()


movies = get_movies()

movie_titles = movies.set_index("movie_id")["title"].to_dict()

st.caption(f"Explore {len(movies):,} movies from MovieLens.")

st.header("Tell us what you like")

col1, col2 = st.columns(2)


# Function to collect individual user ratings
def collect_ratings(user):

    selected_movies = st.multiselect(
        "Search for movies you have watched",
        options=movies["movie_id"].tolist(),
        format_func=lambda movie_id: movie_titles[movie_id],
        key=f"{user}_movies"
    )

    ratings = {}

    for movie_id in selected_movies:

        ratings[movie_id] = st.slider(
            movie_titles[movie_id],
            min_value=1,
            max_value=5,
            value=3,
            key=f"{user}_{movie_id}"
        )

    return ratings
def display_recommendations(results):

    st.header("Your Shared Recommendations")

    if results.empty:
        st.warning("No matching movies found. Try another genre.")
        return

    for rank, movie in enumerate(results.itertuples(), start=1):

        with st.container(border=True):

            st.subheader(f"{rank}. {movie.title}")

            st.caption(" | ".join(movie.genres))

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "User 1 Prediction",
                f"{movie.user1_rating:.2f}/5"
            )

            col2.metric(
                "User 2 Prediction",
                f"{movie.user2_rating:.2f}/5"
            )

            col3.metric(
                "Group Score",
                f"{movie.score:.2f}/5"
            )

            st.progress(float(movie.score / 5))

    st.subheader("Recommendation Summary")

    st.dataframe(
        results[
            ["title", "user1_rating", "user2_rating", "score"]
        ],
        hide_index=True
    )


# User 1
with col1:
    st.subheader("User 1")
    user1_ratings = collect_ratings("user1")


# User 2
with col2:
    st.subheader("User 2")
    user2_ratings = collect_ratings("user2")


# Recommendation settings
st.divider()
st.header("Recommendation Settings")

genre = st.selectbox(
    "Select a genre",
    ["All genres"] + sorted(GENRES[1:])
)

strategy = st.radio(
    "Choose a recommendation strategy",
    ["Average", "Least Misery"]
)

top_n = st.slider(
    "Number of recommendations",
    min_value=1,
    max_value=20,
    value=10
)


# Generate recommendations
if st.button("Find Our Movies"):

    if len(user1_ratings) < 3 or len(user2_ratings) < 3:

        st.warning("Please rate at least 3 movies per user.")

    else:

        st.warning(
            "Demo mode: These are simulated predictions, "
            "not actual collaborative filtering results."
        )

        # Temporary predictions
        user1_predictions = {
            mid: 3.0 + (mid % 5) * 0.5
            for mid in movies["movie_id"]
        }

        user2_predictions = {
            mid: 3.0 + (mid % 4) * 0.5
            for mid in movies["movie_id"]
        }

        # Select recommendation strategy
        if strategy == "Average":
            method = "average"
        else:
            method = "least_misery"

        # Generate recommendations
        results = generate_group_recommendations(
            movies,
            user1_predictions,
            user2_predictions,
            user1_ratings,
            user2_ratings,
            genre=genre,
            method=method,
            top_n=top_n
        )

        display_recommendations(results)