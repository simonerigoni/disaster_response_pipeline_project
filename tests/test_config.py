"""Unit tests of the config module."""

import runpy

import pytest

from src import config


def test_config_paths():
    assert config.PROJECT_NAME == "disaster_response_pipeline_project"
    assert config.DATA_FOLDER == "data/"
    assert config.CATEGORIES_FILENAME.endswith("disaster_categories.csv")
    assert config.MESSAGES_FILENAME.endswith("disaster_messages.csv")
    assert config.DATABASE_FILENAME.endswith("db.sqlite3")
    assert config.TABLE_NAME


# Printed by `python -m src.config`, in definition order.
CONSTANTS = [
    "PROJECT_NAME",
    "DATA_FOLDER",
    "IMAGES_FOLDER",
    "CATEGORIES_FILENAME",
    "MESSAGES_FILENAME",
    "DATABASE_FILENAME",
    "TABLE_NAME",
    "MODEL_PICKLE_FILENAME",
    "DEFAULT_TEST_MESSAGE",
]


def test_python_dash_m_prints_constants(capsys: pytest.CaptureFixture[str]) -> None:
    """python -m src.config prints each constant's name and value."""
    namespace = runpy.run_module("src.config", run_name="__main__")
    lines = capsys.readouterr().out.splitlines()
    expected = ["Config"] + [f"{name} = {namespace[name]!r}" for name in CONSTANTS]
    assert lines == expected
