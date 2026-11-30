# MovieMatch


MovieMatch is a group movie recommendation system that helps
two people find movies they would both enjoy based on their
individual preferences.

## Team Members

- Shriya Toleti
- Nadia Zirak

## Features

- Search and select movies from the MovieLens dataset.
- Collect independent movie ratings from two users.
- Average and Least Misery recommendation strategies.
- Filter recommendations by genre.
- Exclude previously watched movies.
- Customize the number of recommendations.
- Compare recommendation strategies using evaluation metrics.
- Interactive Streamlit interface.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Matplotlib

## Installation

Clone the repository:

```bash
git clone https://github.com/Nadia313Zirak/MovieMatch.git
cd MovieMatch
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Dataset Setup

Download the MovieLens 100K dataset:

```bash
mkdir -p data
curl -L https://files.grouplens.org/datasets/movielens/ml-100k.zip -o data/ml-100k.zip
unzip data/ml-100k.zip -d data
rm data/ml-100k.zip
```

The dataset contains 100,000 ratings from 943 users
across 1,682 movies.

## Running the Application

MovieMatch is a movie recommender for two people. Each person rates at least three movies they have watched. The app predicts how each person would rate other movies and recommends titles they might both enjoy. Users can filter by genre and choose how many recommendations to see.

## Group Members

- **Nadia Zirak** — Explored the MovieLens dataset, created visualizations, built and evaluated the collaborative filtering model, and connected it to Streamlit.
- **Shriya Toleti** — Built the Streamlit interface, implemented the group recommendation strategies, and wrote the group recommendation and evaluation tests.

## How to Run

### 1. Install dependencies

Open a terminal in the cloned or downloaded repository. These commands work on macOS, Linux, and WSL.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 2. Download the dataset

Download and extract [MovieLens 100K](https://grouplens.org/datasets/movielens/100k/). Inside the repository, place `u.data` and `u.item` at these paths:

```text
data/ml-100k/u.data
data/ml-100k/u.item
```

### 3. Launch the app

```bash
python -m streamlit run app.py
```


Open http://localhost:8501 in your browser.

Each user selects and rates at least three movies.
Choose a genre, recommendation strategy, and number
of recommendations, then click Find Our Movies.

## Recommendation Strategies

### Average Strategy

Calculates the average of both users' predicted ratings
to maximize overall group satisfaction.

### Least Misery Strategy

Uses the lower of the two predicted ratings to prioritize
the satisfaction of the less satisfied user.

## Evaluation

The recommendation strategies are compared using:

- Average satisfaction
- Minimum satisfaction
- Rating difference between users

## Testing

Run the recommendation tests:

```bash
python test_recommender.py
```

Run the evaluation tests and comparison graphs:

```bash
python test_evaluation.py
```

## Project Structure

- app.py: Interactive Streamlit interface
- recommender.py: Group recommendation algorithms
- data_loader.py: MovieLens dataset loading
- evaluation.py: Evaluation metrics and visualization
- test_recommender.py: Recommendation tests
- test_evaluation.py: Evaluation tests
- requirements.txt: Project dependencies

## Current Development Status

The group recommendation algorithms, interface, and
evaluation framework have been implemented.

The application currently uses simulated predictions
for testing. Collaborative filtering integration and
evaluation using held-out actual ratings are pending.

## References

- GroupLens MovieLens 100K Dataset:
  https://grouplens.org/datasets/movielens/100k/
- Streamlit Documentation:
  https://docs.streamlit.io/
- Pandas Documentation:
  https://pandas.pydata.org/docs/
- Scikit-learn Documentation:
  https://scikit-learn.org/
- Matplotlib Documentation:
  https://matplotlib.org/
Open the local URL printed in the terminal. Select and rate at least three movies for each person, choose a genre and strategy, then click **Find Our Movies**. The app excludes movies either person already rated.

## What We Built

We used user-based collaborative filtering to predict individual ratings. The model compares each person’s ratings with MovieLens users’ ratings on movies they have in common. It gives more weight to users with similar ratings and more movies in common. When it cannot find ratings from similar users for a movie, it falls back to that movie’s average rating.

We compared two ways to rank shared recommendations:

- **Average** ranks movies by the mean of the two predicted ratings.
- **Least Misery** ranks movies by the lower of the two predicted ratings.

## Results

The dataset contains **100,000 ratings from 943 users across 1,682 movies**. The average rating was **3.53 out of 5**. We found zero missing values in the ratings table, zero duplicate user–movie pairs, and zero ratings outside the 1–5 range. *Star Wars (1977)* was the most-rated movie, with 583 ratings.

[Rating distribution](charts/rating_distribution.png) · [Ten most-rated movies](charts/most_rated_movies.png)

We trained the model on **80,000 ratings** and evaluated it on **20,000 held-out ratings**. Lower values are better for both metrics.

| Method | MAE | RMSE |
|---|---:|---:|
| Movie-average baseline | 0.8186 | 1.0269 |
| Collaborative filtering | **0.8169** | **1.0247** |

The collaborative filtering model improved slightly over the baseline on both metrics. In an app demo with the same ratings and the Action filter, **Average** ranked *The Godfather (1972)* first with a shared score of **4.43 out of 5**, while **Least Misery** ranked *Star Wars (1977)* first.

### Reproduce the analysis and tests

```bash
python analyze_data.py
OPENBLAS_NUM_THREADS=1 python evaluate_rating_model.py
MPLBACKEND=Agg python test_recommender.py
MPLBACKEND=Agg python test_evaluation.py
```

The analysis script saves both charts in `charts/`. Both test scripts passed. The evaluation test may print a Matplotlib warning because `MPLBACKEND=Agg` disables chart windows.

## External Resources

- GroupLens Research, University of Minnesota. [MovieLens 100K dataset](https://grouplens.org/datasets/movielens/100k/).
- [pandas](https://pandas.pydata.org/) for loading and processing data.
- [NumPy](https://numpy.org/) for similarity calculations and rating predictions.
- [Matplotlib](https://matplotlib.org/) for charts.
- [Streamlit](https://streamlit.io/) for the interactive app.
