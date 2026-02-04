from fastapi import FastAPI
from app.services.github_service import fetch_commits
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="DevFlow API")

@app.get("/")
def health_check():
    return {"status": "DevFlow backend running"}

@app.get("/test/github")
def test_github():
    token = os.getenv("GITHUB_TOKEN")
    commits = fetch_commits(
        owner="octocat",
        repo="Hello-World",
        token=token
    )
    return {"commit_count": len(commits), "sample": commits[:2]}
