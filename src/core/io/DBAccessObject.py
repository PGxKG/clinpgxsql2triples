__author__ = "Pierre Monnin"

import pathlib
import sqlite3


class DBAccessObject:
    def __init__(self, db_path):
        self._db_connection = sqlite3.connect(pathlib.Path(db_path).resolve().as_uri() + "?mode=ro", uri=True)

    def query(self, query):
        cursor = self._db_connection.cursor()
        rows = cursor.execute(query).fetchall()
        cursor.close()
        return rows

    def close(self):
        self._db_connection.close()
