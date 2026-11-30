import streamlit as st

from data_loader import GENRES, load_movies, load_ratings
from rating_model import RatingModel
from recommender import generate_group_recommendations


st.set_page_config(
    page_title="MovieMatch",
    page_icon="🍿",
    layout="wide",
)


@st.cache_data
def get_movies():
    return load_movies()


@st.cache_resource
def get_rating_model():
    return RatingModel(load_ratings())


def collect_ratings(user, movie_titles):
    selected_movies = st.multiselect(
        "Search for movies you have watched",
        options=list(movie_titles),
        format_func=lambda movie_id: movie_titles[movie_id],
        key=f"{user}_movies",
    )

    ratings = {}
    for movie_id in selected_movies:
        ratings[movie_id] = st.slider(
            movie_titles[movie_id],
            min_value=1,
            max_value=5,
            value=3,
            key=f"{user}_{movie_id}",
        )

    return ratings


def display_recommendations(results):
    st.header("Your Shared Recommendations")

    if results.empty:
        st.warning("No matching movies found. Try another genre.")
        return

    for rank, movie in enumerate(results.itertuples(index=False), start=1):
        st.subheader(f"{rank}. {movie.title}")
        st.write(
            f"User 1 prediction: {movie.user1_rating:.2f}/5 · "
            f"User 2 prediction: {movie.user2_rating:.2f}/5 · "
            f"Shared score: {movie.score:.2f}/5"
        )


st.title("🍿 MovieMatch")
st.subheader("Find the perfect movie for you and your bestie!")

movies = get_movies()
movie_titles = movies.set_index("movie_id")["title"].to_dict()
st.caption(f"Explore {len(movies):,} movies from MovieLens.")

st.header("Tell us what you like")
col1, col2 = st.columns(2)

with col1:
    st.subheader("User 1")
    user1_ratings = collect_ratings("user1", movie_titles)

with col2:
    st.subheader("User 2")
    user2_ratings = collect_ratings("user2", movie_titles)

st.divider()
st.header("Recommendation Settings")

genre = st.selectbox(
    "Select a genre",
    ["All genres"] + sorted(GENRES[1:]),
)

strategy = st.radio(
    "Choose a recommendation strategy",
    ["Average", "Least Misery"],
)

top_n = st.slider(
    "Number of recommendations",
    min_value=1,
    max_value=20,
    value=10,
)

if st.button("Find Our Movies"):
    if len(user1_ratings) < 3 or len(user2_ratings) < 3:
        st.warning("Please rate at least 3 movies per user.")
    else:
        model = get_rating_model()
        user1_predictions = model.predict(user1_ratings)
        user2_predictions = model.predict(user2_ratings)
        rating_counts = load_ratings().groupby("movie_id").size()
        eligible_movies = rating_counts[rating_counts >= 10].index
        candidate_movies = movies[
            movies["movie_id"].isin(eligible_movies)
        ]
        

        method = "average" if strategy == "Average" else "least_misery"
        results = generate_group_recommendations(
            candidate_movies,
            user1_predictions,
            user2_predictions,
            user1_ratings,
            user2_ratings,
            genre=genre,
            method=method,
            top_n=top_n,
        )
        display_recommendations(results)