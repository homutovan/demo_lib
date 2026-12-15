from functools import lru_cache
from pathlib import Path
import tomllib

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"
PYPROJECT_FILE = BASE_DIR / "pyproject.toml"


def get_value_from_pyproject(key: str) -> str:
    """"""
    if not PYPROJECT_FILE.exists():
        raise FileNotFoundError(
            f"pyproject.toml not found at {PYPROJECT_FILE}"
        )

    with PYPROJECT_FILE.open("rb") as f:
        data = tomllib.load(f)
        return data.get("project", {})[key]


def get_app_name_from_pyproject() -> str:
    """"""
    try:
        return get_value_from_pyproject("name")
    except Exception:
        return "Some AI Service"


def get_version_from_pyproject() -> str:
    """"""
    try:
        return get_value_from_pyproject("version")
    except Exception:
        return "0.0.0"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    SERVICE_NAME: str = Field(
        default_factory=get_app_name_from_pyproject,
        description="Service name",
    )

    SERVICE_VERSION: str = Field(
        default_factory=get_version_from_pyproject,
        description="Service version",
    )

    HOST: str = Field(
        default="0.0.0.0",
        description="host",
    )

    PORT: int = Field(
        default=8000,
        ge=1024,
        le=65535,
        description="port",
    )

    DATABASE_HOST: str = Field(description="DB connection host")
    DATABASE_PORT: int = Field(description="DB connection port")
    DATABASE_NAME: str = Field(description="DB name")
    DATABASE_USER: str = Field(description="DB user")
    DATABASE_PASSWORD: str = Field(description="DB user password")

    @property
    def database_url_async(self) -> str:
        """"""
        ASYNC_PG_URL_TEMPLATE = "postgresql+asyncpg://{user}:{password}@{host}:{port}/{name}"

        return ASYNC_PG_URL_TEMPLATE.format(
            user=self.DATABASE_USER,
            password=self.DATABASE_PASSWORD,
            host=self.DATABASE_HOST,
            port=self.DATABASE_PORT,
            name=self.DATABASE_NAME,
        )

    @property
    def database_url_sync(self) -> str:
        """"""
        SYNC_PG_URL_TEMPLATE = "postgresql://{user}:{password}@{host}:{port}/{name}"

        return SYNC_PG_URL_TEMPLATE.format(
            user=self.DATABASE_USER,
            password=self.DATABASE_PASSWORD,
            host=self.DATABASE_HOST,
            port=self.DATABASE_PORT,
            name=self.DATABASE_NAME,
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()


settings = get_settings()