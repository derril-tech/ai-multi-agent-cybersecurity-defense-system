"""
Logging configuration for SentinelMesh AI
"""

import structlog
import logging
import sys
from typing import Any, Dict
from app.core.config import settings

def setup_logging() -> None:
    """Setup structured logging configuration"""
    
    # Configure structlog
    structlog.configure(
        processors=[
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            structlog.processors.JSONRenderer()
        ],
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )
    
    # Configure standard library logging
    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=getattr(logging, settings.LOG_LEVEL.upper()),
    )
    
    # Set specific logger levels
    logging.getLogger("uvicorn").setLevel(logging.INFO)
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("openai").setLevel(logging.WARNING)

def get_logger(name: str = None) -> structlog.BoundLogger:
    """Get a structured logger instance"""
    return structlog.get_logger(name)

# Custom log processors for security events
def log_security_event(event_type: str, details: Dict[str, Any], user_id: str = None) -> None:
    """Log security-related events with structured data"""
    logger = get_logger("security")
    log_data = {
        "event_type": event_type,
        "details": details,
        "user_id": user_id,
        "timestamp": structlog.processors.TimeStamper(fmt="iso")(None, None, None)[1]
    }
    logger.info("Security event", **log_data)

def log_api_request(method: str, path: str, status_code: int, duration: float, user_id: str = None) -> None:
    """Log API request details"""
    logger = get_logger("api")
    log_data = {
        "method": method,
        "path": path,
        "status_code": status_code,
        "duration_ms": round(duration * 1000, 2),
        "user_id": user_id
    }
    logger.info("API request", **log_data)

def log_ai_agent_event(agent_name: str, action: str, details: Dict[str, Any]) -> None:
    """Log AI agent activities"""
    logger = get_logger("ai_agent")
    log_data = {
        "agent_name": agent_name,
        "action": action,
        "details": details,
        "timestamp": structlog.processors.TimeStamper(fmt="iso")(None, None, None)[1]
    }
    logger.info("AI agent event", **log_data)

def log_blockchain_event(chain_id: int, event_type: str, details: Dict[str, Any]) -> None:
    """Log blockchain-related events"""
    logger = get_logger("blockchain")
    log_data = {
        "chain_id": chain_id,
        "event_type": event_type,
        "details": details,
        "timestamp": structlog.processors.TimeStamper(fmt="iso")(None, None, None)[1]
    }
    logger.info("Blockchain event", **log_data)
