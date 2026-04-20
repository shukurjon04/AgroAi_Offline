"""
Logging middleware for request/response tracking
"""
import time
import logging
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

class LoggingMiddleware(BaseHTTPMiddleware):
    """Middleware to log all requests and responses"""
    
    async def dispatch(self, request: Request, call_next):
        # Start time
        start_time = time.time()
        
        # Log request
        logger.info(f"Request: {request.method} {request.url.path}")
        
        # Process request
        try:
            response = await call_next(request)
            
            # Calculate duration
            duration = time.time() - start_time
            
            # Log response
            logger.info(
                f"Response: {request.method} {request.url.path} "
                f"Status: {response.status_code} Duration: {duration:.3f}s"
            )
            
            # Add custom headers
            response.headers["X-Process-Time"] = str(duration)
            
            return response
            
        except Exception as e:
            duration = time.time() - start_time
            logger.error(
                f"Error: {request.method} {request.url.path} "
                f"Error: {str(e)} Duration: {duration:.3f}s"
            )
            raise

class RequestLogger:
    """Request logger utility"""
    
    @staticmethod
    def log_prediction(model_type: str, user_id: int, duration: float, success: bool):
        """Log ML prediction"""
        logger.info(
            f"Prediction: Model={model_type} User={user_id} "
            f"Duration={duration:.3f}s Success={success}"
        )
    
    @staticmethod
    def log_error(error_type: str, message: str, user_id: int = None):
        """Log error"""
        logger.error(
            f"Error: Type={error_type} Message={message} User={user_id}"
        )
    
    @staticmethod
    def log_auth(action: str, username: str, success: bool):
        """Log authentication"""
        logger.info(
            f"Auth: Action={action} User={username} Success={success}"
        )
