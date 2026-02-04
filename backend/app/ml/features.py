import pandas as pd


def normalize_commits(commits: list) -> pd.DataFrame:
    """
    Convert raw commit JSON into a clean DataFrame.
    """
    df = pd.DataFrame(commits)

    # Parse datetime
    df["date"] = pd.to_datetime(df["date"])
    df["day"] = df["date"].dt.date
    df["hour"] = df["date"].dt.hour
    df["weekday"] = df["date"].dt.weekday  # Monday = 0

    # Commit size
    df["commit_size"] = df["additions"] + df["deletions"]

    return df


def daily_commit_stats(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate commits per day.
    """
    daily = df.groupby("day").agg(
        commits_per_day=("sha", "count"),
        avg_commit_size=("commit_size", "mean"),
    ).reset_index()

    return daily


def hourly_activity(df: pd.DataFrame) -> pd.DataFrame:
    """
    Commits per hour of day.
    """
    hourly = df.groupby("hour").size().reset_index(name="commit_count")
    return hourly
