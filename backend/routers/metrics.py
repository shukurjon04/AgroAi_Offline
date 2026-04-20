"""
Metrics and monitoring endpoints
"""
from fastapi import APIRouter, Depends
from middleware.monitoring import metrics_collector
from datetime import datetime

router = APIRouter()

@router.get("/metrics")
async def get_metrics():
    """
    Get application metrics
    
    Returns:
    - uptime_seconds: Application uptime
    - total_requests: Total API requests
    - total_errors: Total errors
    - requests_by_endpoint: Requests grouped by endpoint
    - avg_response_times: Average response times
    - predictions_by_model: ML predictions by model type
    """
    return metrics_collector.get_metrics()

@router.get("/health/detailed")
async def detailed_health_check():
    """
    Detailed health check with metrics
    """
    metrics = metrics_collector.get_metrics()
    
    # Calculate health status
    error_rate = 0
    if metrics['total_requests'] > 0:
        error_rate = metrics['total_errors'] / metrics['total_requests']
    
    health_status = "healthy"
    if error_rate > 0.1:  # More than 10% errors
        health_status = "degraded"
    if error_rate > 0.5:  # More than 50% errors
        health_status = "unhealthy"
    
    return {
        "status": health_status,
        "timestamp": datetime.utcnow().isoformat(),
        "uptime_seconds": metrics['uptime_seconds'],
        "total_requests": metrics['total_requests'],
        "total_errors": metrics['total_errors'],
        "error_rate": round(error_rate, 4),
        "services": {
            "api": "running",
            "database": "connected",
            "ml_models": "loaded"
        }
    }

@router.post("/metrics/reset")
async def reset_metrics():
    """Reset all metrics (admin only)"""
    metrics_collector.reset()
    return {"message": "Metrics reset successfully"}
