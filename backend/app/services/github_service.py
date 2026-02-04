import requests
from datetime import datetime

GITHUB_API_BASE = "https://api.github.com"


def fetch_commits(owner: str, repo: str, token: str, per_page: int = 100):
    """
    Fetch commits from a GitHub repository.
    """
    url = f"{GITHUB_API_BASE}/repos/{owner}/{repo}/commits"

    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json"
    }

    params = {"per_page": per_page}

    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()

    commits = []

    for item in response.json():
        commit = item["commit"]
        stats = item.get("stats", {})

        commits.append({
            "sha": item["sha"],
            "author": commit["author"]["name"] if commit["author"] else None,
            "date": commit["author"]["date"],
            "message": commit["message"],
            "additions": stats.get("additions", 0),
            "deletions": stats.get("deletions", 0),
        })

    return commits
