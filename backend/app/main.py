from fastapi import FastAPI

app = FastAPI(
    title="SignalPath",
    description="AI-powered production incident investigation platform",
    version="0.1.0"
)


@app.get("/")
async def root():
    return {
        "application": "SignalPath",
        "message": "Welcome to SignalPath"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "signalpath-api"
    }
    