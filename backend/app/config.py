import os

def database_url() -> str:
    url = os.getenv("DATABASE_URL", "sqlite:///./ndr.db")
    for prefix in ("postgres://", "postgresql://"):
        if url.startswith(prefix):
            return "postgresql+psycopg://" + url[len(prefix):]
    return url
