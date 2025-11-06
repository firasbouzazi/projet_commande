"""Configuration loading utilities."""
import yaml


def load_config(path: str = "config/config.yaml") -> dict:
    with open(path, "r") as f:
        return yaml.safe_load(f)


def load_db_sources(path: str = "config/db_sources.yaml") -> dict:
    with open(path, "r") as f:
        return yaml.safe_load(f)
