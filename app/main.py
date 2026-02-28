from fastapi import FastAPI
from app.api.v1.routes.parse_cv import router as cv_router
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings

app = FastAPI(title="CV Parsing API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,   # specific domains
    allow_credentials=True,
    allow_methods=["*"],                      # GET, POST, PUT, DELETE
    allow_headers=["*"],                      # x-api-key, content-type
)

@app.get("/")
def health():
    return {"status": "ok"}
app.include_router(cv_router, prefix="/api/v1")

