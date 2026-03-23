from fastapi import FastAPI
from dotenv import load_dotenv

from app.routers.expenses import router as expenses_router

load_dotenv()

app = FastAPI(
    title="Expense Tracker API",
    description="A simple expense tracking API",
    version="1.0.0"
)

app.include_router(expenses_router)


@app.get("/")
async def root():
    return {"message": "Welcome to Expense Tracker API"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
