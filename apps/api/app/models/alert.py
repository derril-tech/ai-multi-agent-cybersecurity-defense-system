"""
Alert model for SentinelMesh AI
"""

from sqlalchemy import Column, String, DateTime, Text, JSON, Enum, Float, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import enum
from app.core.database import Base

class AlertSeverity(str, enum.Enum):
    """Alert severity levels"""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"

class AlertStatus(str, enum.Enum):
    """Alert status enumeration"""
    OPEN = "open"
    INVESTIGATING = "investigating"
    RESOLVED = "resolved"
    FALSE_POSITIVE = "false_positive"

class AlertSource(str, enum.Enum):
    """Alert source enumeration"""
    SIEM = "siem"
    EDR = "edr"
    BLOCKCHAIN = "blockchain"
    CLOUD = "cloud"
    MANUAL = "manual"

class Alert(Base):
    """Alert model for security alerts"""
    
    __tablename__ = "alerts"
    
    # Primary key
    id = Column(String, primary_key=True, index=True)
    
    # Alert information
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    severity = Column(Enum(AlertSeverity), nullable=False)
    status = Column(Enum(AlertStatus), default=AlertStatus.OPEN, nullable=False)
    source = Column(Enum(AlertSource), nullable=False)
    
    # Evidence and metadata
    evidence = Column(JSON, nullable=False)
    att_ck_mapping = Column(JSON, default=list)
    confidence_score = Column(Float, default=0.0)
    
    # AI analysis
    ai_analysis = Column(JSON, nullable=True)
    
    # Assignment
    assigned_to = Column(String, ForeignKey("users.id"), nullable=True)
    
    # Organization
    organization_id = Column(String, index=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    # assignee = relationship("User", back_populates="alerts")
    # incidents = relationship("Incident", secondary="incident_alerts")
    
    def __repr__(self):
        return f"<Alert(id={self.id}, title={self.title}, severity={self.severity})>"
    
    @property
    def is_critical(self) -> bool:
        """Check if alert is critical severity"""
        return self.severity == AlertSeverity.CRITICAL
    
    @property
    def is_high_priority(self) -> bool:
        """Check if alert is high priority (critical or high severity)"""
        return self.severity in [AlertSeverity.CRITICAL, AlertSeverity.HIGH]
    
    @property
    def is_open(self) -> bool:
        """Check if alert is open"""
        return self.status == AlertStatus.OPEN
    
    @property
    def is_investigating(self) -> bool:
        """Check if alert is being investigated"""
        return self.status == AlertStatus.INVESTIGATING
