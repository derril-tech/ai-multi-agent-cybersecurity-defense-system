"""
Main API router for SentinelMesh AI v1
"""

from fastapi import APIRouter

from app.api.v1.endpoints import auth, alerts, incidents, playbooks, contracts, intel

# Create main API router
api_router = APIRouter()

# Include all endpoint routers
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(alerts.router, prefix="/alerts", tags=["Alerts"])
api_router.include_router(incidents.router, prefix="/incidents", tags=["Incidents"])
api_router.include_router(playbooks.router, prefix="/playbooks", tags=["Playbooks"])
api_router.include_router(contracts.router, prefix="/contracts", tags=["Smart Contracts"])
api_router.include_router(intel.router, prefix="/intel", tags=["Intelligence"])

# TODO: Add more endpoint routers as they are implemented
# api_router.include_router(assets.router, prefix="/assets", tags=["Assets"])
# api_router.include_router(chains.router, prefix="/chains", tags=["Blockchain"])
# api_router.include_router(indicators.router, prefix="/indicators", tags=["Indicators"])
# api_router.include_router(actions.router, prefix="/actions", tags=["Actions"])
