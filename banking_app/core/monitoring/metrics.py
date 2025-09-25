"""
Performance monitoring and metrics collection for banking operations.
"""
from __future__ import annotations
import time
import threading
from typing import Dict, List, Optional, Callable, Any
from datetime import datetime, timedelta, timezone
from dataclasses import dataclass, field
from collections import defaultdict, deque
from contextlib import contextmanager
from banking_app.core.logging.logger import banking_logger
import psutil
import json


@dataclass
class MetricPoint:
    """Individual metric data point."""
    timestamp: datetime
    name: str
    value: float
    tags: Dict[str, str] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'timestamp': self.timestamp.isoformat(),
            'name': self.name,
            'value': self.value,
            'tags': self.tags
        }


@dataclass
class PerformanceStats:
    """Performance statistics for operations."""
    operation_name: str
    total_calls: int = 0
    total_time: float = 0.0
    min_time: float = float('inf')
    max_time: float = 0.0
    avg_time: float = 0.0
    error_count: int = 0
    success_rate: float = 100.0
    
    def update(self, execution_time: float, success: bool = True):
        """Update statistics with new execution data."""
        self.total_calls += 1
        self.total_time += execution_time
        self.min_time = min(self.min_time, execution_time)
        self.max_time = max(self.max_time, execution_time)
        self.avg_time = self.total_time / self.total_calls
        
        if not success:
            self.error_count += 1
        
        self.success_rate = ((self.total_calls - self.error_count) / self.total_calls) * 100
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'operation_name': self.operation_name,
            'total_calls': self.total_calls,
            'total_time': self.total_time,
            'min_time': self.min_time if self.min_time != float('inf') else 0.0,
            'max_time': self.max_time,
            'avg_time': self.avg_time,
            'error_count': self.error_count,
            'success_rate': self.success_rate
        }


class MetricsCollector:
    """Centralized metrics collection system."""
    
    def __init__(self, max_history: int = 10000):
        self.logger = banking_logger.get_logger("metrics")
        self._metrics: deque = deque(maxlen=max_history)
        self._performance_stats: Dict[str, PerformanceStats] = {}
        self._counters: Dict[str, int] = defaultdict(int)
        self._gauges: Dict[str, float] = {}
        self._lock = threading.Lock()
        
        # System metrics tracking
        self._system_metrics_enabled = True
        self._system_metrics_interval = 60  # seconds
        self._system_metrics_thread = None
        self._stop_system_metrics = threading.Event()
        
        self.start_system_metrics()
    
    def record_metric(self, name: str, value: float, tags: Dict[str, str] = None) -> None:
        """Record a metric data point."""
        with self._lock:
            metric = MetricPoint(
                timestamp=datetime.now(timezone.utc),
                name=name,
                value=value,
                tags=tags or {}
            )
            self._metrics.append(metric)
            
            self.logger.debug(f"Recorded metric: {name}={value} {tags or {}}")
    
    def increment_counter(self, name: str, value: int = 1, tags: Dict[str, str] = None) -> None:
        """Increment a counter metric."""
        with self._lock:
            self._counters[name] += value
            self.record_metric(f"counter.{name}", self._counters[name], tags)
    
    def set_gauge(self, name: str, value: float, tags: Dict[str, str] = None) -> None:
        """Set a gauge metric value."""
        with self._lock:
            self._gauges[name] = value
            self.record_metric(f"gauge.{name}", value, tags)
    
    def time_operation(self, operation_name: str, tags: Dict[str, str] = None) -> 'OperationTimer':
        """Context manager for timing operations."""
        return OperationTimer(self, operation_name, tags)
    
    def record_operation_time(self, operation_name: str, execution_time: float, 
                            success: bool = True, tags: Dict[str, str] = None) -> None:
        """Record operation execution time and update statistics."""
        with self._lock:
            if operation_name not in self._performance_stats:
                self._performance_stats[operation_name] = PerformanceStats(operation_name)
            
            self._performance_stats[operation_name].update(execution_time, success)
            
            # Record as metric
            metric_tags = {'operation': operation_name, 'success': str(success)}
            if tags:
                metric_tags.update(tags)
            
            self.record_metric('operation_time', execution_time, metric_tags)
    
    def get_performance_stats(self, operation_name: str = None) -> Dict[str, PerformanceStats]:
        """Get performance statistics."""
        with self._lock:
            if operation_name:
                return {operation_name: self._performance_stats.get(operation_name)}
            return self._performance_stats.copy()
    
    def get_metrics(self, name_filter: str = None, 
                   time_range: timedelta = None) -> List[MetricPoint]:
        """Get metrics with optional filtering."""
        with self._lock:
            metrics = list(self._metrics)
        
        # Apply time range filter
        if time_range:
            cutoff_time = datetime.now(timezone.utc) - time_range
            metrics = [m for m in metrics if m.timestamp >= cutoff_time]
        
        # Apply name filter
        if name_filter:
            metrics = [m for m in metrics if name_filter in m.name]
        
        return metrics
    
    def get_summary_stats(self) -> Dict[str, Any]:
        """Get summary statistics."""
        with self._lock:
            return {
                'total_metrics': len(self._metrics),
                'performance_stats': {
                    name: stats.to_dict() 
                    for name, stats in self._performance_stats.items()
                },
                'counters': dict(self._counters),
                'gauges': dict(self._gauges),
                'collection_start_time': (
                    self._metrics[0].timestamp.isoformat() 
                    if self._metrics else None
                ),
                'last_metric_time': (
                    self._metrics[-1].timestamp.isoformat() 
                    if self._metrics else None
                )
            }
    
    def start_system_metrics(self) -> None:
        """Start collecting system metrics."""
        if self._system_metrics_enabled and not self._system_metrics_thread:
            self._system_metrics_thread = threading.Thread(
                target=self._collect_system_metrics,
                daemon=True
            )
            self._system_metrics_thread.start()
            self.logger.info("Started system metrics collection")
    
    def stop_system_metrics(self) -> None:
        """Stop collecting system metrics."""
        if self._system_metrics_thread:
            self._stop_system_metrics.set()
            self._system_metrics_thread.join(timeout=5)
            self._system_metrics_thread = None
            self.logger.info("Stopped system metrics collection")
    
    def _collect_system_metrics(self) -> None:
        """Collect system performance metrics."""
        while not self._stop_system_metrics.wait(self._system_metrics_interval):
            try:
                # CPU metrics
                cpu_percent = psutil.cpu_percent(interval=1)
                self.set_gauge('system.cpu_percent', cpu_percent)
                
                # Memory metrics
                memory = psutil.virtual_memory()
                self.set_gauge('system.memory_percent', memory.percent)
                self.set_gauge('system.memory_used_gb', memory.used / (1024**3))
                self.set_gauge('system.memory_available_gb', memory.available / (1024**3))
                
                # Disk metrics
                disk = psutil.disk_usage('/')
                self.set_gauge('system.disk_percent', disk.percent)
                self.set_gauge('system.disk_used_gb', disk.used / (1024**3))
                
                # Process metrics
                process = psutil.Process()
                self.set_gauge('process.memory_mb', process.memory_info().rss / (1024**2))
                self.set_gauge('process.cpu_percent', process.cpu_percent())
                self.set_gauge('process.num_threads', process.num_threads())
                
            except Exception as e:
                self.logger.error(f"Error collecting system metrics: {e}")
    
    def export_metrics(self, file_path: str, time_range: timedelta = None) -> None:
        """Export metrics to JSON file."""
        metrics = self.get_metrics(time_range=time_range)
        
        export_data = {
            'export_timestamp': datetime.now(timezone.utc).isoformat(),
            'time_range_hours': time_range.total_seconds() / 3600 if time_range else None,
            'metrics_count': len(metrics),
            'metrics': [metric.to_dict() for metric in metrics],
            'summary': self.get_summary_stats()
        }
        
        try:
            with open(file_path, 'w') as f:
                json.dump(export_data, f, indent=2)
            
            self.logger.info(f"Exported {len(metrics)} metrics to {file_path}")
        except Exception as e:
            self.logger.error(f"Failed to export metrics: {e}")
            raise
    
    def get_health_metrics(self) -> Dict[str, Any]:
        """Get current health metrics."""
        recent_metrics = self.get_metrics(time_range=timedelta(minutes=5))
        
        # Calculate health indicators
        error_rate = 0.0
        avg_response_time = 0.0
        
        operation_times = [m for m in recent_metrics if m.name == 'operation_time']
        if operation_times:
            error_count = len([m for m in operation_times if m.tags.get('success') == 'False'])
            error_rate = (error_count / len(operation_times)) * 100
            avg_response_time = sum(m.value for m in operation_times) / len(operation_times)
        
        return {
            'health_status': 'healthy' if error_rate < 5 else 'degraded' if error_rate < 20 else 'unhealthy',
            'error_rate_percent': error_rate,
            'avg_response_time_ms': avg_response_time * 1000,
            'recent_operations_count': len(operation_times),
            'metrics_collection_active': len(recent_metrics) > 0
        }
    
    def __del__(self):
        """Cleanup on destruction."""
        self.stop_system_metrics()


class OperationTimer:
    """Context manager for timing operations."""
    
    def __init__(self, metrics_collector: MetricsCollector, operation_name: str, 
                 tags: Dict[str, str] = None):
        self.metrics_collector = metrics_collector
        self.operation_name = operation_name
        self.tags = tags or {}
        self.start_time = None
        self.success = True
    
    def __enter__(self):
        self.start_time = time.time()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.start_time:
            execution_time = time.time() - self.start_time
            success = exc_type is None
            
            self.metrics_collector.record_operation_time(
                self.operation_name, execution_time, success, self.tags
            )
    
    def mark_error(self):
        """Mark this operation as failed."""
        self.success = False


# Decorator for automatic operation timing
def monitor_performance(operation_name: str = None, tags: Dict[str, str] = None):
    """Decorator to automatically monitor function performance."""
    def decorator(func: Callable) -> Callable:
        nonlocal operation_name
        if operation_name is None:
            operation_name = f"{func.__module__}.{func.__name__}"
        
        def wrapper(*args, **kwargs):
            with metrics_collector.time_operation(operation_name, tags):
                return func(*args, **kwargs)
        
        return wrapper
    return decorator


# Global metrics collector instance
metrics_collector = MetricsCollector()