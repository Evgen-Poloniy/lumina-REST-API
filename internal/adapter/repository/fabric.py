import sys
from loguru import logger

from internal.config.config import Config
from internal.adapter.repository.repository import Repository
from internal.adapter.repository.sqlite3_repository import SQLite3Repository
from pkg.storage.sqlite3 import SQLite3

# Repository fabric
def get_repository(conf: Config) -> Repository | None:
    config = conf.database_conf
    db_name = config.db_name

    try:
        if db_name == "sqlite3":
            db = SQLite3(config)
            return SQLite3Repository(conf=config, conn=db.conn)
        elif db_name is None:
            config.db_is_on = False
            return None
        else:
            raise ValueError("Unsupported connection type")

    except ValueError as e:
        logger.error(e)
        sys.exit(1)
    except Exception as e:
        logger.error(f"Error of database connection: {e}")
        sys.exit(1)
