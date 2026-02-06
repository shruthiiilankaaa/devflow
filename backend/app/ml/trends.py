import pandas as pd
from datetime import timedelta


def weekly_trends(df: pd.DataFrame) -> dict:
    if df.empty:
        return {"message": "Not enough data for trend analysis"}

    df = df.sort_values("date")
    latest_date = df["date"].max()

    last_week_start = latest_date - timedelta(days=7)
    prev_week_start = latest_date - timedelta(days=14)

    last_week = df[df["date"] >= last_week_start]
    prev_week = df[(df["date"] >= prev_week_start) & (df["date"] < last_week_start)]

    def late_ratio(data):
        if data.empty:
            return 0
        late = data[(data["hour"] >= 20) | (data["hour"] <= 5)]
        return late.shape[0] / data.shape[0]

    last_late = late_ratio(last_week)
    prev_late = late_ratio(prev_week)

    change_pct = (
        round(((last_late - prev_late) / prev_late) * 100, 1)
        if prev_late > 0 else 0
    )

    alert = None
    if change_pct > 25:
        alert = "Late-night work is increasing significantly."

    return {
        "late_night_change_pct": change_pct,
        "alert": alert
    }
