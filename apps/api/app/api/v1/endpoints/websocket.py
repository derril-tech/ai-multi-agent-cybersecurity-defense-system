"""
WebSocket endpoints for real-time communication in SentinelMesh AI
"""

import json
from typing import Dict, List, Optional
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends, HTTPException, status
from fastapi.security import HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.models.user import User
from app.services.auth import auth_service
from app.core.logging import get_logger

logger = get_logger(__name__)
router = APIRouter()

# WebSocket connection manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, List[WebSocket]] = {}
        self.user_connections: Dict[str, WebSocket] = {}
    
    async def connect(self, websocket: WebSocket, user_id: str, channels: List[str]):
        """Connect a user to WebSocket channels"""
        await websocket.accept()
        
        # Store connection by user
        self.user_connections[user_id] = websocket
        
        # Store connection by channels
        for channel in channels:
            if channel not in self.active_connections:
                self.active_connections[channel] = []
            self.active_connections[channel].append(websocket)
        
        logger.info(f"WebSocket connected: user={user_id}, channels={channels}")
    
    def disconnect(self, websocket: WebSocket, user_id: str, channels: List[str]):
        """Disconnect a user from WebSocket channels"""
        # Remove from user connections
        if user_id in self.user_connections:
            del self.user_connections[user_id]
        
        # Remove from channel connections
        for channel in channels:
            if channel in self.active_connections:
                if websocket in self.active_connections[channel]:
                    self.active_connections[channel].remove(websocket)
                if not self.active_connections[channel]:
                    del self.active_connections[channel]
        
        logger.info(f"WebSocket disconnected: user={user_id}, channels={channels}")
    
    async def send_personal_message(self, message: dict, user_id: str):
        """Send message to specific user"""
        if user_id in self.user_connections:
            try:
                await self.user_connections[user_id].send_text(json.dumps(message))
            except Exception as e:
                logger.error(f"Error sending personal message to {user_id}: {str(e)}")
                self.disconnect(self.user_connections[user_id], user_id, [])
    
    async def broadcast_to_channel(self, message: dict, channel: str):
        """Broadcast message to all users in a channel"""
        if channel in self.active_connections:
            disconnected = []
            for connection in self.active_connections[channel]:
                try:
                    await connection.send_text(json.dumps(message))
                except Exception as e:
                    logger.error(f"Error broadcasting to channel {channel}: {str(e)}")
                    disconnected.append(connection)
            
            # Clean up disconnected connections
            for connection in disconnected:
                if channel in self.active_connections:
                    self.active_connections[channel].remove(connection)
    
    async def broadcast_to_channels(self, message: dict, channels: List[str]):
        """Broadcast message to multiple channels"""
        for channel in channels:
            await self.broadcast_to_channel(message, channel)

manager = ConnectionManager()

async def get_current_user_ws(token: str, db: AsyncSession) -> Optional[User]:
    """Get current user from WebSocket token"""
    try:
        if not token:
            return None
        
        # Verify token and get user
        user = await auth_service.verify_token(token)
        if not user:
            return None
        
        return user
    except Exception as e:
        logger.error(f"Error verifying WebSocket token: {str(e)}")
        return None

@router.websocket("/ws/alerts")
async def websocket_alerts(
    websocket: WebSocket,
    token: str = None,
    db: AsyncSession = Depends(get_db)
):
    """WebSocket endpoint for real-time alerts"""
    user = None
    channels = []
    
    try:
        # Authenticate user
        if token:
            user = await get_current_user_ws(token, db)
        
        if not user:
            await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
            return
        
        # Determine user's alert channels based on permissions
        channels = ["alerts"]
        if "read:alerts" in user.permissions:
            channels.append("alerts:all")
        if "read:critical_alerts" in user.permissions:
            channels.append("alerts:critical")
        
        # Connect to WebSocket
        await manager.connect(websocket, str(user.id), channels)
        
        # Send initial connection confirmation
        await websocket.send_text(json.dumps({
            "type": "connection_established",
            "user_id": str(user.id),
            "channels": channels,
            "message": "Connected to alerts WebSocket"
        }))
        
        # Keep connection alive and handle messages
        while True:
            try:
                # Wait for messages from client
                data = await websocket.receive_text()
                message = json.loads(data)
                
                # Handle different message types
                if message.get("type") == "ping":
                    await websocket.send_text(json.dumps({
                        "type": "pong",
                        "timestamp": message.get("timestamp")
                    }))
                
                elif message.get("type") == "subscribe":
                    # Handle subscription to additional channels
                    new_channels = message.get("channels", [])
                    for channel in new_channels:
                        if channel not in channels and channel.startswith("alerts:"):
                            channels.append(channel)
                            if channel not in manager.active_connections:
                                manager.active_connections[channel] = []
                            manager.active_connections[channel].append(websocket)
                    
                    await websocket.send_text(json.dumps({
                        "type": "subscription_confirmed",
                        "channels": channels
                    }))
                
                elif message.get("type") == "unsubscribe":
                    # Handle unsubscription from channels
                    unsub_channels = message.get("channels", [])
                    for channel in unsub_channels:
                        if channel in channels:
                            channels.remove(channel)
                            if channel in manager.active_connections:
                                if websocket in manager.active_connections[channel]:
                                    manager.active_connections[channel].remove(websocket)
                    
                    await websocket.send_text(json.dumps({
                        "type": "unsubscription_confirmed",
                        "channels": channels
                    }))
                
            except WebSocketDisconnect:
                break
            except Exception as e:
                logger.error(f"WebSocket error: {str(e)}")
                await websocket.send_text(json.dumps({
                    "type": "error",
                    "message": "Internal server error"
                }))
    
    except WebSocketDisconnect:
        pass
    except Exception as e:
        logger.error(f"WebSocket connection error: {str(e)}")
    finally:
        # Clean up connection
        if user:
            manager.disconnect(websocket, str(user.id), channels)

@router.websocket("/ws/incidents")
async def websocket_incidents(
    websocket: WebSocket,
    token: str = None,
    db: AsyncSession = Depends(get_db)
):
    """WebSocket endpoint for real-time incidents"""
    user = None
    channels = []
    
    try:
        # Authenticate user
        if token:
            user = await get_current_user_ws(token, db)
        
        if not user:
            await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
            return
        
        # Determine user's incident channels based on permissions
        channels = ["incidents"]
        if "read:incidents" in user.permissions:
            channels.append("incidents:all")
        if "read:critical_incidents" in user.permissions:
            channels.append("incidents:critical")
        
        # Connect to WebSocket
        await manager.connect(websocket, str(user.id), channels)
        
        # Send initial connection confirmation
        await websocket.send_text(json.dumps({
            "type": "connection_established",
            "user_id": str(user.id),
            "channels": channels,
            "message": "Connected to incidents WebSocket"
        }))
        
        # Keep connection alive and handle messages
        while True:
            try:
                # Wait for messages from client
                data = await websocket.receive_text()
                message = json.loads(data)
                
                # Handle different message types
                if message.get("type") == "ping":
                    await websocket.send_text(json.dumps({
                        "type": "pong",
                        "timestamp": message.get("timestamp")
                    }))
                
                elif message.get("type") == "subscribe":
                    # Handle subscription to additional channels
                    new_channels = message.get("channels", [])
                    for channel in new_channels:
                        if channel not in channels and channel.startswith("incidents:"):
                            channels.append(channel)
                            if channel not in manager.active_connections:
                                manager.active_connections[channel] = []
                            manager.active_connections[channel].append(websocket)
                    
                    await websocket.send_text(json.dumps({
                        "type": "subscription_confirmed",
                        "channels": channels
                    }))
                
                elif message.get("type") == "unsubscribe":
                    # Handle unsubscription from channels
                    unsub_channels = message.get("channels", [])
                    for channel in unsub_channels:
                        if channel in channels:
                            channels.remove(channel)
                            if channel in manager.active_connections:
                                if websocket in manager.active_connections[channel]:
                                    manager.active_connections[channel].remove(websocket)
                    
                    await websocket.send_text(json.dumps({
                        "type": "unsubscription_confirmed",
                        "channels": channels
                    }))
                
            except WebSocketDisconnect:
                break
            except Exception as e:
                logger.error(f"WebSocket error: {str(e)}")
                await websocket.send_text(json.dumps({
                    "type": "error",
                    "message": "Internal server error"
                }))
    
    except WebSocketDisconnect:
        pass
    except Exception as e:
        logger.error(f"WebSocket connection error: {str(e)}")
    finally:
        # Clean up connection
        if user:
            manager.disconnect(websocket, str(user.id), channels)

@router.websocket("/ws/blockchain")
async def websocket_blockchain(
    websocket: WebSocket,
    token: str = None,
    db: AsyncSession = Depends(get_db)
):
    """WebSocket endpoint for real-time blockchain events"""
    user = None
    channels = []
    
    try:
        # Authenticate user
        if token:
            user = await get_current_user_ws(token, db)
        
        if not user:
            await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
            return
        
        # Determine user's blockchain channels based on permissions
        channels = ["blockchain"]
        if "read:contracts" in user.permissions:
            channels.append("blockchain:contracts")
        if "read:blockchain_events" in user.permissions:
            channels.append("blockchain:events")
        
        # Connect to WebSocket
        await manager.connect(websocket, str(user.id), channels)
        
        # Send initial connection confirmation
        await websocket.send_text(json.dumps({
            "type": "connection_established",
            "user_id": str(user.id),
            "channels": channels,
            "message": "Connected to blockchain WebSocket"
        }))
        
        # Keep connection alive and handle messages
        while True:
            try:
                # Wait for messages from client
                data = await websocket.receive_text()
                message = json.loads(data)
                
                # Handle different message types
                if message.get("type") == "ping":
                    await websocket.send_text(json.dumps({
                        "type": "pong",
                        "timestamp": message.get("timestamp")
                    }))
                
                elif message.get("type") == "subscribe_contract":
                    # Subscribe to specific contract events
                    contract_address = message.get("contract_address")
                    if contract_address:
                        channel = f"blockchain:contract:{contract_address}"
                        if channel not in channels:
                            channels.append(channel)
                            if channel not in manager.active_connections:
                                manager.active_connections[channel] = []
                            manager.active_connections[channel].append(websocket)
                        
                        await websocket.send_text(json.dumps({
                            "type": "contract_subscription_confirmed",
                            "contract_address": contract_address,
                            "channel": channel
                        }))
                
                elif message.get("type") == "unsubscribe_contract":
                    # Unsubscribe from specific contract events
                    contract_address = message.get("contract_address")
                    if contract_address:
                        channel = f"blockchain:contract:{contract_address}"
                        if channel in channels:
                            channels.remove(channel)
                            if channel in manager.active_connections:
                                if websocket in manager.active_connections[channel]:
                                    manager.active_connections[channel].remove(websocket)
                        
                        await websocket.send_text(json.dumps({
                            "type": "contract_unsubscription_confirmed",
                            "contract_address": contract_address
                        }))
                
            except WebSocketDisconnect:
                break
            except Exception as e:
                logger.error(f"WebSocket error: {str(e)}")
                await websocket.send_text(json.dumps({
                    "type": "error",
                    "message": "Internal server error"
                }))
    
    except WebSocketDisconnect:
        pass
    except Exception as e:
        logger.error(f"WebSocket connection error: {str(e)}")
    finally:
        # Clean up connection
        if user:
            manager.disconnect(websocket, str(user.id), channels)

@router.websocket("/ws/notifications")
async def websocket_notifications(
    websocket: WebSocket,
    token: str = None,
    db: AsyncSession = Depends(get_db)
):
    """WebSocket endpoint for real-time notifications"""
    user = None
    channels = []
    
    try:
        # Authenticate user
        if token:
            user = await get_current_user_ws(token, db)
        
        if not user:
            await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
            return
        
        # User-specific notification channel
        channels = [f"notifications:user:{user.id}"]
        
        # Connect to WebSocket
        await manager.connect(websocket, str(user.id), channels)
        
        # Send initial connection confirmation
        await websocket.send_text(json.dumps({
            "type": "connection_established",
            "user_id": str(user.id),
            "channels": channels,
            "message": "Connected to notifications WebSocket"
        }))
        
        # Keep connection alive and handle messages
        while True:
            try:
                # Wait for messages from client
                data = await websocket.receive_text()
                message = json.loads(data)
                
                # Handle different message types
                if message.get("type") == "ping":
                    await websocket.send_text(json.dumps({
                        "type": "pong",
                        "timestamp": message.get("timestamp")
                    }))
                
                elif message.get("type") == "mark_read":
                    # Mark notification as read
                    notification_id = message.get("notification_id")
                    # TODO: Implement notification read status update
                    
                    await websocket.send_text(json.dumps({
                        "type": "notification_marked_read",
                        "notification_id": notification_id
                    }))
                
            except WebSocketDisconnect:
                break
            except Exception as e:
                logger.error(f"WebSocket error: {str(e)}")
                await websocket.send_text(json.dumps({
                    "type": "error",
                    "message": "Internal server error"
                }))
    
    except WebSocketDisconnect:
        pass
    except Exception as e:
        logger.error(f"WebSocket connection error: {str(e)}")
    finally:
        # Clean up connection
        if user:
            manager.disconnect(websocket, str(user.id), channels)

# Utility functions for broadcasting messages
async def broadcast_alert(alert_data: dict, severity: str = None):
    """Broadcast alert to appropriate channels"""
    message = {
        "type": "alert",
        "data": alert_data,
        "timestamp": alert_data.get("created_at")
    }
    
    channels = ["alerts", "alerts:all"]
    if severity == "critical":
        channels.append("alerts:critical")
    
    await manager.broadcast_to_channels(message, channels)

async def broadcast_incident(incident_data: dict, severity: str = None):
    """Broadcast incident to appropriate channels"""
    message = {
        "type": "incident",
        "data": incident_data,
        "timestamp": incident_data.get("created_at")
    }
    
    channels = ["incidents", "incidents:all"]
    if severity == "critical":
        channels.append("incidents:critical")
    
    await manager.broadcast_to_channels(message, channels)

async def broadcast_blockchain_event(event_data: dict, contract_address: str = None):
    """Broadcast blockchain event to appropriate channels"""
    message = {
        "type": "blockchain_event",
        "data": event_data,
        "timestamp": event_data.get("timestamp")
    }
    
    channels = ["blockchain", "blockchain:events"]
    if contract_address:
        channels.append(f"blockchain:contract:{contract_address}")
    
    await manager.broadcast_to_channels(message, channels)

async def send_notification(user_id: str, notification_data: dict):
    """Send notification to specific user"""
    message = {
        "type": "notification",
        "data": notification_data,
        "timestamp": notification_data.get("created_at")
    }
    
    await manager.send_personal_message(message, user_id)
