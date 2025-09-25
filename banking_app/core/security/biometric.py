from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Dict, Any
import hashlib
import secrets


class BiometricAuth(ABC):
    @abstractmethod
    def authenticate(self, biometric_data: str) -> bool:
        raise NotImplementedError


class FingerprintAuth(BiometricAuth):
    def __init__(self):
        self._stored_prints: Dict[str, str] = {}

    def register_fingerprint(self, user_id: str, fingerprint_data: str) -> None:
        # In real implementation, this would be encrypted biometric data
        self._stored_prints[user_id] = hashlib.sha256(fingerprint_data.encode()).hexdigest()

    def authenticate(self, biometric_data: str) -> bool:
        # Simplified authentication - in reality this would be much more complex
        fingerprint_hash = hashlib.sha256(biometric_data.encode()).hexdigest()
        return fingerprint_hash in self._stored_prints.values()


class FaceAuth(BiometricAuth):
    def __init__(self):
        self._stored_faces: Dict[str, str] = {}

    def register_face(self, user_id: str, face_data: str) -> None:
        self._stored_faces[user_id] = hashlib.sha256(face_data.encode()).hexdigest()

    def authenticate(self, biometric_data: str) -> bool:
        face_hash = hashlib.sha256(biometric_data.encode()).hexdigest()
        return face_hash in self._stored_faces.values()


class BiometricManager:
    def __init__(self):
        self._fingerprint_auth = FingerprintAuth()
        self._face_auth = FaceAuth()
        self._user_biometrics: Dict[str, Dict[str, str]] = {}

    def register_user_biometrics(self, user_id: str, fingerprint: str = None, face: str = None) -> None:
        if fingerprint:
            self._fingerprint_auth.register_fingerprint(user_id, fingerprint)
        if face:
            self._face_auth.register_face(user_id, face)
        
        self._user_biometrics[user_id] = {
            'fingerprint': fingerprint is not None,
            'face': face is not None
        }

    def authenticate_fingerprint(self, user_id: str, fingerprint_data: str) -> bool:
        if user_id not in self._user_biometrics or not self._user_biometrics[user_id]['fingerprint']:
            return False
        return self._fingerprint_auth.authenticate(fingerprint_data)

    def authenticate_face(self, user_id: str, face_data: str) -> bool:
        if user_id not in self._user_biometrics or not self._user_biometrics[user_id]['face']:
            return False
        return self._face_auth.authenticate(face_data)

    def has_biometric_auth(self, user_id: str) -> bool:
        if user_id not in self._user_biometrics:
            return False
        return any(self._user_biometrics[user_id].values())
