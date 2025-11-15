import sqlite3
from pathlib import Path

class BaseDao(Exception):
    def __init__(self):
        current = Path(__file__).resolve()

        # cari database folder
        for parent in current.parents:
            if (parent / "database").exists():
                project_root = parent
                break
        else:
            raise RuntimeError("Could not find project root (folder 'database').")

        # Build DB path
        self.database_path = project_root / "database" / "komplenin.db"
        self.connection = sqlite3.connect(self.database_path)
        self.connection.row_factory =sqlite3.Row
        self.cursor = self.connection.cursor()

    # execute -- for insert, update, delete
    def execute(self, query, parameters = ()):
        self.cursor.execute(query, parameters)
        self.connection.commit()

    # fetch_one --
    def fetch_one(self, query, parameters = ()):
        self.cursor.execute(query, parameters)
        return self.cursor.fetchone()

    # fetch_all
    def fetch_all(self, query, parameters = ()):
        self.cursor.execute(query, parameters)
        return self.cursor.fetchall()
    
    # close
    def close(self):
        self.connection.close()