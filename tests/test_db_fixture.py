def test_database_connection(db):
    cursor = db.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")

    tables = cursor.fetchall()

    assert len(tables) > 0