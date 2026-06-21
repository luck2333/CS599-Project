from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    agent_name: str = os.getenv("EDUFLOW_AGENT_NAME", "EduFlow Agent")
    default_department: str = os.getenv(
        "EDUFLOW_DEFAULT_DEPARTMENT", "教务处综合服务中心"
    )


def load_settings() -> Settings:
    return Settings()
