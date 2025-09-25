from __future__ import annotations
import time
from typing import Dict, List
from collections import defaultdict, deque
from threading import Lock


class RateLimiter:
    """Rate limiter to prevent brute force attacks and abuse."""
    
    def __init__(self, max_attempts: int = 5, window_seconds: int = 300):
        """
        Initialize rate limiter.
        
        Args:
            max_attempts: Maximum attempts allowed in the time window
            window_seconds: Time window in seconds (default: 5 minutes)
        """
        self.max_attempts = max_attempts
        self.window_seconds = window_seconds
        self.attempts: Dict[str, deque] = defaultdict(deque)
        self.lock = Lock()
    
    def is_allowed(self, identifier: str) -> bool:
        """
        Check if an action is allowed for the given identifier.
        
        Args:
            identifier: Unique identifier (IP address, username, etc.)
            
        Returns:
            True if action is allowed, False if rate limited
        """
        with self.lock:
            now = time.time()
            attempts = self.attempts[identifier]
            
            # Remove old attempts outside the window
            while attempts and now - attempts[0] > self.window_seconds:
                attempts.popleft()
            
            # Check if we're under the limit
            if len(attempts) < self.max_attempts:
                attempts.append(now)
                return True
            
            return False
    
    def get_remaining_attempts(self, identifier: str) -> int:
        """Get remaining attempts for an identifier."""
        with self.lock:
            now = time.time()
            attempts = self.attempts[identifier]
            
            # Remove old attempts
            while attempts and now - attempts[0] > self.window_seconds:
                attempts.popleft()
            
            return max(0, self.max_attempts - len(attempts))
    
    def get_reset_time(self, identifier: str) -> float:
        """Get the time when the rate limit resets for an identifier."""
        with self.lock:
            attempts = self.attempts[identifier]
            if not attempts:
                return 0
            
            return attempts[0] + self.window_seconds
    
    def reset(self, identifier: str) -> None:
        """Reset rate limit for an identifier."""
        with self.lock:
            if identifier in self.attempts:
                del self.attempts[identifier]


class LoginRateLimiter(RateLimiter):
    """Specialized rate limiter for login attempts."""
    
    def __init__(self, max_attempts: int = 5, window_seconds: int = 900):  # 15 minutes
        super().__init__(max_attempts, window_seconds)
        self.locked_accounts: Dict[str, float] = {}  # account -> lock_until_time
    
    def is_login_allowed(self, username: str, ip_address: str = None) -> bool:
        """
        Check if login is allowed for username and optionally IP.
        
        Args:
            username: Username attempting to login
            ip_address: IP address of the login attempt
            
        Returns:
            True if login is allowed, False if rate limited
        """
        # Check username-based rate limiting
        if not self.is_allowed(username):
            return False
        
        # Check IP-based rate limiting if IP provided
        if ip_address and not self.is_allowed(ip_address):
            return False
        
        # Check if account is temporarily locked
        if username in self.locked_accounts:
            if time.time() < self.locked_accounts[username]:
                return False
            else:
                # Lock expired, remove it
                del self.locked_accounts[username]
        
        return True
    
    def record_failed_login(self, username: str, ip_address: str = None) -> None:
        """Record a failed login attempt."""
        self.record_attempt(username)
        if ip_address:
            self.record_attempt(ip_address)
    
    def record_attempt(self, identifier: str) -> None:
        """Record an attempt (successful or failed)."""
        with self.lock:
            now = time.time()
            attempts = self.attempts[identifier]
            attempts.append(now)
    
    def lock_account(self, username: str, lock_duration_seconds: int = 1800) -> None:
        """Temporarily lock an account."""
        self.locked_accounts[username] = time.time() + lock_duration_seconds
    
    def is_account_locked(self, username: str) -> bool:
        """Check if an account is currently locked."""
        if username in self.locked_accounts:
            if time.time() < self.locked_accounts[username]:
                return True
            else:
                del self.locked_accounts[username]
        return False


# Global rate limiter instances
login_rate_limiter = LoginRateLimiter()
general_rate_limiter = RateLimiter(max_attempts=100, window_seconds=3600)  # 100 requests per hour
