from fastapi import FastAPI

app = FastAPI(
    title="DevFlow API",
    description="Developer Productivity & Burnout Analytics",
    version="0.1.0"
)

@app.get("/")
def health_check():
    return {"status": "DevFlow backend running"}
