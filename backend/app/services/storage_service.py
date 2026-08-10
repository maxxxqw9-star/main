"""
Сервис для работы с хранилищем
"""
from typing import Optional, BinaryIO
import os


class StorageService:
    """Сервис для работы с локальным хранилищем (интерфейс StorageProvider)"""

    def __init__(self, storage_path: str):
        self.storage_path = storage_path
        os.makedirs(storage_path, exist_ok=True)

    async def save_file(self, filename: str, content: BinaryIO) -> str:
        """Сохранить файл в хранилище"""
        filepath = os.path.join(self.storage_path, filename)
        with open(filepath, "wb") as f:
            f.write(content.read())
        return filepath

    async def get_file(self, filename: str) -> Optional[bytes]:
        """Получить файл из хранилища"""
        filepath = os.path.join(self.storage_path, filename)
        if os.path.exists(filepath):
            with open(filepath, "rb") as f:
                return f.read()
        return None

    async def delete_file(self, filename: str) -> bool:
        """Удалить файл из хранилища"""
        filepath = os.path.join(self.storage_path, filename)
        if os.path.exists(filepath):
            os.remove(filepath)
            return True
        return False
