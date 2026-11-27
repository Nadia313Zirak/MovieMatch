import streamlit as st
import pandas as pd
from recommender import recommend_movies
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

        st.warning(
            "Please rate at least 3 movies per user."
        )

    else:

        st.success("Both users' preferences collected!")

        st.info(
            "Collaborative filtering integration is pending."
        )

        col1, col2 = st.columns(2)

        with col1:
            st.write("User 1 Ratings")

            st.dataframe(pd.DataFrame([
                {
                    "Movie": movie_titles[mid],
                    "Rating": rating
                }
                for mid, rating in user1_ratings.items()
            ]), hide_index=True)

        with col2:
            st.write("User 2 Ratings")

            st.dataframe(pd.DataFrame([
                {
                    "Movie": movie_titles[mid],
                    "Rating": rating
                }
                for mid, rating in user2_ratings.items()
            ]), hide_index=True)