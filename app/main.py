from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.inspect import router as inspect_router
from app.api.v1.messenger import router as messenger_router
from app.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="Cloud backend for code inspection, sandbox analysis, and threat evaluation.",
    debug=settings.DEBUG,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.ALLOWED_ORIGINS == ["*"] else settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check() -> dict:
    return {
        "status": "ok",
        "service": settings.APP_NAME,
        "debug": settings.DEBUG,
    }


app.include_router(inspect_router, prefix="/api/v1")
app.include_router(messenger_router, prefix="/api/v1")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host=settings.HOST, port=settings.PORT, reload=settings.DEBUG)
