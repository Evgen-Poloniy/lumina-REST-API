import os
import aiofiles

from src.errors.repository_error import RepositoryError
from src.adapters.repositories.repository import ContextRepository


class LocalRepository(ContextRepository):
    def __init__(self, file_path: str = "data/context.txt"):
        self.file_path = file_path

    async def get_context(self) -> str:
        if not os.path.exists(self.file_path):
            raise RepositoryError(f"Context file not found at {self.file_path}")

        try:
            async with aiofiles.open(self.file_path, mode='r', encoding='utf-8') as f:
                content = await f.read()

            if not content:
                raise RepositoryError("Context file is empty")

            return content.strip()

        except Exception as e:
            raise RepositoryError(f"Failed to read context file: {str(e)}")

