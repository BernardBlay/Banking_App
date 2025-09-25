from __future__ import annotations
from datetime import datetime, timezone
from typing import Dict, Any, Optional
import hashlib
import secrets
import json
from pathlib import Path
from banking_app.core.database.database import db_manager
from banking_app.core.security.encryption import encryption_manager
from banking_app.core.security.jwt_manager import jwt_manager
from banking_app.core.security.rate_limiter import login_rate_limiter
from banking_app.core.exceptions.banking_exceptions import (
    UserNotFoundError, AuthenticationError, SecurityError, DatabaseError
)


class User:
    def __init__(self, user_id: str, username: str, email: str, full_name: str, 
                 phone: str, address: str, date_of_birth: str, national_id: str):
        self._user_id = user_id
        self._username = username
        self._email = email
        self._full_name = full_name
        self._phone = phone
        self._address = address
        self._date_of_birth = date_of_birth
        self._national_id = national_id
        self._password_hash = None
        self._biometric_enabled = False
        self._fingerprint_data = None
        self._face_data = None
        self._created_date = datetime.now(timezone.utc)
        self._last_login = None
        self._is_active = True

    @property
    def user_id(self) -> str:
        return self._user_id

    @property
    def username(self) -> str:
        return self._username

    @property
    def email(self) -> str:
        return self._email

    @property
    def full_name(self) -> str:
        return self._full_name

    @property
    def phone(self) -> str:
        return self._phone

    @property
    def address(self) -> str:
        return self._address

    @property
    def date_of_birth(self) -> str:
        return self._date_of_birth

    @property
    def national_id(self) -> str:
        return self._national_id

    @property
    def biometric_enabled(self) -> bool:
        return self._biometric_enabled

    @property
    def is_active(self) -> bool:
        return self._is_active

    def set_password(self, password: str) -> None:
        salt = secrets.token_hex(16)
        password_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
        self._password_hash = f"{salt}:{password_hash.hex()}"

    def verify_password(self, password: str) -> bool:
        if not self._password_hash:
            return False
        
        salt, stored_hash = self._password_hash.split(':')
        password_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
        return password_hash.hex() == stored_hash

    def enable_biometric(self, fingerprint_data: str = None, face_data: str = None) -> None:
        if fingerprint_data:
            self._fingerprint_data = hashlib.sha256(fingerprint_data.encode()).hexdigest()
        if face_data:
            self._face_data = hashlib.sha256(face_data.encode()).hexdigest()
        
        if self._fingerprint_data or self._face_data:
            self._biometric_enabled = True

    def verify_biometric(self, biometric_data: str, auth_type: str) -> bool:
        if not self._biometric_enabled:
            return False
        
        data_hash = hashlib.sha256(biometric_data.encode()).hexdigest()
        
        if auth_type == "fingerprint" and self._fingerprint_data:
            return data_hash == self._fingerprint_data
        elif auth_type == "face" and self._face_data:
            return data_hash == self._face_data
        
        return False

    def update_last_login(self) -> None:
        self._last_login = datetime.utcnow()

    def to_dict(self) -> Dict[str, Any]:
        return {
            'user_id': self._user_id,
            'username': self._username,
            'email': self._email,
            'full_name': self._full_name,
            'phone': self._phone,
            'address': self._address,
            'date_of_birth': self._date_of_birth,
            'national_id': self._national_id,
            'biometric_enabled': self._biometric_enabled,
            'created_date': self._created_date.isoformat(),
            'last_login': self._last_login.isoformat() if self._last_login else None,
            'is_active': self._is_active
        }


class UserManager:
    def __init__(self):
        self._users: Dict[str, User] = {}
        self._current_user: Optional[User] = None
        self._current_token: Optional[str] = None
        self._data_file = Path("users_data.json")
        self._load_users()

    def _load_users(self) -> None:
        if self._data_file.exists():
            try:
                with open(self._data_file, 'r') as f:
                    data = json.load(f)
                    for user_data in data.get('users', []):
                        user = User(
                            user_data['user_id'],
                            user_data['username'],
                            user_data['email'],
                            user_data['full_name'],
                            user_data['phone'],
                            user_data['address'],
                            user_data['date_of_birth'],
                            user_data['national_id']
                        )
                        user._biometric_enabled = user_data.get('biometric_enabled', False)
                        user._is_active = user_data.get('is_active', True)
                        self._users[user_data['user_id']] = user
            except Exception:
                pass  # If loading fails, start with empty users

    def _save_users(self) -> None:
        try:
            data = {
                'users': [user.to_dict() for user in self._users.values()]
            }
            with open(self._data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception:
            pass  # If saving fails, continue without saving

    def register_user(self, username: str, email: str, full_name: str, phone: str,
                     address: str, date_of_birth: str, national_id: str, password: str) -> str:
        # Check if username or email already exists
        for user in self._users.values():
            if user.username == username:
                raise ValueError("Username already exists")
            if user.email == email:
                raise ValueError("Email already exists")

        user_id = f"USER_{len(self._users) + 1:06d}"
        user = User(user_id, username, email, full_name, phone, address, date_of_birth, national_id)
        user.set_password(password)
        
        self._users[user_id] = user
        self._save_users()
        return user_id

    def create_user(self, username: str, password: str, first_name: str, last_name: str, 
                   email: str, phone: str, address: str = "", date_of_birth: str = "", 
                   national_id: str = "") -> User:
        """Create a new user with simplified parameters"""
        full_name = f"{first_name} {last_name}"
        
        # Check if username or email already exists
        for user in self._users.values():
            if user.username == username:
                raise ValueError("Username already exists")
            if user.email == email:
                raise ValueError("Email already exists")

        user_id = f"USER_{len(self._users) + 1:06d}"
        user = User(user_id, username, email, full_name, phone, address, date_of_birth, national_id)
        user.set_password(password)
        
        self._users[user_id] = user
        self._save_users()
        return user

    def authenticate_user(self, username: str, password: str, ip_address: str = None) -> Optional[User]:
        # Check rate limiting
        if not login_rate_limiter.is_login_allowed(username, ip_address):
            raise SecurityError(
                security_check="rate_limiting",
                reason="Too many login attempts. Please try again later."
            )
        
        # Check if account is locked
        if login_rate_limiter.is_account_locked(username):
            raise SecurityError(
                security_check="account_lockout",
                reason="Account is temporarily locked due to multiple failed attempts."
            )
        
        for user in self._users.values():
            if user.username == username and user.is_active:
                if user.verify_password(password):
                    # Successful login
                    user.update_last_login()
                    self._current_user = user
                    self._current_token = jwt_manager.create_token(user.to_dict())
                    login_rate_limiter.record_attempt(username)
                    if ip_address:
                        login_rate_limiter.record_attempt(ip_address)
                    self._save_users()
                    return user
                else:
                    # Failed login
                    login_rate_limiter.record_failed_login(username, ip_address)
                    raise AuthenticationError("Invalid password")
        
        # User not found
        login_rate_limiter.record_failed_login(username, ip_address)
        raise UserNotFoundError(username, "username")

    def authenticate_biometric(self, username: str, biometric_data: str, auth_type: str) -> Optional[User]:
        for user in self._users.values():
            if user.username == username and user.verify_biometric(biometric_data, auth_type) and user.is_active:
                user.update_last_login()
                self._current_user = user
                self._save_users()
                return user
        return None

    def get_current_user(self) -> Optional[User]:
        return self._current_user

    def logout(self) -> None:
        self._current_user = None
        self._current_token = None
    
    def get_current_token(self) -> Optional[str]:
        """Get current JWT token."""
        return self._current_token
    
    def validate_token(self, token: str) -> Optional[User]:
        """Validate JWT token and return user."""
        user_data = jwt_manager.validate_token(token)
        if user_data:
            user = self.get_user_by_id(user_data['user_id'])
            if user and user.is_active:
                return user
        return None

    def get_user_by_id(self, user_id: str) -> Optional[User]:
        return self._users.get(user_id)

    def update_user_biometric(self, user_id: str, fingerprint_data: str = None, face_data: str = None) -> None:
        user = self.get_user_by_id(user_id)
        if user:
            user.enable_biometric(fingerprint_data, face_data)
            self._save_users()
