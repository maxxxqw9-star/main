"""
Сервис шифрования для API-ключей
Использует Fernet (симметричное шифрование)
"""
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64
import os
from .config import settings


class EncryptionService:
    """Сервис шифрования/дешифрования"""
    
    def __init__(self):
        self.secret = settings.APP_SECRET.encode()
        # Генерируем ключ из секрета
        salt = b'ai_video_prompt_salt'  # Статичная соль для простоты MVP
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(self.secret))
        self.cipher = Fernet(key)
    
    def encrypt(self, text: str) -> str:
        """Зашифровать текст"""
        if not text:
            return text
        encrypted = self.cipher.encrypt(text.encode())
        return encrypted.decode()
    
    def decrypt(self, encrypted_text: str) -> str:
        """Расшифровать текст"""
        if not encrypted_text:
            return encrypted_text
        try:
            decrypted = self.cipher.decrypt(encrypted_text.encode())
            return decrypted.decode()
        except Exception as e:
            raise ValueError(f"Невозможно расшифровать ключ — введите заново: {str(e)}")


# Глобальный экземпляр
encryption_service = EncryptionService()
