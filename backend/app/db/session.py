from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.engine import Engine

from app.core.config import settings


def _build_url(host: str, port: int, name: str, user: str, password: str) -> URL:
    return URL.create(
        drivername="postgresql+psycopg",
        username=user,
        password=password,
        host=host,
        port=port,
        database=name,
    )


def create_monitored_engine() -> Engine:
    """Engine for the database DBDoctor observes (read-only monitoring account)."""
    url = _build_url(
        settings.monitored_db_host,
        settings.monitored_db_port,
        settings.monitored_db_name,
        settings.monitored_db_user,
        settings.monitored_db_password,
    )
    return create_engine(url, pool_pre_ping=True, pool_size=2, max_overflow=0)


def create_metadata_engine() -> Engine:
    """Engine for DBDoctor's own history database."""
    url = _build_url(
        settings.metadata_db_host,
        settings.metadata_db_port,
        settings.metadata_db_name,
        settings.metadata_db_user,
        settings.metadata_db_password,
    )
    return create_engine(url, pool_pre_ping=True, pool_size=5, max_overflow=5)


monitored_engine = create_monitored_engine()
metadata_engine = create_metadata_engine()


def check_connection(engine: Engine) -> bool:
    """Run a trivial query to confirm the database is reachable."""
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    return True