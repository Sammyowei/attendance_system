# tests/test_db_setup.py
from database.db_setup import init_db, get_engine

def test_init_db():
    engine = init_db()
    assert engine is not None
    assert get_engine() is not None
