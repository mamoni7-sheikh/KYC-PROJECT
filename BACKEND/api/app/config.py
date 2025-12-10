import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:mamoni@localhost:5433/kycdb"
)

REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://localhost:6379"
)
