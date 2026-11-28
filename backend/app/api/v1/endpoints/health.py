from fastapi import APIRouter

from app.db.session import check_connection, monitored_engine, metadata_engine

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict:
    """Confirms the API process is running."""
    return {"status": "ok"}


@router.get("/health/db")
def health_db() -> dict:
    """Confirms both the monitored and metadata databases are reachable."""
    monitored_ok = check_connection(monitored_engine)
    metadata_ok = check_connection(metadata_engine)
    return {
        "status": "ok" if monitored_ok and metadata_ok else "error",
        "monitored_database": monitored_ok,
        "metadata_database": metadata_ok,
    }