from dataclasses import dataclass
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]


@dataclass(frozen=True, slots=True)
class AppConfig:
    app_name: str = "8bit Dashboard"
    static_dir: Path = BASE_DIR / "static"


settings = AppConfig()

