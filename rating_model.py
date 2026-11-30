import numpy as np


class RatingModel:
    def __init__(self, ratings):
        self.user_movie = ratings.pivot(
            index="user_id", columns="movie_id", values="rating"
        )
        self.movie_averages = self.user_movie.mean()
        self.values = self.user_movie.fillna(0).to_numpy(dtype=float)
        self.rated = self.values > 0

    def predict(self, user_ratings, *, exclude_user_id=None):

        known = {
            movie_id: rating
            for movie_id, rating in user_ratings.items()
            if movie_id in self.user_movie.columns
        }

        predictions = self.movie_averages.copy()

        if known:
            positions = self.user_movie.columns.get_indexer(list(known))
            scores = np.array(list(known.values()), dtype=float)
            neighbor_ratings = self.values[:, positions]
            overlap = self.rated[:, positions]

            # Compute cosine similarity using only movies both users rated.
            dot_products = neighbor_ratings @ scores
            neighbor_norms = np.linalg.norm(neighbor_ratings, axis=1)
            profile_norms = np.linalg.norm(overlap * scores, axis=1)
            denominators = neighbor_norms * profile_norms

            similarities = np.divide(
                dot_products,
                denominators,
                out=np.zeros_like(dot_products),
                where=denominators > 0,
            )


            shared_counts = overlap.sum(axis=1)
            similarities *= shared_counts / (shared_counts + 5)

            if exclude_user_id is not None:
                similarities[self.user_movie.index == exclude_user_id] = 0

            weighted_ratings = similarities @ self.values
            total_weights = similarities @ self.rated
            predictions.iloc[:] = np.divide(
                weighted_ratings,
                total_weights,
                out=predictions.to_numpy(copy=True),
                where=total_weights > 0,
            )

        return predictions.drop(index=list(known)).clip(1, 5).to_dict()