import os


class Settings:
    PROJECT_NAME: str = "MiniDFS Master Server"

    MONGO_URL: str = os.getenv(
        "MONGO_URL",
        "mongodb://localhost:27017"
    )

    DATABASE_NAME: str = os.getenv(
        "DATABASE_NAME",
        "minidfs"
    )


settings = Settings()