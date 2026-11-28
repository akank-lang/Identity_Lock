from fastapi import FastAPI

app = FastAPI(
    title="Identity Lock API",
    description="AI-Based Face Usage Auditing System",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Identity Lock API",
        "status": "Backend is running successfully"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "Identity Lock"
    }