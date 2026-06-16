from fastapi import FastAPI
from backend.interview_router import router as interview_router
from backend.sessions import router as sessions_router
from backend.agents_router import router as agents_router

app = FastAPI(title="AI Interview Coach API")


app.include_router(interview_router, prefix="/interview", tags=["Interview"])
app.include_router(sessions_router, prefix="/sessions", tags=["Sessions"])
app.include_router(agents_router, prefix="/agents", tags=["Agents"])

@app.get("/")
def read_root():
    return {"message": "AI Interview Coach Backend is running"}