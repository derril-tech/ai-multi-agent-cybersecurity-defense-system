"""
Alert management endpoints for SentinelMesh AI
"""

from datetime import datetime
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_
from app.core.database import get_db
from app.models.alert import Alert
from app.models.user import User
from app.schemas.alert import (
    AlertCreate, AlertUpdate, AlertResponse, AlertListResponse,
    AlertAnalysisRequest, AlertAnalysisResponse
)
from app.services.ai_agent import ai_agent_service
from app.core.security import get_current_user, require_permission
from app.core.logging import get_logger

logger = get_logger(__name__)
router = APIRouter()

@router.get("/", response_model=AlertListResponse)
async def list_alerts(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    severity: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    source: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List alerts with filtering and pagination"""
    logger.info(f"List alerts request by user: {current_user.email}")
    
    try:
        # Build query
        query = select(Alert)
        
        # Apply filters
        filters = []
        if severity:
            filters.append(Alert.severity == severity)
        if status:
            filters.append(Alert.status == status)
        if source:
            filters.append(Alert.source == source)
        if search:
            search_filter = or_(
                Alert.title.ilike(f"%{search}%"),
                Alert.description.ilike(f"%{search}%"),
                Alert.source.ilike(f"%{search}%")
            )
            filters.append(search_filter)
        
        if filters:
            query = query.where(and_(*filters))
        
        # Apply pagination
        query = query.offset(skip).limit(limit).order_by(Alert.created_at.desc())
        
        # Execute query
        result = await db.execute(query)
        alerts = result.scalars().all()
        
        # Get total count
        count_query = select(Alert)
        if filters:
            count_query = count_query.where(and_(*filters))
        count_result = await db.execute(count_query)
        total = len(count_result.scalars().all())
        
        return AlertListResponse(
            alerts=[AlertResponse.from_orm(alert) for alert in alerts],
            total=total,
            skip=skip,
            limit=limit
        )
        
    except Exception as e:
        logger.error(f"List alerts error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.get("/{alert_id}", response_model=AlertResponse)
async def get_alert(
    alert_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get alert by ID"""
    logger.info(f"Get alert request: {alert_id} by user: {current_user.email}")
    
    try:
        query = select(Alert).where(Alert.id == alert_id)
        result = await db.execute(query)
        alert = result.scalar_one_or_none()
        
        if not alert:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Alert not found"
            )
        
        return AlertResponse.from_orm(alert)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Get alert error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/", response_model=AlertResponse)
async def create_alert(
    alert_data: AlertCreate,
    current_user: User = Depends(require_permission("write:alerts")),
    db: AsyncSession = Depends(get_db)
):
    """Create new alert"""
    logger.info(f"Create alert request by user: {current_user.email}")
    
    try:
        # Create alert
        alert = Alert(
            title=alert_data.title,
            description=alert_data.description,
            severity=alert_data.severity,
            source=alert_data.source,
            evidence=alert_data.evidence,
            status="open",
            created_by=current_user.id
        )
        
        db.add(alert)
        await db.commit()
        await db.refresh(alert)
        
        logger.info(f"Alert created successfully: {alert.id}")
        
        return AlertResponse.from_orm(alert)
        
    except Exception as e:
        logger.error(f"Create alert error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.put("/{alert_id}", response_model=AlertResponse)
async def update_alert(
    alert_id: str,
    alert_data: AlertUpdate,
    current_user: User = Depends(require_permission("write:alerts")),
    db: AsyncSession = Depends(get_db)
):
    """Update alert"""
    logger.info(f"Update alert request: {alert_id} by user: {current_user.email}")
    
    try:
        # Get alert
        query = select(Alert).where(Alert.id == alert_id)
        result = await db.execute(query)
        alert = result.scalar_one_or_none()
        
        if not alert:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Alert not found"
            )
        
        # Update fields
        update_data = alert_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(alert, field, value)
        
        alert.updated_at = datetime.utcnow()
        alert.updated_by = current_user.id
        
        await db.commit()
        await db.refresh(alert)
        
        logger.info(f"Alert updated successfully: {alert.id}")
        
        return AlertResponse.from_orm(alert)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Update alert error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.delete("/{alert_id}")
async def delete_alert(
    alert_id: str,
    current_user: User = Depends(require_permission("delete:alerts")),
    db: AsyncSession = Depends(get_db)
):
    """Delete alert"""
    logger.info(f"Delete alert request: {alert_id} by user: {current_user.email}")
    
    try:
        # Get alert
        query = select(Alert).where(Alert.id == alert_id)
        result = await db.execute(query)
        alert = result.scalar_one_or_none()
        
        if not alert:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Alert not found"
            )
        
        # Delete alert
        await db.delete(alert)
        await db.commit()
        
        logger.info(f"Alert deleted successfully: {alert_id}")
        
        return {"message": "Alert deleted successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Delete alert error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/{alert_id}/analyze", response_model=AlertAnalysisResponse)
async def analyze_alert(
    alert_id: str,
    analysis_request: AlertAnalysisRequest,
    current_user: User = Depends(require_permission("read:alerts")),
    db: AsyncSession = Depends(get_db)
):
    """Analyze alert using AI agents"""
    logger.info(f"Analyze alert request: {alert_id} by user: {current_user.email}")
    
    try:
        # Get alert
        query = select(Alert).where(Alert.id == alert_id)
        result = await db.execute(query)
        alert = result.scalar_one_or_none()
        
        if not alert:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Alert not found"
            )
        
        # Prepare alert data for AI analysis
        alert_data = {
            "id": alert.id,
            "title": alert.title,
            "description": alert.description,
            "severity": alert.severity,
            "source": alert.source,
            "evidence": alert.evidence,
            "status": alert.status,
            "created_at": alert.created_at.isoformat() if alert.created_at else None,
            "analysis_type": analysis_request.analysis_type,
            "additional_context": analysis_request.additional_context
        }
        
        # Run AI analysis
        analysis_result = await ai_agent_service.analyze_alert(alert_data)
        
        # Update alert with analysis results
        alert.ai_analysis = analysis_result.get("analysis", {})
        alert.risk_score = analysis_result.get("risk_score", 0)
        alert.recommendations = analysis_result.get("recommendations", [])
        alert.updated_at = datetime.utcnow()
        alert.updated_by = current_user.id
        
        await db.commit()
        await db.refresh(alert)
        
        logger.info(f"Alert analysis completed: {alert_id}")
        
        return AlertAnalysisResponse(
            alert=AlertResponse.from_orm(alert),
            analysis=analysis_result
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Analyze alert error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/{alert_id}/acknowledge", response_model=AlertResponse)
async def acknowledge_alert(
    alert_id: str,
    current_user: User = Depends(require_permission("write:alerts")),
    db: AsyncSession = Depends(get_db)
):
    """Acknowledge alert"""
    logger.info(f"Acknowledge alert request: {alert_id} by user: {current_user.email}")
    
    try:
        # Get alert
        query = select(Alert).where(Alert.id == alert_id)
        result = await db.execute(query)
        alert = result.scalar_one_or_none()
        
        if not alert:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Alert not found"
            )
        
        # Update status
        alert.status = "acknowledged"
        alert.acknowledged_at = datetime.utcnow()
        alert.acknowledged_by = current_user.id
        alert.updated_at = datetime.utcnow()
        alert.updated_by = current_user.id
        
        await db.commit()
        await db.refresh(alert)
        
        logger.info(f"Alert acknowledged: {alert_id}")
        
        return AlertResponse.from_orm(alert)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Acknowledge alert error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/{alert_id}/resolve", response_model=AlertResponse)
async def resolve_alert(
    alert_id: str,
    resolution_notes: Optional[str] = None,
    current_user: User = Depends(require_permission("write:alerts")),
    db: AsyncSession = Depends(get_db)
):
    """Resolve alert"""
    logger.info(f"Resolve alert request: {alert_id} by user: {current_user.email}")
    
    try:
        # Get alert
        query = select(Alert).where(Alert.id == alert_id)
        result = await db.execute(query)
        alert = result.scalar_one_or_none()
        
        if not alert:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Alert not found"
            )
        
        # Update status
        alert.status = "resolved"
        alert.resolved_at = datetime.utcnow()
        alert.resolved_by = current_user.id
        alert.resolution_notes = resolution_notes
        alert.updated_at = datetime.utcnow()
        alert.updated_by = current_user.id
        
        await db.commit()
        await db.refresh(alert)
        
        logger.info(f"Alert resolved: {alert_id}")
        
        return AlertResponse.from_orm(alert)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Resolve alert error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )
