"""
Analytics and reporting endpoints for SentinelMesh AI
"""

from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_, or_
from app.core.database import get_db
from app.models.alert import Alert
from app.models.incident import Incident
from app.models.contract import SmartContract
from app.models.user import User
from app.schemas.analytics import (
    DashboardStats, ThreatIntelligenceResponse, SecurityMetricsResponse,
    TrendAnalysisResponse, RiskAssessmentResponse
)
from app.core.security import get_current_user, require_permission
from app.core.logging import get_logger

logger = get_logger(__name__)
router = APIRouter()

@router.get("/dashboard", response_model=DashboardStats)
async def get_dashboard_stats(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get dashboard statistics"""
    logger.info(f"Dashboard stats request by user: {current_user.email}")
    
    try:
        # Get date range for last 30 days
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=30)
        
        # Alert statistics
        alert_stats = await db.execute(
            select(
                func.count(Alert.id).label("total_alerts"),
                func.count(Alert.id).filter(Alert.severity == "critical").label("critical_alerts"),
                func.count(Alert.id).filter(Alert.severity == "high").label("high_alerts"),
                func.count(Alert.id).filter(Alert.status == "open").label("open_alerts"),
                func.count(Alert.id).filter(Alert.status == "acknowledged").label("acknowledged_alerts")
            ).where(Alert.created_at >= start_date)
        )
        alert_data = alert_stats.first()
        
        # Incident statistics
        incident_stats = await db.execute(
            select(
                func.count(Incident.id).label("total_incidents"),
                func.count(Incident.id).filter(Incident.status == "active").label("active_incidents"),
                func.count(Incident.id).filter(Incident.status == "resolved").label("resolved_incidents"),
                func.count(Incident.id).filter(Incident.severity == "critical").label("critical_incidents")
            ).where(Incident.created_at >= start_date)
        )
        incident_data = incident_stats.first()
        
        # Contract statistics
        contract_stats = await db.execute(
            select(
                func.count(SmartContract.id).label("total_contracts"),
                func.count(SmartContract.id).filter(SmartContract.monitoring_enabled == True).label("monitored_contracts"),
                func.count(SmartContract.id).filter(SmartContract.security_score < 50).label("high_risk_contracts")
            )
        )
        contract_data = contract_stats.first()
        
        # Recent activity
        recent_alerts = await db.execute(
            select(Alert)
            .where(Alert.created_at >= start_date)
            .order_by(Alert.created_at.desc())
            .limit(5)
        )
        recent_alerts_list = recent_alerts.scalars().all()
        
        recent_incidents = await db.execute(
            select(Incident)
            .where(Incident.created_at >= start_date)
            .order_by(Incident.created_at.desc())
            .limit(5)
        )
        recent_incidents_list = recent_incidents.scalars().all()
        
        return DashboardStats(
            alerts={
                "total": alert_data.total_alerts or 0,
                "critical": alert_data.critical_alerts or 0,
                "high": alert_data.high_alerts or 0,
                "open": alert_data.open_alerts or 0,
                "acknowledged": alert_data.acknowledged_alerts or 0
            },
            incidents={
                "total": incident_data.total_incidents or 0,
                "active": incident_data.active_incidents or 0,
                "resolved": incident_data.resolved_incidents or 0,
                "critical": incident_data.critical_incidents or 0
            },
            contracts={
                "total": contract_data.total_contracts or 0,
                "monitored": contract_data.monitored_contracts or 0,
                "high_risk": contract_data.high_risk_contracts or 0
            },
            recent_activity={
                "alerts": [{"id": alert.id, "title": alert.title, "severity": alert.severity, "created_at": alert.created_at.isoformat()} for alert in recent_alerts_list],
                "incidents": [{"id": incident.id, "title": incident.title, "status": incident.status, "created_at": incident.created_at.isoformat()} for incident in recent_incidents_list]
            }
        )
        
    except Exception as e:
        logger.error(f"Dashboard stats error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.get("/threat-intelligence", response_model=ThreatIntelligenceResponse)
async def get_threat_intelligence(
    start_date: Optional[datetime] = Query(None),
    end_date: Optional[datetime] = Query(None),
    threat_type: Optional[str] = Query(None),
    current_user: User = Depends(require_permission("read:analytics")),
    db: AsyncSession = Depends(get_db)
):
    """Get threat intelligence data"""
    logger.info(f"Threat intelligence request by user: {current_user.email}")
    
    try:
        # Set default date range if not provided
        if not end_date:
            end_date = datetime.utcnow()
        if not start_date:
            start_date = end_date - timedelta(days=30)
        
        # TODO: Implement actual threat intelligence gathering
        # This would typically involve querying external threat feeds and internal data
        
        mock_threat_data = {
            "threat_actors": [
                {
                    "name": "APT29",
                    "country": "Russia",
                    "targets": ["Government", "Technology", "Healthcare"],
                    "techniques": ["T1078", "T1110", "T1059"],
                    "last_seen": "2024-01-15T10:30:00Z",
                    "threat_level": "high"
                }
            ],
            "malware_families": [
                {
                    "name": "Emotet",
                    "type": "Trojan",
                    "targets": ["Windows"],
                    "distribution_methods": ["Phishing", "Malicious Links"],
                    "last_seen": "2024-01-14T15:45:00Z",
                    "threat_level": "medium"
                }
            ],
            "attack_techniques": [
                {
                    "technique_id": "T1078",
                    "name": "Valid Accounts",
                    "description": "Adversaries may obtain and abuse credentials of existing accounts",
                    "frequency": "high",
                    "success_rate": 0.75
                }
            ],
            "indicators": [
                {
                    "type": "ip_address",
                    "value": "192.168.1.100",
                    "threat_level": "medium",
                    "first_seen": "2024-01-10T00:00:00Z",
                    "last_seen": "2024-01-15T10:30:00Z",
                    "associated_threats": ["APT29"]
                }
            ]
        }
        
        return ThreatIntelligenceResponse(
            threat_actors=mock_threat_data["threat_actors"],
            malware_families=mock_threat_data["malware_families"],
            attack_techniques=mock_threat_data["attack_techniques"],
            indicators=mock_threat_data["indicators"],
            summary={
                "total_threats": len(mock_threat_data["threat_actors"]) + len(mock_threat_data["malware_families"]),
                "high_priority": 2,
                "medium_priority": 3,
                "low_priority": 1
            }
        )
        
    except Exception as e:
        logger.error(f"Threat intelligence error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.get("/security-metrics", response_model=SecurityMetricsResponse)
async def get_security_metrics(
    metric_type: str = Query(..., description="Type of metrics to retrieve"),
    time_range: str = Query("30d", description="Time range for metrics"),
    current_user: User = Depends(require_permission("read:analytics")),
    db: AsyncSession = Depends(get_db)
):
    """Get security metrics and KPIs"""
    logger.info(f"Security metrics request by user: {current_user.email}")
    
    try:
        # Calculate time range
        end_date = datetime.utcnow()
        if time_range == "7d":
            start_date = end_date - timedelta(days=7)
        elif time_range == "30d":
            start_date = end_date - timedelta(days=30)
        elif time_range == "90d":
            start_date = end_date - timedelta(days=90)
        else:
            start_date = end_date - timedelta(days=30)
        
        if metric_type == "alert_metrics":
            # Alert response metrics
            alert_metrics = await db.execute(
                select(
                    func.count(Alert.id).label("total_alerts"),
                    func.avg(func.extract('epoch', Alert.acknowledged_at - Alert.created_at)).label("avg_acknowledgment_time"),
                    func.avg(func.extract('epoch', Alert.resolved_at - Alert.created_at)).label("avg_resolution_time"),
                    func.count(Alert.id).filter(Alert.status == "false_positive").label("false_positives")
                ).where(Alert.created_at >= start_date)
            )
            metrics_data = alert_metrics.first()
            
            return SecurityMetricsResponse(
                metric_type="alert_metrics",
                time_range=time_range,
                metrics={
                    "total_alerts": metrics_data.total_alerts or 0,
                    "avg_acknowledgment_time_minutes": (metrics_data.avg_acknowledgment_time or 0) / 60,
                    "avg_resolution_time_hours": (metrics_data.avg_resolution_time or 0) / 3600,
                    "false_positive_rate": (metrics_data.false_positives or 0) / (metrics_data.total_alerts or 1) * 100
                }
            )
            
        elif metric_type == "incident_metrics":
            # Incident response metrics
            incident_metrics = await db.execute(
                select(
                    func.count(Incident.id).label("total_incidents"),
                    func.avg(func.extract('epoch', Incident.resolved_at - Incident.created_at)).label("avg_resolution_time"),
                    func.count(Incident.id).filter(Incident.escalation_level == "high").label("escalated_incidents"),
                    func.count(Incident.id).filter(Incident.status == "resolved").label("resolved_incidents")
                ).where(Incident.created_at >= start_date)
            )
            metrics_data = incident_metrics.first()
            
            return SecurityMetricsResponse(
                metric_type="incident_metrics",
                time_range=time_range,
                metrics={
                    "total_incidents": metrics_data.total_incidents or 0,
                    "avg_resolution_time_hours": (metrics_data.avg_resolution_time or 0) / 3600,
                    "escalation_rate": (metrics_data.escalated_incidents or 0) / (metrics_data.total_incidents or 1) * 100,
                    "resolution_rate": (metrics_data.resolved_incidents or 0) / (metrics_data.total_incidents or 1) * 100
                }
            )
            
        elif metric_type == "contract_metrics":
            # Smart contract security metrics
            contract_metrics = await db.execute(
                select(
                    func.count(SmartContract.id).label("total_contracts"),
                    func.avg(SmartContract.security_score).label("avg_security_score"),
                    func.count(SmartContract.id).filter(SmartContract.security_score < 50).label("high_risk_contracts"),
                    func.count(SmartContract.id).filter(SmartContract.monitoring_enabled == True).label("monitored_contracts")
                )
            )
            metrics_data = contract_metrics.first()
            
            return SecurityMetricsResponse(
                metric_type="contract_metrics",
                time_range=time_range,
                metrics={
                    "total_contracts": metrics_data.total_contracts or 0,
                    "avg_security_score": metrics_data.avg_security_score or 0,
                    "high_risk_percentage": (metrics_data.high_risk_contracts or 0) / (metrics_data.total_contracts or 1) * 100,
                    "monitoring_coverage": (metrics_data.monitored_contracts or 0) / (metrics_data.total_contracts or 1) * 100
                }
            )
            
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid metric type"
            )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Security metrics error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.get("/trends", response_model=TrendAnalysisResponse)
async def get_trend_analysis(
    trend_type: str = Query(..., description="Type of trend analysis"),
    time_range: str = Query("30d", description="Time range for analysis"),
    current_user: User = Depends(require_permission("read:analytics")),
    db: AsyncSession = Depends(get_db)
):
    """Get trend analysis data"""
    logger.info(f"Trend analysis request by user: {current_user.email}")
    
    try:
        # Calculate time range
        end_date = datetime.utcnow()
        if time_range == "7d":
            start_date = end_date - timedelta(days=7)
            interval = "day"
        elif time_range == "30d":
            start_date = end_date - timedelta(days=30)
            interval = "day"
        elif time_range == "90d":
            start_date = end_date - timedelta(days=90)
            interval = "week"
        else:
            start_date = end_date - timedelta(days=30)
            interval = "day"
        
        if trend_type == "alert_trends":
            # Alert trends over time
            alert_trends = await db.execute(
                select(
                    func.date_trunc(interval, Alert.created_at).label("period"),
                    func.count(Alert.id).label("count"),
                    func.count(Alert.id).filter(Alert.severity == "critical").label("critical_count"),
                    func.count(Alert.id).filter(Alert.severity == "high").label("high_count")
                )
                .where(Alert.created_at >= start_date)
                .group_by(func.date_trunc(interval, Alert.created_at))
                .order_by(func.date_trunc(interval, Alert.created_at))
            )
            trends_data = alert_trends.all()
            
            return TrendAnalysisResponse(
                trend_type="alert_trends",
                time_range=time_range,
                data=[{
                    "period": trend.period.isoformat(),
                    "total": trend.count,
                    "critical": trend.critical_count,
                    "high": trend.high_count
                } for trend in trends_data]
            )
            
        elif trend_type == "incident_trends":
            # Incident trends over time
            incident_trends = await db.execute(
                select(
                    func.date_trunc(interval, Incident.created_at).label("period"),
                    func.count(Incident.id).label("count"),
                    func.count(Incident.id).filter(Incident.severity == "critical").label("critical_count"),
                    func.count(Incident.id).filter(Incident.status == "resolved").label("resolved_count")
                )
                .where(Incident.created_at >= start_date)
                .group_by(func.date_trunc(interval, Incident.created_at))
                .order_by(func.date_trunc(interval, Incident.created_at))
            )
            trends_data = incident_trends.all()
            
            return TrendAnalysisResponse(
                trend_type="incident_trends",
                time_range=time_range,
                data=[{
                    "period": trend.period.isoformat(),
                    "total": trend.count,
                    "critical": trend.critical_count,
                    "resolved": trend.resolved_count
                } for trend in trends_data]
            )
            
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid trend type"
            )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Trend analysis error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.get("/risk-assessment", response_model=RiskAssessmentResponse)
async def get_risk_assessment(
    assessment_type: str = Query(..., description="Type of risk assessment"),
    current_user: User = Depends(require_permission("read:analytics")),
    db: AsyncSession = Depends(get_db)
):
    """Get risk assessment data"""
    logger.info(f"Risk assessment request by user: {current_user.email}")
    
    try:
        if assessment_type == "overall_risk":
            # Overall security risk assessment
            # TODO: Implement comprehensive risk calculation based on multiple factors
            
            risk_factors = {
                "alert_volume": 0.3,
                "incident_frequency": 0.25,
                "contract_vulnerabilities": 0.2,
                "threat_intelligence": 0.15,
                "response_times": 0.1
            }
            
            # Calculate risk scores for each factor
            alert_risk = await calculate_alert_risk(db)
            incident_risk = await calculate_incident_risk(db)
            contract_risk = await calculate_contract_risk(db)
            
            overall_risk_score = (
                alert_risk * risk_factors["alert_volume"] +
                incident_risk * risk_factors["incident_frequency"] +
                contract_risk * risk_factors["contract_vulnerabilities"]
            )
            
            return RiskAssessmentResponse(
                assessment_type="overall_risk",
                risk_score=overall_risk_score,
                risk_level=get_risk_level(overall_risk_score),
                risk_factors={
                    "alert_risk": alert_risk,
                    "incident_risk": incident_risk,
                    "contract_risk": contract_risk
                },
                recommendations=[
                    "Implement additional monitoring for high-risk areas",
                    "Review and update security policies",
                    "Conduct security awareness training"
                ]
            )
            
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid assessment type"
            )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Risk assessment error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

async def calculate_alert_risk(db: AsyncSession) -> float:
    """Calculate risk score based on alert data"""
    try:
        # Get alert statistics for last 30 days
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=30)
        
        alert_stats = await db.execute(
            select(
                func.count(Alert.id).label("total_alerts"),
                func.count(Alert.id).filter(Alert.severity == "critical").label("critical_alerts"),
                func.count(Alert.id).filter(Alert.severity == "high").label("high_alerts")
            ).where(Alert.created_at >= start_date)
        )
        stats = alert_stats.first()
        
        # Calculate risk score (0-100)
        total_alerts = stats.total_alerts or 0
        critical_alerts = stats.critical_alerts or 0
        high_alerts = stats.high_alerts or 0
        
        if total_alerts == 0:
            return 0.0
        
        risk_score = (critical_alerts * 3 + high_alerts * 2) / total_alerts * 100
        return min(risk_score, 100.0)
        
    except Exception:
        return 50.0  # Default risk score

async def calculate_incident_risk(db: AsyncSession) -> float:
    """Calculate risk score based on incident data"""
    try:
        # Get incident statistics for last 30 days
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=30)
        
        incident_stats = await db.execute(
            select(
                func.count(Incident.id).label("total_incidents"),
                func.count(Incident.id).filter(Incident.severity == "critical").label("critical_incidents"),
                func.count(Incident.id).filter(Incident.status == "active").label("active_incidents")
            ).where(Incident.created_at >= start_date)
        )
        stats = incident_stats.first()
        
        # Calculate risk score (0-100)
        total_incidents = stats.total_incidents or 0
        critical_incidents = stats.critical_incidents or 0
        active_incidents = stats.active_incidents or 0
        
        if total_incidents == 0:
            return 0.0
        
        risk_score = (critical_incidents * 2 + active_incidents) / total_incidents * 100
        return min(risk_score, 100.0)
        
    except Exception:
        return 50.0  # Default risk score

async def calculate_contract_risk(db: AsyncSession) -> float:
    """Calculate risk score based on smart contract data"""
    try:
        contract_stats = await db.execute(
            select(
                func.count(SmartContract.id).label("total_contracts"),
                func.count(SmartContract.id).filter(SmartContract.security_score < 50).label("high_risk_contracts"),
                func.avg(SmartContract.security_score).label("avg_security_score")
            )
        )
        stats = contract_stats.first()
        
        # Calculate risk score (0-100)
        total_contracts = stats.total_contracts or 0
        high_risk_contracts = stats.high_risk_contracts or 0
        avg_security_score = stats.avg_security_score or 50
        
        if total_contracts == 0:
            return 0.0
        
        risk_score = (high_risk_contracts / total_contracts * 50) + ((100 - avg_security_score) * 0.5)
        return min(risk_score, 100.0)
        
    except Exception:
        return 50.0  # Default risk score

def get_risk_level(risk_score: float) -> str:
    """Convert risk score to risk level"""
    if risk_score >= 80:
        return "critical"
    elif risk_score >= 60:
        return "high"
    elif risk_score >= 40:
        return "medium"
    elif risk_score >= 20:
        return "low"
    else:
        return "minimal"
