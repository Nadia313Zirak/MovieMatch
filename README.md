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