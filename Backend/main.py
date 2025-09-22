# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware

# from core.config import settings
# from routers import story_routers, job_routers
# from db.database import create_tables

# create_tables()

# app = FastAPI(
#     title="Choose Your Own Adventure Game API",
#     description="api to generate cool stories",
#     version="0.1.0",
#     docs_url="/docs",
#     redoc_url="/redoc"
# )

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=settings.ALLOWED_ORIGINS,
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"]
# )

# @app.get("/")
# def read_root():
#     return {"message": "Welcome to the Choose Your Own Adventure Game API! Navigate to /docs for the API documentation."}


# app.include_router(story_routers.router,prefix=settings.API_PREFIX)

# app.include_router(job_routers.router,prefix=settings.API_PREFIX)

# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.config import settings
# Be explicit with imports to avoid issues
from routers import story_routers, job_routers
from db.database import create_tables

# Ensure tables are created when the app starts
create_tables()

app = FastAPI(
    title="Choose Your Own Adventure Game API",
    description="API to generate cool stories",
    version="0.1.0"
)

# Add the CORS middleware to handle browser requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# This is the crucial part: including your routers with the API prefix.
# This creates the final paths like /api/stories/create and /api/jobs/{job_id}
app.include_router(story_routers.router, prefix=settings.API_PREFIX)
app.include_router(job_routers.router, prefix=settings.API_PREFIX)

# Optional: A root endpoint to confirm the API is running
@app.get(settings.API_PREFIX)
def read_api_root():
    return {"message": "API is online"}