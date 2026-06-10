import os


class Settings:
    PROJECT_NAME: str = "MiniDFS Storage Node"

    NODE_ID: str = os.getenv(
        "NODE_ID",
        "node1"
    )

    STORAGE_DIR: str = os.getenv(
        "STORAGE_DIR",
        "data"
    )

    MASTER_URL: str = os.getenv(
        "MASTER_URL",
        "http://localhost:8000"
    )


settings = Settings()