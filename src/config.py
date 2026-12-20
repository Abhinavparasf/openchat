from pathlib import Path
from pydantic import BaseModel, SecretStr, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT = Path(__file__).resolve().parents[1]
ENV_FILE = ROOT / ".env"

class LLMSettings(BaseModel):
    nvidia_api_key: SecretStr
    base_url: str = "https://integrate.api.nvidia.com/v1"
    model: str = "nvidia/nemotron-3.5-super-vl-120b-a12b"
    tempreture: float = Field(0.6, ge=0, le=1)
    max_completion_tokens: int = Field(4096, le=16384)

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_prefix="APP_",
        env_nested_delimiter="__",
        extra="ignore"
    )

    llm: LLMSettings
    max_context_tokens: int = Field(16384, gt=0)

settings = Settings()
