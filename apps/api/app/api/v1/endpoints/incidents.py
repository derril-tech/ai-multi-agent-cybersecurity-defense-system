"""
Incident management endpoints for SentinelMesh AI
"""

from datetime import datetime
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_
from app.core.database import get_db
from app.models.incident import Incident
from app.models.user import User
from app.schemas.incident import (
    IncidentCreate, IncidentUpdate, IncidentResponse, IncidentListResponse,
    IncidentResponseRequest, IncidentResponseResponse
)
from app.services.ai_agent import ai_agent_service
from app.core.security import get_current_user, require_permission
from app.core.logging import get_logger

logger = get_logger(__name__)
router = APIRouter()

@router.get("/", response_model=IncidentListResponse)
async def list_incidents(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    status: Optional[str] = Query(None),
    severity: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List incidents with filtering and pagination"""
    logger.info(f"List incidents request by user: {current_user.email}")
    
    try:
        # Build query
        query = select(Incident)
        
        # Apply filters
        filters = []
        if status:
            filters.append(Incident.status == status)
        if severity:
            filters.append(Incident.severity == severity)
        if search:
            search_filter = or_(
                Incident.title.ilike(f"%{search}%"),
                Incident.description.ilike(f"%{search}%"),
                Incident.type.ilike(f"%{search}%")
            )
            filters.append(search_filter)
        
        if filters:
            query = query.where(and_(*filters))
        
        # Apply pagination
        query = query.offset(skip).limit(limit).order_by(Incident.created_at.desc())
        
        # Execute query
        result = await db.execute(query)
        incidents = result.scalars().all()
        
        # Get total count
        count_query = select(Incident)
        if filters:
            count_query = count_query.where(and_(*filters))
        count_result = await db.execute(count_query)
        total = len(count_result.scalars().all())
        
        return IncidentListResponse(
            incidents=[IncidentResponse.from_orm(incident) for incident in incidents],
            total=total,
            skip=skip,
            limit=limit
        )
        
    except Exception as e:
        logger.error(f"List incidents error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.get("/{incident_id}", response_model=IncidentResponse)
async def get_incident(
    incident_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get incident by ID"""
    logger.info(f"Get incident request: {incident_id} by user: {current_user.email}")
    
    try:
        query = select(Incident).where(Incident.id == incident_id)
        result = await db.execute(query)
        incident = result.scalar_one_or_none()
        
        if not incident:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Incident not found"
            )
        
        return IncidentResponse.from_orm(incident)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Get incident error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/", response_model=IncidentResponse)
async def create_incident(
    incident_data: IncidentCreate,
    current_user: User = Depends(require_permission("write:incidents")),
    db: AsyncSession = Depends(get_db)
):
    """Create new incident"""
    logger.info(f"Create incident request by user: {current_user.email}")
    
    try:
        # Create incident
        incident = Incident(
            title=incident_data.title,
            description=incident_data.description,
            type=incident_data.type,
            severity=incident_data.severity,
            status="open",
            created_by=current_user.id
        )
        
        db.add(incident)
        await db.commit()
        await db.refresh(incident)
        
        logger.info(f"Incident created successfully: {incident.id}")
        
        return IncidentResponse.from_orm(incident)
        
    except Exception as e:
        logger.error(f"Create incident error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.put("/{incident_id}", response_model=IncidentResponse)
async def update_incident(
    incident_id: str,
    incident_data: IncidentUpdate,
    current_user: User = Depends(require_permission("write:incidents")),
    db: AsyncSession = Depends(get_db)
):
    """Update incident"""
    logger.info(f"Update incident request: {incident_id} by user: {current_user.email}")
    
    try:
        # Get incident
        query = select(Incident).where(Incident.id == incident_id)
        result = await db.execute(query)
        incident = result.scalar_one_or_none()
        
        if not incident:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Incident not found"
            )
        
        # Update fields
        update_data = incident_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(incident, field, value)
        
        incident.updated_at = datetime.utcnow()
        incident.updated_by = current_user.id
        
        await db.commit()
        await db.refresh(incident)
        
        logger.info(f"Incident updated successfully: {incident.id}")
        
        return IncidentResponse.from_orm(incident)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Update incident error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.delete("/{incident_id}")
async def delete_incident(
    incident_id: str,
    current_user: User = Depends(require_permission("delete:incidents")),
    db: AsyncSession = Depends(get_db)
):
    """Delete incident"""
    logger.info(f"Delete incident request: {incident_id} by user: {current_user.email}")
    
    try:
        # Get incident
        query = select(Incident).where(Incident.id == incident_id)
        result = await db.execute(query)
        incident = result.scalar_one_or_none()
        
        if not incident:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Incident not found"
            )
        
        # Delete incident
        await db.delete(incident)
        await db.commit()
        
        logger.info(f"Incident deleted successfully: {incident_id}")
        
        return {"message": "Incident deleted successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Delete incident error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/{incident_id}/coordinate", response_model=IncidentResponseResponse)
async def coordinate_incident_response(
    incident_id: str,
    response_request: IncidentResponseRequest,
    current_user: User = Depends(require_permission("write:incidents")),
    db: AsyncSession = Depends(get_db)
):
    """Coordinate incident response using AI agents"""
    logger.info(f"Coordinate incident response request: {incident_id} by user: {current_user.email}")
    
    try:
        # Get incident
        query = select(Incident).where(Incident.id == incident_id)
        result = await db.execute(query)
        incident = result.scalar_one_or_none()
        
        if not incident:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Incident not found"
            )
        
        # Prepare incident data for AI coordination
        incident_data = {
            "id": incident.id,
            "title": incident.title,
            "description": incident.description,
            "type": incident.type,
            "severity": incident.severity,
            "status": incident.status,
            "created_at": incident.created_at.isoformat() if incident.created_at else None,
            "response_type": response_request.response_type,
            "additional_context": response_request.additional_context
        }
        
        # Run AI coordination
        coordination_result = await ai_agent_service.coordinate_incident_response(incident_data)
        
        # Update incident with coordination results
        incident.response_plan = coordination_result.get("response_plan", {})
        incident.assigned_team = coordination_result.get("assigned_team", [])
        incident.escalation_level = coordination_result.get("escalation_level", "low")
        incident.updated_at = datetime.utcnow()
        incident.updated_by = current_user.id
        
        await db.commit()
        await db.refresh(incident)
        
        logger.info(f"Incident response coordination completed: {incident_id}")
        
        return IncidentResponseResponse(
            incident=IncidentResponse.from_orm(incident),
            coordination=coordination_result
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Coordinate incident response error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/{incident_id}/escalate", response_model=IncidentResponse)
async def escalate_incident(
    incident_id: str,
    escalation_reason: Optional[str] = None,
    current_user: User = Depends(require_permission("write:incidents")),
    db: AsyncSession = Depends(get_db)
):
    """Escalate incident"""
    logger.info(f"Escalate incident request: {incident_id} by user: {current_user.email}")
    
    try:
        # Get incident
        query = select(Incident).where(Incident.id == incident_id)
        result = await db.execute(query)
        incident = result.scalar_one_or_none()
        
        if not incident:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Incident not found"
            )
        
        # Update escalation
        incident.escalation_level = "high"
        incident.escalation_reason = escalation_reason
        incident.escalated_at = datetime.utcnow()
        incident.escalated_by = current_user.id
        incident.updated_at = datetime.utcnow()
        incident.updated_by = current_user.id
        
        await db.commit()
        await db.refresh(incident)
        
        logger.info(f"Incident escalated: {incident_id}")
        
        return IncidentResponse.from_orm(incident)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Escalate incident error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/{incident_id}/resolve", response_model=IncidentResponse)
async def resolve_incident(
    incident_id: str,
    resolution_notes: Optional[str] = None,
    current_user: User = Depends(require_permission("write:incidents")),
    db: AsyncSession = Depends(get_db)
):
    """Resolve incident"""
    logger.info(f"Resolve incident request: {incident_id} by user: {current_user.email}")
    
    try:
        # Get incident
        query = select(Incident).where(Incident.id == incident_id)
        result = await db.execute(query)
        incident = result.scalar_one_or_none()
        
        if not incident:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Incident not found"
            )
        
        # Update status
        incident.status = "resolved"
        incident.resolved_at = datetime.utcnow()
        incident.resolved_by = current_user.id
        incident.resolution_notes = resolution_notes
        incident.updated_at = datetime.utcnow()
        incident.updated_by = current_user.id
        
        await db.commit()
        await db.refresh(incident)
        
        logger.info(f"Incident resolved: {incident_id}")
        
        return IncidentResponse.from_orm(incident)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Resolve incident error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/{incident_id}/assign", response_model=IncidentResponse)
async def assign_incident(
    incident_id: str,
    assigned_to: str,
    current_user: User = Depends(require_permission("write:incidents")),
    db: AsyncSession = Depends(get_db)
):
    """Assign incident to user"""
    logger.info(f"Assign incident request: {incident_id} to {assigned_to} by user: {current_user.email}")
    
    try:
        # Get incident
        query = select(Incident).where(Incident.id == incident_id)
        result = await db.execute(query)
        incident = result.scalar_one_or_none()
        
        if not incident:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Incident not found"
            )
        
        # Update assignment
        incident.assigned_to = assigned_to
        incident.assigned_at = datetime.utcnow()
        incident.assigned_by = current_user.id
        incident.updated_at = datetime.utcnow()
        incident.updated_by = current_user.id
        
        await db.commit()
        await db.refresh(incident)
        
        logger.info(f"Incident assigned: {incident_id} to {assigned_to}")
        
        return IncidentResponse.from_orm(incident)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Assign incident error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )
