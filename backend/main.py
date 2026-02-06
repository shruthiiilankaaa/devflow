from fastapi import FastAPI
from app.services.github_service import fetch_commits
from app.ml.features import normalize_commits, daily_commit_stats, hourly_activity
from app.ml.productivity_model import detect_peak_productivity
from app.ml.burnout_features import burnout_features
from app.ml.dev_dna import generate_dev_dna
from app.ml.trends import weekly_trends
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

@app.get("/insights/productivity")
def productivity_insights():
    token = os.getenv("GITHUB_TOKEN")

    commits = fetch_commits(
        owner="octocat",
        repo="Hello-World",
        token=token
    )

    df = normalize_commits(commits)
    hourly = hourly_activity(df)

    insights = detect_peak_productivity(hourly)

    return {
        "insight": "Peak productivity hours detected",
        "data": insights
    }

@app.get("/insights/burnout")
def burnout_insights():
    token = os.getenv("GITHUB_TOKEN")

    commits = fetch_commits(
        owner="octocat",
        repo="Hello-World",
        token=token
    )

    df = normalize_commits(commits)
    burnout = burnout_features(df)

    return {
        "insight": "Burnout risk signals detected",
        "data": burnout
    }

@app.get("/insights/dev-dna")
def dev_dna():
    token = os.getenv("GITHUB_TOKEN")

    commits = fetch_commits(
        owner="octocat",
        repo="Hello-World",
        token=token
    )

    df = normalize_commits(commits)
    traits = generate_dev_dna(df)

    return {
        "dev_dna": traits
    }

@app.get("/insights/trends")
def trends():
    token = os.getenv("GITHUB_TOKEN")

    commits = fetch_commits(
        owner="octocat",
        repo="Hello-World",
        token=token
    )

    df = normalize_commits(commits)
    trends = weekly_trends(df)

    return trends
