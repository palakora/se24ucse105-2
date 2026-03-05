from dataclasses import dataclass


@dataclass
class EnvironmentConfig:
    mode: str = "development"
    debug: bool = True
