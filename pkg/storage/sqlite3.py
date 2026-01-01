import sys
import os
import sqlite3
from loguru import logger

from internal.config.config import DatabaseConfig

# SQLite3 database
class SQLite3:
    def __init__(self, conf: DatabaseConfig):
        logger.info("Connection with database SQLite3")

        try:
            folder = os.path.dirname(conf.db_path)
            if folder and not os.path.exists(folder):
                os.makedirs(folder, exist_ok=True)

            self.conn = sqlite3.connect(database=conf.db_path)
            self.cursor = self.conn.cursor()

            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS answers (
                answer_uuid TEXT PRIMARY KEY UNIQUE NOT NULL,
                answer      TEXT NOT NULL,
                score       REAL,
                start       INTEGER,
                end         INTEGER
                );
                """
            )

            logger.info(f"Connection with database established successfully")

        except sqlite3.Error as e:
            logger.error(f"Database connection error: {e}")
            sys.exit(1)
        except Exception as e:
            logger.error(f"Database connection error: {e}")
            sys.exit(1)
