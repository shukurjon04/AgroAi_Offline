"""
Monitoring and metrics collection
"""
import time
from collections import defaultdict
from datetime import datetime, timedelta
from typing import Dict, List

class MetricsCollector:
    """Collect and store application metrics"""
    
    def __init__(self):
        self.requests = defaultdict(int)
        self.errors = defaultdict(int)
        self.response_times = defaultdict(list)
        self.predictions = defaultdict(int)
        self.start_time = datetime.utcnow()
    
    def record_request(self, endpoint: str, method: str):
        """Record API request"""
        key = f"{method}:{endpoint}"
        self.requests[key] += 1
    
    def record_error(self, endpoint: str, error_type: str):
        """Record error"""
        key = f"{endpoint}:{error_type}"
        self.errors[key] += 1
    
    def record_response_time(self, endpoint: str, duration: float):
        """Record response time"""
        self.response_times[endpoint].append(duration)
        
        # Keep only last 1000 entries
        if len(self.response_times[endpoint]) > 1000:
            self.response_times[endpoint] = self.response_times[endpoint][-1000:]
    
    def record_prediction(self, model_type: str):
        """Record ML prediction"""
        self.predictions[model_type] += 1
    
    def get_metrics(self) -> Dict:
        """Get current metrics"""
        uptime = (datetime.utcnow() - self.start_time).total_seconds()
        
        # Calculate average response times
        avg_response_times = {}
        for endpoint, times in self.response_times.items():
            if times:
                avg_response_times[endpoint] = sum(times) / len(times)
        
        return {
            "uptime_seconds": uptime,
            "total_requests": sum(self.requests.values()),
            "total_errors": sum(self.errors.values()),
            "requests_by_endpoint": dict(self.requests),
            "errors_by_type": dict(self.errors),
            "avg_response_times": avg_response_times,
            "predictions_by_model": dict(self.predictions),
            "timestamp": datetime.utcnow().isoformat()
        }
    
    def reset(self):
        """Reset all metrics"""
        self.requests.clear()
        self.errors.clear()
        self.response_times.clear()
        self.predictions.clear()
        self.start_time = datetime.utcnow()

# Global metrics collector
metrics_collector = MetricsCollector()
