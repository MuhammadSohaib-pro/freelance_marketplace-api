import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    PROJECT_NAME: str = "Freelance Marketplace API"
    DATABASE_URL = os.getenv("DATABASE_URL")
    SECRET_KEY: str = os.getenv("SECRET_KEY")
    TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 10

if not Config.DATABASE_URL or not Config.SECRET_KEY:
    raise RuntimeError("DATABASE_URL and SECRET_KEY must be set in .env")