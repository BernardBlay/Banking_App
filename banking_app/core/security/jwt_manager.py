from __future__ import annotations
import jwt
import secrets
from datetime import datetime, timedelta
from typing import Dict, Any, Optional
from banking_app.core.security.encryption import encryption_manager


class JWTManager:
    """Handles JWT token creation and validation for session management."""
    
    def __init__(self, secret_key: str = None):
        if secret_key is None:
            # Generate a secure secret key
            secret_key = secrets.token_urlsafe(32)
        self.secret_key = secret_key
        self.algorithm = 'HS256'
        self.token_expiry = timedelta(hours=24)  # 24 hour session
    
    def create_token(self, user_data: Dict[str, Any]) -> str:
        """Create a JWT token for user session."""
        payload = {
            'user_id': user_data['user_id'],
            'username': user_data['username'],
            'email': user_data['email'],
            'full_name': user_data['full_name'],
            'iat': datetime.utcnow(),
            'exp': datetime.utcnow() + self.token_expiry,
            'jti': secrets.token_urlsafe(16)  # Unique token ID
        }
        
        token = jwt.encode(payload, self.secret_key, algorithm=self.algorithm)
        return token
    
    def validate_token(self, token: str) -> Optional[Dict[str, Any]]:
        """Validate JWT token and return user data."""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            
            # Check if token is expired
            if datetime.utcnow() > datetime.fromtimestamp(payload['exp']):
                return None
            
            return {
                'user_id': payload['user_id'],
                'username': payload['username'],
                'email': payload['email'],
                'full_name': payload['full_name'],
                'token_id': payload['jti']
            }
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None
    
    def refresh_token(self, token: str) -> Optional[str]:
        """Refresh an existing token."""
        user_data = self.validate_token(token)
        if user_data:
            return self.create_token(user_data)
        return None
    
    def revoke_token(self, token: str) -> bool:
        """Revoke a token (in a real app, you'd maintain a blacklist)."""
        # For simplicity, we'll just validate that the token exists
        return self.validate_token(token) is not None


# Global JWT manager
jwt_manager = JWTManager()
