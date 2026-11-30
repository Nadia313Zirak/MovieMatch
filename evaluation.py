import matplotlib.pyplot as plt
import pandas as pd
from recommender import recommend_movies


def calculate_metrics(results):

    if results.empty:
        return {
            "average_satisfaction": None,
            "minimum_satisfaction": None,
            "rating_difference": None
        }

    user1 = results["user1_rating"]
    user2 = results["user2_rating"]

    average_satisfaction = ((user1 + user2) / 2).mean()

    minimum_satisfaction = results[
        ["user1_rating", "user2_rating"]
    ].min(axis=1).mean()

    rating_difference = (user1 - user2).abs().mean()

    return {
        "average_satisfaction": average_satisfaction,
        "minimum_satisfaction": minimum_satisfaction,
        "rating_difference": rating_difference
    }


def compare_strategies(movies, top_n=10):

    average_results = recommend_movies(
        movies,
        method="average",
        top_n=top_n
    )

    least_misery_results = recommend_movies(
        movies,
        method="least_misery",
        top_n=top_n
    )

    comparison = pd.DataFrame([
        {
            "strategy": "Average",
            **calculate_metrics(average_results)
        },
        {
            "strategy": "Least Misery",
            **calculate_metrics(least_misery_results)
        }
    ])

    return comparison
def plot_comparison(comparison):
    ax = comparison.set_index("strategy").plot(
        kind="bar", figsize=(10, 6), rot=0
    )

    ax.set_title("Group Recommendation Strategy Comparison")
    ax.set_xlabel("Recommendation Strategy")
    ax.set_ylabel("Rating")
    ax.set_ylim(0, 5)

    plt.legend([
        "Average Satisfaction",
        "Minimum Satisfaction",
        "Rating Difference"
    ])

    plt.tight_layout()

    plt.savefig(
        "charts/group_strategy_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()