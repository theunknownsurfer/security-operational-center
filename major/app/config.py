from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    app_name: str = "SOC Threat Monitoring Platform"
    db_url: str = "sqlite:///./soc.db"
    cpu_threshold: float = 85.0
    memory_threshold: float = 90.0
    suspicious_ports: List[int] = [21, 22, 23, 3389, 4444]
    poll_interval: int = 5
    log_file_path: str = "soc.log"

    class Config:
        env_file = ".env"


settings = Settings()