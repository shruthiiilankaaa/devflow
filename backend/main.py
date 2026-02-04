from fastapi import FastAPI
from app.services.github_service import fetch_commits
from app.ml.features import normalize_commits, daily_commit_stats, hourly_activity
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(title="DevFlow API")

@app.get("/")
def health_check():
    return {"status": "DevFlow backend running"}

@app.get("/test/features")
def test_features():
    token = os.getenv("GITHUB_TOKEN")
    commits = fetch_commits(
        owner="octocat",
        repo="Hello-World",
        token=token
    )

    df = normalize_commits(commits)
    daily = daily_commit_stats(df)
    hourly = hourly_activity(df)

    return {
        "daily_sample": daily.head().to_dict(orient="records"),
        "hourly_sample": hourly.to_dict(orient="records")
    }
