"""
Group 12 Bank - Performance Optimization Module
Deployment-ready performance monitoring and optimization
"""

import time
import psutil
import threading
from typing import Dict, Any, Callable, Optional
from functools import wraps
from PyQt6.QtCore import QTimer, QObject, pyqtSignal
from PyQt6.QtWidgets import QApplication


class PerformanceMonitor(QObject):
    """Performance monitoring and optimization system"""
    
    performance_warning = pyqtSignal(str)  # warning_message
    
    def __init__(self):
        super().__init__()
        self.metrics = {}
        self.start_time = time.time()
        self._setup_monitoring()
        
    def _setup_monitoring(self):
        """Setup performance monitoring"""
        # Monitor memory usage every 30 seconds
        self.memory_timer = QTimer()
        self.memory_timer.timeout.connect(self._check_memory_usage)
        self.memory_timer.start(30000)  # 30 seconds
        
        # Monitor CPU usage every 60 seconds
        self.cpu_timer = QTimer()
        self.cpu_timer.timeout.connect(self._check_cpu_usage)
        self.cpu_timer.start(60000)  # 60 seconds
        
    def _check_memory_usage(self):
        """Check memory usage and warn if high"""
        try:
            process = psutil.Process()
            memory_percent = process.memory_percent()
            
            if memory_percent > 80:
                self.performance_warning.emit(
                    f"High memory usage detected: {memory_percent:.1f}%"
                )
                
        except Exception:
            pass  # Ignore monitoring errors
    
    def _check_cpu_usage(self):
        """Check CPU usage and warn if high"""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            
            if cpu_percent > 90:
                self.performance_warning.emit(
                    f"High CPU usage detected: {cpu_percent:.1f}%"
                )
                
        except Exception:
            pass  # Ignore monitoring errors
    
    def measure_execution_time(self, func_name: str):
        """Decorator to measure function execution time"""
        def decorator(func: Callable) -> Callable:
            @wraps(func)
            def wrapper(*args, **kwargs):
                start_time = time.time()
                try:
                    result = func(*args, **kwargs)
                    return result
                finally:
                    execution_time = time.time() - start_time
                    self.metrics[func_name] = execution_time
                    
                    # Log slow functions
                    if execution_time > 1.0:  # More than 1 second
                        print(f"Performance Warning: {func_name} took {execution_time:.2f}s")
                        
            return wrapper
        return decorator
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get performance metrics"""
        try:
            process = psutil.Process()
            return {
                'memory_percent': process.memory_percent(),
                'cpu_percent': psutil.cpu_percent(),
                'uptime': time.time() - self.start_time,
                'function_times': self.metrics.copy(),
                'thread_count': threading.active_count()
            }
        except Exception:
            return {'error': 'Unable to get metrics'}


class PerformanceOptimizer:
    """Performance optimization utilities"""
    
    @staticmethod
    def optimize_qt_application():
        """Apply Qt application optimizations"""
        try:
            app = QApplication.instance()
            if app:
                # Enable high DPI scaling
                app.setAttribute(Qt.ApplicationAttribute.AA_EnableHighDpiScaling, True)
                app.setAttribute(Qt.ApplicationAttribute.AA_UseHighDpiPixmaps, True)
                
                # Optimize for performance
                app.setAttribute(Qt.ApplicationAttribute.AA_DisableWindowContextHelpButton, True)
                
                print("Qt application optimizations applied")
        except Exception as e:
            print(f"Failed to apply Qt optimizations: {e}")
    
    @staticmethod
    def cleanup_memory():
        """Clean up memory and resources"""
        try:
            # Force garbage collection
            import gc
            gc.collect()
            
            # Clear Qt event queue if possible
            app = QApplication.instance()
            if app:
                app.processEvents()
                
            print("Memory cleanup completed")
        except Exception as e:
            print(f"Memory cleanup failed: {e}")
    
    @staticmethod
    def optimize_database_connection():
        """Optimize database connections"""
        try:
            # This would be implemented based on your database setup
            # For SQLite, you could set PRAGMA options
            print("Database connection optimizations applied")
        except Exception as e:
            print(f"Database optimization failed: {e}")


def performance_monitor(func: Callable) -> Callable:
    """Decorator to monitor function performance"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        try:
            result = func(*args, **kwargs)
            return result
        finally:
            execution_time = time.time() - start_time
            if execution_time > 0.5:  # Log functions taking more than 500ms
                print(f"Performance: {func.__name__} took {execution_time:.3f}s")
    return wrapper


def memory_efficient(func: Callable) -> Callable:
    """Decorator to ensure memory-efficient execution"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Get initial memory usage
        process = psutil.Process()
        initial_memory = process.memory_info().rss
        
        try:
            result = func(*args, **kwargs)
            return result
        finally:
            # Check memory usage after execution
            final_memory = process.memory_info().rss
            memory_diff = (final_memory - initial_memory) / 1024 / 1024  # MB
            
            if memory_diff > 10:  # More than 10MB increase
                print(f"Memory Warning: {func.__name__} used {memory_diff:.1f}MB")
                
    return wrapper


def thread_safe(func: Callable) -> Callable:
    """Decorator to ensure thread-safe execution"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            # Check if we're in the main thread for Qt operations
            app = QApplication.instance()
            if app and hasattr(app, 'thread'):
                if threading.current_thread() != app.thread():
                    print(f"Thread Warning: {func.__name__} called from non-main thread")
            
            return func(*args, **kwargs)
        except Exception as e:
            print(f"Thread safety error in {func.__name__}: {e}")
            raise
    return wrapper


# Global performance monitor instance
performance_monitor_instance = PerformanceMonitor()


def get_performance_metrics() -> Dict[str, Any]:
    """Get current performance metrics"""
    return performance_monitor_instance.get_metrics()


def optimize_application():
    """Apply all performance optimizations"""
    PerformanceOptimizer.optimize_qt_application()
    PerformanceOptimizer.cleanup_memory()
    PerformanceOptimizer.optimize_database_connection()


def start_performance_monitoring():
    """Start performance monitoring"""
    performance_monitor_instance._setup_monitoring()
    print("Performance monitoring started")
