from __future__ import annotations
import os
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from typing import Dict, Any
import json


class EncryptionManager:
    """Handles encryption and decryption of sensitive data."""
    
    def __init__(self, password: str = None):
        if password is None:
            # Use a default password for development
            password = "banking_app_default_key_2024"
        
        # Generate key from password
        salt = b'banking_app_salt_2024'  # In production, use random salt
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
        self.cipher_suite = Fernet(key)
    
    def encrypt_data(self, data: Dict[str, Any]) -> str:
        """Encrypt sensitive data dictionary."""
        json_data = json.dumps(data)
        encrypted_data = self.cipher_suite.encrypt(json_data.encode())
        return base64.urlsafe_b64encode(encrypted_data).decode()
    
    def decrypt_data(self, encrypted_data: str) -> Dict[str, Any]:
        """Decrypt sensitive data."""
        try:
            decoded_data = base64.urlsafe_b64decode(encrypted_data.encode())
            decrypted_data = self.cipher_suite.decrypt(decoded_data)
            return json.loads(decrypted_data.decode())
        except Exception:
            return {}
    
    def encrypt_string(self, text: str) -> str:
        """Encrypt a single string."""
        encrypted_data = self.cipher_suite.encrypt(text.encode())
        return base64.urlsafe_b64encode(encrypted_data).decode()
    
    def decrypt_string(self, encrypted_text: str) -> str:
        """Decrypt a single string."""
        try:
            decoded_data = base64.urlsafe_b64decode(encrypted_text.encode())
            decrypted_data = self.cipher_suite.decrypt(decoded_data)
            return decrypted_data.decode()
        except Exception:
            return ""


# Global encryption manager
encryption_manager = EncryptionManager()
