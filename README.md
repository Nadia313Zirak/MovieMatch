
# MovieMatch

MovieMatch is a group movie recommendation system that helps two people find movies they would both enjoy based on their individual preferences.

The application uses collaborative filtering to predict individual movie ratings and combines those predictions using Average and Least Misery recommendation strategies.

## Team Members

- Shriya Toleti
- Nadia Zirak

## Features

- Search and select movies from the MovieLens dataset.
- Collect independent movie ratings from two users.
- Predict individual preferences using collaborative filtering.
- Average and Least Misery recommendation strategies.
- Filter recommendations by genre.
- Exclude previously rated movies.
- Filter movies with insufficient historical ratings.
- Customize the number of recommendations.
- Display individual predicted ratings and shared recommendation scores.
- Interactive Streamlit interface.
- Individual and group recommendation evaluation.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Matplotlib

## Installation

These commands work on macOS, Linux, and WSL.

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
python -m pip install -r requirements.txt
```

## Dataset Setup

Download and extract the MovieLens 100K dataset:

```bash
mkdir -p data
curl -L https://files.grouplens.org/datasets/movielens/ml-100k.zip -o data/ml-100k.zip
unzip data/ml-100k.zip -d data
rm data/ml-100k.zip
```

The required dataset files should be located at:

```text
data/ml-100k/u.data
data/ml-100k/u.item
```

The dataset is not included in the GitHub repository and must be downloaded before running the application.

## Running the Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal, usually http://localhost:8501.

1. Each user selects at least three movies they have watched.
2. Each user provides ratings from 1 to 5.
3. Select a preferred genre or All genres.
4. Choose Average or Least Misery.
5. Select the desired number of recommendations.
6. Click Find Our Movies.
7. View the recommended movies, individual predicted ratings, and shared recommendation scores.

The application excludes movies that either user has already rated.

## Dataset Analysis

The MovieLens 100K dataset contains:

- 100,000 movie ratings
- 943 users
- 1,682 movies
- Ratings ranging from 1 to 5
- 19 genre categories, including unknown

Dataset exploration produced the following findings:

| Statistic | Result |
| --- | ---: |
| Average movie rating | 3.53 |
| Missing values in ratings table | 0 |
| Duplicate user-movie pairs | 0 |
| Ratings outside the 1-5 range | 0 |
| Most-rated movie | Star Wars (1977) |
| Ratings for most-rated movie | 583 |

### Rating Distribution

![Rating Distribution](charts/rating_distribution.png)

### Most Rated Movies

![Most Rated Movies](charts/most_rated_movies.png)

To reproduce the dataset analysis:

```bash
python analyze_data.py
```

The analysis script saves the dataset visualizations in the charts directory.

## Methodology

### Collaborative Filtering

The system uses user-based collaborative filtering to predict individual movie preferences.

The model compares each person's ratings with historical MovieLens users' ratings on movies they have in common.

Cosine similarity is used to measure similarities between users. The model gives greater weight to users with similar ratings and more movies in common.

Individual movie predictions are generated using similarity-weighted ratings. When usable neighbor information is unavailable for a movie, the model falls back to the movie's average rating.

Movies with fewer than 10 historical ratings are excluded from the application's recommendations.

### Average Strategy

The Average strategy calculates the mean of both users' predicted ratings to prioritize overall group satisfaction.

Formula:

Group Score = (User 1 Rating + User 2 Rating) / 2

### Least Misery Strategy

The Least Misery strategy uses the lower of the two predicted ratings to prioritize the satisfaction of the less satisfied user.

Formula:

Group Score = min(User 1 Rating, User 2 Rating)

## Evaluation

### Individual Rating Prediction

The dataset was divided into approximately 80% training data and 20% testing data.

- Training ratings: 80,000
- Testing ratings: 20,000

The collaborative filtering model was compared against a movie-average baseline using Mean Absolute Error (MAE) and Root Mean Squared Error (RMSE).

Lower values indicate better prediction accuracy.

| Model | MAE | RMSE |
| --- | ---: | ---: |
| Movie-average baseline | 0.8186 | 1.0269 |
| Collaborative filtering | **0.8169** | **1.0247** |

The collaborative filtering model achieved slightly lower prediction errors than the movie-average baseline on both metrics.

To reproduce the individual model evaluation:

```bash
OPENBLAS_NUM_THREADS=1 python evaluate_rating_model.py
```

### Group Recommendation Evaluation

The Average and Least Misery recommendation strategies were evaluated using actual held-out MovieLens ratings.

Experimental setup:

- User predictions generated: 943
- Eligible movies: 1,089
- User pairs evaluated: 50
- Minimum common held-out movies per pair: 5
- Recommendations per strategy: 3
- Random seed: 42

Recommendations were ranked using predicted ratings and evaluated using actual held-out ratings.

The following evaluation metrics were used:

- Average satisfaction: Average of both users' actual ratings.
- Minimum satisfaction: Lower actual rating for each recommended movie, averaged across recommendations.
- Rating difference: Average absolute difference between the two users' actual ratings.

Higher average and minimum satisfaction scores are preferred, while a lower rating difference indicates more balanced satisfaction.

### Group Evaluation Results

| Strategy | Average Satisfaction | Minimum Satisfaction | Rating Difference |
| --- | ---: | ---: | ---: |
| Average | 4.1367 | 3.7067 | 0.8600 |
| Least Misery | 4.1367 | 3.7067 | 0.8600 |

Both strategies achieved identical aggregate evaluation results in this experiment. Neither strategy outperformed the other on the selected user pairs.

Controlled tests demonstrated that the strategies can produce different recommendation rankings and satisfaction outcomes when users have conflicting preferences.

![Group Strategy Comparison](charts/group_strategy_comparison.png)

To reproduce the group evaluation:

```bash
python evaluate_group_model.py
```

### Controlled Strategy Comparison

An additional controlled experiment using sample ratings demonstrated the differences between the two strategies.

| Strategy | Average Satisfaction | Minimum Satisfaction | Rating Difference |
| --- | ---: | ---: | ---: |
| Average | 4.25 | 3.50 | 1.50 |
| Least Misery | 4.00 | 4.00 | 0.00 |

In this controlled example, Average achieved higher overall satisfaction, while Least Misery achieved higher minimum satisfaction and a smaller difference between the users' ratings.

These results are from simulated test ratings rather than the held-out MovieLens experiment.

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
- Previously rated movie exclusion
- Genre filtering
- Recommendation limits
- Empty recommendation results
- Missing predictions
- Evaluation metrics
- Different strategy outcomes

All recommendation and evaluation tests passed.

To run the tests without opening Matplotlib windows:

```bash
MPLBACKEND=Agg python test_recommender.py
MPLBACKEND=Agg python test_evaluation.py
```

Matplotlib may display a warning because the Agg backend disables interactive chart windows.

Run the final group evaluation again after running the evaluation tests to regenerate the final comparison graph:

```bash
python evaluate_group_model.py
```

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

- MovieLens 100K contains older movies and does not include recent movie releases.
- Predictions may be less personalized when users provide only a few movie ratings.
- Collaborative filtering achieved only a small improvement over the movie-average baseline.
- The group evaluation was limited to 50 user pairs with common held-out movies.
- The evaluation does not measure satisfaction across the entire movie catalog.
- The selected user pairs may not represent all MovieLens users.
- Filtering movies with fewer than 10 historical ratings may exclude less popular movies.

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
- Implemented genre filtering and previously rated movie exclusion.
- Developed group recommendation tests.
- Implemented group evaluation metrics and experiments.
- Generated the group strategy comparison graph.
- Integrated and tested the recommendation components.

### Nadia Zirak

- Explored and analyzed the MovieLens dataset.
- Developed the collaborative filtering model.
- Generated individual movie rating predictions.
- Evaluated individual prediction accuracy.
- Created dataset visualizations.
- Integrated the prediction model into the Streamlit interface.

Both team members contributed to the integration, documentation, testing, and completion of the project.

## Conclusion

MovieMatch demonstrates how individual movie preferences can be combined to generate recommendations for two users.

The collaborative filtering model achieved slightly better prediction accuracy than the movie-average baseline.

Although Average and Least Misery achieved identical aggregate results in the held-out group evaluation, controlled experiments demonstrated their different approaches to balancing user preferences.

The completed application provides an interactive way for two users to explore shared movie recommendations.

## References and External Resources

- GroupLens Research, University of Minnesota:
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
