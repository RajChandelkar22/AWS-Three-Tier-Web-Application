from fastapi import FastAPI

app = FastAPI(
    title="CloudStack API",
    description="AWS CloudStack Web Application",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to CloudStack!",
        "status": "Application is running",
        "platform": "AWS EC2"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
