import pandas as pd


def burnout_features(df: pd.DataFrame) -> dict:
    """
    Generate burnout-related features from commit activity.
    """

    total_commits = len(df)

    if total_commits == 0:
        return {
            "burnout_score": 0.0,
            "details": "Not enough data"
        }

    # Weekend work (Saturday=5, Sunday=6)
    weekend_commits = df[df["weekday"] >= 5].shape[0]
    weekend_ratio = weekend_commits / total_commits

    # Late night commits (after 8pm or before 6am)
    late_commits = df[(df["hour"] >= 20) | (df["hour"] <= 5)].shape[0]
    late_ratio = late_commits / total_commits

    # Commit frequency variance (spikiness)
    daily_counts = df.groupby("day").size()
    frequency_variance = daily_counts.var() if len(daily_counts) > 1 else 0.0

    # Average commit size trend
    avg_commit_size = df["commit_size"].mean()

    # Simple burnout heuristic score (0–1)
    burnout_score = round(
        0.4 * weekend_ratio +
        0.4 * late_ratio +
        0.2 * min(frequency_variance / 10, 1),
        2
    )

    return {
        "burnout_score": burnout_score,
        "signals": {
            "weekend_ratio": round(weekend_ratio, 2),
            "late_work_ratio": round(late_ratio, 2),
            "commit_variance": round(frequency_variance, 2),
            "avg_commit_size": round(avg_commit_size, 2)
        }
    }
