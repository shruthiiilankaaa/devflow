import pandas as pd


def detect_peak_productivity(hourly_df: pd.DataFrame, top_k: int = 2):
    """
    Identify peak productivity hours based on commit frequency.
    """
    if hourly_df.empty:
        return {
            "peak_hours": [],
            "message": "Not enough data to determine productivity patterns."
        }

    # Sort hours by commit count (descending)
    sorted_hours = hourly_df.sort_values(
        by="commit_count", ascending=False
    )

    top_hours = sorted_hours.head(top_k)["hour"].tolist()

    readable_hours = [f"{h:02d}:00–{(h+1)%24:02d}:00" for h in top_hours]

    return {
        "peak_hours": readable_hours,
        "confidence_score": round(
            sorted_hours["commit_count"].head(top_k).sum()
            / sorted_hours["commit_count"].sum(),
            2
        )
    }
