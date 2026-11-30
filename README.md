
# MovieMatch


MovieMatch is a group movie recommendation system that helps
two people find movies they would both enjoy based on their
individual preferences using collaborative filtering and
group recommendation strategies.

## Team Members

- Shriya Toleti
- Nadia Zirak

## Features

- Search and select movies from the MovieLens dataset.
- Collect independent movie ratings from two users.
- Predict individual movie preferences using collaborative filtering.
- Average and Least Misery recommendation strategies.
- Filter recommendations by genre.
- Exclude previously rated movies.
- Filter movies with insufficient historical ratings.
- Customize the number of recommendations.
- Display individual predicted ratings and shared recommendation scores.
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

The dataset contains:

- 100,000 movie ratings
- 943 users
- 1,682 movies
- Ratings ranging from 1 to 5

The dataset is not included in the GitHub repository and must
be downloaded before running the application.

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

1. Each user selects at least three movies.
2. Each user provides ratings from 1 to 5.
3. Select a preferred genre or All genres.
4. Choose Average or Least Misery.
5. Select the number of recommendations.
6. Click Find Our Movies.
7. View the recommended movies and predicted ratings.

## Collaborative Filtering

The system uses user-based collaborative filtering to predict
individual movie preferences.

Cosine similarity is used to compare a user's ratings with
historical users in the MovieLens dataset. Predictions are
generated using similarity-weighted movie ratings.

Movie-average ratings are used as a fallback when sufficient
neighbor information is unavailable.

Movies with fewer than 10 historical ratings are excluded
from the application's recommendations.

## Group Recommendation Strategies

### Average Strategy

Calculates the average of both users' predicted ratings
to prioritize overall group satisfaction.

Formula:

Group Score = (User 1 Rating + User 2 Rating) / 2

### Least Misery Strategy

Uses the lower of the two predicted ratings to prioritize
the satisfaction of the less satisfied user.

Formula:

Group Score = min(User 1 Rating, User 2 Rating)

## Evaluation

### Individual Rating Prediction

The dataset was divided into approximately 80% training
data and 20% testing data.

- Training ratings: 80,000
- Testing ratings: 20,000

The collaborative filtering model was compared against
a movie-average baseline using Mean Absolute Error (MAE)
and Root Mean Squared Error (RMSE).

| Model | MAE | RMSE |
| --- | ---: | ---: |
| Movie-average baseline | 0.8186 | 1.0269 |
| Collaborative filtering | 0.8169 | 1.0247 |

The collaborative filtering model achieved slightly lower
prediction errors than the movie-average baseline.

Run the individual model evaluation:

```bash
python evaluate_rating_model.py
```

### Group Recommendation Evaluation

The group recommendation strategies were evaluated using
actual held-out MovieLens ratings.

Experimental setup:

- User predictions generated: 943
- Eligible movies: 1,089
- User pairs evaluated: 50
- Minimum common held-out movies per pair: 5
- Recommendations per strategy: 3
- Random seed: 42

The following metrics were used:

- Average satisfaction: Average of both users' actual ratings.
- Minimum satisfaction: Lower actual rating for each recommended movie, averaged across recommendations.
- Rating difference: Average absolute difference between the two users' actual ratings.

### Group Evaluation Results

| Strategy | Average Satisfaction | Minimum Satisfaction | Rating Difference |
| --- | ---: | ---: | ---: |
| Average | 4.1367 | 3.7067 | 0.8600 |
| Least Misery | 4.1367 | 3.7067 | 0.8600 |

Both strategies achieved identical aggregate evaluation
results in this experiment. Neither strategy outperformed
the other on the selected user pairs.

Controlled tests demonstrated that the strategies can
produce different recommendation rankings and satisfaction
outcomes when users have conflicting preferences.

![Group Strategy Comparison](charts/group_strategy_comparison.png)

Run the group evaluation:

```bash
python evaluate_group_model.py
```

## Data Visualization

### Rating Distribution

![Rating Distribution](charts/rating_distribution.png)

### Most Rated Movies

![Most Rated Movies](charts/most_rated_movies.png)

## Testing

Run the recommendation tests:

```bash
python test_recommender.py
```

Run the evaluation tests:

```bash
python test_evaluation.py
```

The tests cover:

- Average recommendation strategy
- Least Misery recommendation strategy
- Watched movie exclusion
- Genre filtering
- Recommendation limits
- Empty recommendation results
- Missing predictions
- Evaluation metrics
- Different strategy outcomes

All recommendation and evaluation tests passed.

Run the final group evaluation again after running the
evaluation tests to regenerate the final comparison graph.

## Project Structure

- app.py: Interactive Streamlit interface
- recommender.py: Group recommendation algorithms
- rating_model.py: Collaborative filtering prediction model
- data_loader.py: MovieLens dataset loading
- analyze_data.py: Dataset exploration and visualization
- evaluation.py: Evaluation metrics and visualization
- evaluate_rating_model.py: Individual model evaluation
- evaluate_group_model.py: Group recommendation evaluation
- test_recommender.py: Recommendation tests
- test_evaluation.py: Evaluation tests
- requirements.txt: Project dependencies
- charts/: Generated evaluation and dataset visualizations
- data/: Locally downloaded MovieLens dataset
- README.md: Project documentation

## Limitations

- MovieLens 100K contains older movies and does not include
  recent movie releases.
- Predictions may be less personalized when users provide
  only a few movie ratings.
- Collaborative filtering achieved only a small improvement
  over the movie-average baseline.
- The group evaluation was limited to 50 user pairs with
  common held-out movies.
- The evaluation does not measure satisfaction across the
  entire movie catalog.
- Filtering movies with fewer than 10 historical ratings
  may exclude less popular movies.

## Future Improvements

- Support groups with more than two users.
- Use larger and more recent movie datasets.
- Improve personalization using additional user ratings.
- Explore alternative collaborative filtering techniques.
- Evaluate additional group recommendation strategies.
- Conduct larger group recommendation experiments.

## Team Contributions

### Shriya Toleti

- Implemented Average and Least Misery recommendation strategies.
- Developed the initial Streamlit interface.
- Implemented genre filtering and watched movie exclusion.
- Developed group recommendation tests.
- Implemented group evaluation metrics and experiments.
- Integrated and tested the recommendation components.

### Nadia Zirak

- Explored and analyzed the MovieLens dataset.
- Developed the collaborative filtering model.
- Generated individual movie rating predictions.
- Evaluated individual prediction accuracy.
- Created dataset visualizations.
- Integrated the prediction model into the Streamlit interface.

## Project Status

The collaborative filtering model, group recommendation
strategies, interactive interface, and evaluation framework
have been implemented and tested.

## References

- GroupLens MovieLens 100K Dataset:
  https://grouplens.org/datasets/movielens/100k/

- Streamlit Documentation:
  https://docs.streamlit.io/

- Pandas Documentation:
  https://pandas.pydata.org/docs/

- NumPy Documentation:
  https://numpy.org/doc/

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
