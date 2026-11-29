from fastapi import FastAPI

app = FastAPI(
    title="UrbanPulse AI",
    description="AI-powered Urban Incident Management System",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "UrbanPulse AI Backend Running!",
        "status": "success"
    }