"""
Blockchain security endpoints for SentinelMesh AI
"""

from datetime import datetime
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_
from app.core.database import get_db
from app.models.contract import SmartContract
from app.models.user import User
from app.schemas.blockchain import (
    ContractAuditRequest, ContractAuditResponse, ContractListResponse,
    ContractResponse, ContractCreate, ContractUpdate
)
from app.services.ai_agent import ai_agent_service
from app.core.security import get_current_user, require_permission
from app.core.logging import get_logger

logger = get_logger(__name__)
router = APIRouter()

@router.get("/contracts", response_model=ContractListResponse)
async def list_contracts(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    network: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List smart contracts with filtering and pagination"""
    logger.info(f"List contracts request by user: {current_user.email}")
    
    try:
        # Build query
        query = select(SmartContract)
        
        # Apply filters
        filters = []
        if network:
            filters.append(SmartContract.network == network)
        if status:
            filters.append(SmartContract.status == status)
        if search:
            search_filter = or_(
                SmartContract.name.ilike(f"%{search}%"),
                SmartContract.address.ilike(f"%{search}%"),
                SmartContract.description.ilike(f"%{search}%")
            )
            filters.append(search_filter)
        
        if filters:
            query = query.where(and_(*filters))
        
        # Apply pagination
        query = query.offset(skip).limit(limit).order_by(SmartContract.created_at.desc())
        
        # Execute query
        result = await db.execute(query)
        contracts = result.scalars().all()
        
        # Get total count
        count_query = select(SmartContract)
        if filters:
            count_query = count_query.where(and_(*filters))
        count_result = await db.execute(count_query)
        total = len(count_result.scalars().all())
        
        return ContractListResponse(
            contracts=[ContractResponse.from_orm(contract) for contract in contracts],
            total=total,
            skip=skip,
            limit=limit
        )
        
    except Exception as e:
        logger.error(f"List contracts error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.get("/contracts/{contract_id}", response_model=ContractResponse)
async def get_contract(
    contract_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get smart contract by ID"""
    logger.info(f"Get contract request: {contract_id} by user: {current_user.email}")
    
    try:
        query = select(SmartContract).where(SmartContract.id == contract_id)
        result = await db.execute(query)
        contract = result.scalar_one_or_none()
        
        if not contract:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Contract not found"
            )
        
        return ContractResponse.from_orm(contract)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Get contract error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/contracts", response_model=ContractResponse)
async def create_contract(
    contract_data: ContractCreate,
    current_user: User = Depends(require_permission("write:contracts")),
    db: AsyncSession = Depends(get_db)
):
    """Create new smart contract"""
    logger.info(f"Create contract request by user: {current_user.email}")
    
    try:
        # Create contract
        contract = SmartContract(
            name=contract_data.name,
            address=contract_data.address,
            network=contract_data.network,
            description=contract_data.description,
            source_code=contract_data.source_code,
            abi=contract_data.abi,
            status="pending",
            created_by=current_user.id
        )
        
        db.add(contract)
        await db.commit()
        await db.refresh(contract)
        
        logger.info(f"Contract created successfully: {contract.id}")
        
        return ContractResponse.from_orm(contract)
        
    except Exception as e:
        logger.error(f"Create contract error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.put("/contracts/{contract_id}", response_model=ContractResponse)
async def update_contract(
    contract_id: str,
    contract_data: ContractUpdate,
    current_user: User = Depends(require_permission("write:contracts")),
    db: AsyncSession = Depends(get_db)
):
    """Update smart contract"""
    logger.info(f"Update contract request: {contract_id} by user: {current_user.email}")
    
    try:
        # Get contract
        query = select(SmartContract).where(SmartContract.id == contract_id)
        result = await db.execute(query)
        contract = result.scalar_one_or_none()
        
        if not contract:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Contract not found"
            )
        
        # Update fields
        update_data = contract_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(contract, field, value)
        
        contract.updated_at = datetime.utcnow()
        contract.updated_by = current_user.id
        
        await db.commit()
        await db.refresh(contract)
        
        logger.info(f"Contract updated successfully: {contract.id}")
        
        return ContractResponse.from_orm(contract)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Update contract error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.delete("/contracts/{contract_id}")
async def delete_contract(
    contract_id: str,
    current_user: User = Depends(require_permission("delete:contracts")),
    db: AsyncSession = Depends(get_db)
):
    """Delete smart contract"""
    logger.info(f"Delete contract request: {contract_id} by user: {current_user.email}")
    
    try:
        # Get contract
        query = select(SmartContract).where(SmartContract.id == contract_id)
        result = await db.execute(query)
        contract = result.scalar_one_or_none()
        
        if not contract:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Contract not found"
            )
        
        # Delete contract
        await db.delete(contract)
        await db.commit()
        
        logger.info(f"Contract deleted successfully: {contract_id}")
        
        return {"message": "Contract deleted successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Delete contract error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/contracts/{contract_id}/audit", response_model=ContractAuditResponse)
async def audit_contract(
    contract_id: str,
    audit_request: ContractAuditRequest,
    current_user: User = Depends(require_permission("read:contracts")),
    db: AsyncSession = Depends(get_db)
):
    """Audit smart contract using AI agents"""
    logger.info(f"Audit contract request: {contract_id} by user: {current_user.email}")
    
    try:
        # Get contract
        query = select(SmartContract).where(SmartContract.id == contract_id)
        result = await db.execute(query)
        contract = result.scalar_one_or_none()
        
        if not contract:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Contract not found"
            )
        
        # Prepare contract data for AI audit
        contract_data = {
            "id": contract.id,
            "name": contract.name,
            "address": contract.address,
            "network": contract.network,
            "description": contract.description,
            "source_code": contract.source_code,
            "abi": contract.abi,
            "audit_type": audit_request.audit_type,
            "additional_context": audit_request.additional_context
        }
        
        # Run AI audit
        audit_result = await ai_agent_service.audit_smart_contract(contract_data)
        
        # Update contract with audit results
        contract.security_score = audit_result.get("security_score", 0)
        contract.vulnerabilities = audit_result.get("vulnerabilities", [])
        contract.recommendations = audit_result.get("recommendations", [])
        contract.audit_report = audit_result.get("audit_report", {})
        contract.last_audited_at = datetime.utcnow()
        contract.last_audited_by = current_user.id
        contract.updated_at = datetime.utcnow()
        contract.updated_by = current_user.id
        
        await db.commit()
        await db.refresh(contract)
        
        logger.info(f"Contract audit completed: {contract_id}")
        
        return ContractAuditResponse(
            contract=ContractResponse.from_orm(contract),
            audit=audit_result
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Audit contract error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/contracts/{contract_id}/monitor")
async def start_contract_monitoring(
    contract_id: str,
    monitoring_config: dict,
    current_user: User = Depends(require_permission("write:contracts")),
    db: AsyncSession = Depends(get_db)
):
    """Start monitoring smart contract for security events"""
    logger.info(f"Start contract monitoring request: {contract_id} by user: {current_user.email}")
    
    try:
        # Get contract
        query = select(SmartContract).where(SmartContract.id == contract_id)
        result = await db.execute(query)
        contract = result.scalar_one_or_none()
        
        if not contract:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Contract not found"
            )
        
        # Update monitoring status
        contract.monitoring_enabled = True
        contract.monitoring_config = monitoring_config
        contract.monitoring_started_at = datetime.utcnow()
        contract.monitoring_started_by = current_user.id
        contract.updated_at = datetime.utcnow()
        contract.updated_by = current_user.id
        
        await db.commit()
        await db.refresh(contract)
        
        logger.info(f"Contract monitoring started: {contract_id}")
        
        return {
            "message": "Contract monitoring started successfully",
            "contract_id": contract_id
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Start contract monitoring error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/contracts/{contract_id}/monitor/stop")
async def stop_contract_monitoring(
    contract_id: str,
    current_user: User = Depends(require_permission("write:contracts")),
    db: AsyncSession = Depends(get_db)
):
    """Stop monitoring smart contract"""
    logger.info(f"Stop contract monitoring request: {contract_id} by user: {current_user.email}")
    
    try:
        # Get contract
        query = select(SmartContract).where(SmartContract.id == contract_id)
        result = await db.execute(query)
        contract = result.scalar_one_or_none()
        
        if not contract:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Contract not found"
            )
        
        # Update monitoring status
        contract.monitoring_enabled = False
        contract.monitoring_stopped_at = datetime.utcnow()
        contract.monitoring_stopped_by = current_user.id
        contract.updated_at = datetime.utcnow()
        contract.updated_by = current_user.id
        
        await db.commit()
        await db.refresh(contract)
        
        logger.info(f"Contract monitoring stopped: {contract_id}")
        
        return {
            "message": "Contract monitoring stopped successfully",
            "contract_id": contract_id
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Stop contract monitoring error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.get("/networks")
async def get_supported_networks(
    current_user: User = Depends(get_current_user)
):
    """Get list of supported blockchain networks"""
    logger.info(f"Get supported networks request by user: {current_user.email}")
    
    try:
        # TODO: Implement actual network list
        networks = [
            {
                "id": "ethereum",
                "name": "Ethereum",
                "chain_id": 1,
                "rpc_url": "https://mainnet.infura.io/v3/",
                "explorer_url": "https://etherscan.io"
            },
            {
                "id": "polygon",
                "name": "Polygon",
                "chain_id": 137,
                "rpc_url": "https://polygon-rpc.com",
                "explorer_url": "https://polygonscan.com"
            },
            {
                "id": "bsc",
                "name": "Binance Smart Chain",
                "chain_id": 56,
                "rpc_url": "https://bsc-dataseed.binance.org",
                "explorer_url": "https://bscscan.com"
            }
        ]
        
        return {"networks": networks}
        
    except Exception as e:
        logger.error(f"Get supported networks error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.get("/events")
async def get_blockchain_events(
    network: Optional[str] = Query(None),
    contract_address: Optional[str] = Query(None),
    event_type: Optional[str] = Query(None),
    start_date: Optional[datetime] = Query(None),
    end_date: Optional[datetime] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get blockchain security events"""
    logger.info(f"Get blockchain events request by user: {current_user.email}")
    
    try:
        # TODO: Implement actual blockchain event retrieval
        # This would typically involve querying blockchain nodes or APIs
        
        mock_events = [
            {
                "id": "event_123",
                "network": "ethereum",
                "contract_address": "0x1234567890abcdef",
                "event_type": "suspicious_transaction",
                "timestamp": "2024-01-15T10:30:00Z",
                "details": {
                    "from": "0xabcdef1234567890",
                    "to": "0x1234567890abcdef",
                    "value": "1000000000000000000",
                    "gas_used": "21000"
                },
                "severity": "medium",
                "status": "investigating"
            }
        ]
        
        return {"events": mock_events}
        
    except Exception as e:
        logger.error(f"Get blockchain events error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )
