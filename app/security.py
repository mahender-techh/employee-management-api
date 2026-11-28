
import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader

# Load the .env file from the project root
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

# Read the API key from the environment
API_KEY = os.getenv("EMPLOYEE_API_KEY")

# Tell FastAPI to expect the key in the X-API-Key header
api_key_scheme = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


def verify_api_key(
    api_key: str | None = Security(api_key_scheme)
):
    if not API_KEY or api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key"
        )

    return api_key
