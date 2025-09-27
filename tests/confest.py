# tests/conftest.py
import os
import tempfile
import pytest
from config import config

# Ensure tests use sqlite file-based DB to avoid needing external DB
@pytest.fixture(scope="session", autouse=True)
def configure_test_db(tmp_path_factory):
    # Use a file DB in tmp to avoid polluting project folder
    db_file = tmp_path_factory.mktemp("data").joinpath("test_attendance.db")
    config.DB_TYPE = "sqlite"
    config.DB_NAME = str(db_file)  # db_setup will create sqlite:///{DB_NAME}.db so this produces a file with .db appended
    yield
    # no teardown necessary; temp dir removed by pytest
