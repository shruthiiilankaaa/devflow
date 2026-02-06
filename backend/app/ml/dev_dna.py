import pandas as pd


def generate_dev_dna(df: pd.DataFrame) -> list:
    traits = []

    if df.empty:
        return ["Insufficient Data"]

    # ---------- Time-based trait ----------
    night_commits = df[(df["hour"] >= 20) | (df["hour"] <= 5)].shape[0]
    day_commits = df[(df["hour"] >= 9) & (df["hour"] <= 17)].shape[0]

    if night_commits > day_commits:
        traits.append("Night Owl 🦉")
    else:
        traits.append("Early Bird 🌅")

    # ---------- Focus trait ----------
    avg_commit_size = df["commit_size"].mean()
    commits_per_day = df.groupby("day").size().mean()

    if avg_commit_size >= 10 and commits_per_day <= 3:
        traits.append("Deep Focus 🧠")

    # ---------- Work rhythm ----------
    variance = df.groupby("day").size().var()

    if variance and variance > 5:
        traits.append("Bursty ⚡")
    else:
        traits.append("Consistent 🧘")

    return traits
