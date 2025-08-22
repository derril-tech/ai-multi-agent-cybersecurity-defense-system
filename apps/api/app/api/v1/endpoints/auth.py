"""
Authentication endpoints for SentinelMesh AI
"""

from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from app.core.database import get_db
from app.models.user import User
from app.schemas.auth import (
    LoginRequest, RefreshRequest, RegisterRequest, ChangePasswordRequest,
    ForgotPasswordRequest, ResetPasswordRequest, MFAEnableRequest, MFADisableRequest,
    LoginResponse, RefreshResponse, UserResponse, RegisterResponse,
    PasswordChangeResponse, MFAResponse, UserData
)
from app.services.auth import auth_service
from app.core.security import get_current_user
from app.core.logging import get_logger

logger = get_logger(__name__)
router = APIRouter()
security = HTTPBearer()

@router.post("/login", response_model=LoginResponse)
async def login(request: LoginRequest, db: AsyncSession = Depends(get_db)):
    """User login endpoint"""
    logger.info(f"Login attempt for user: {request.email}")
    
    try:
        # Authenticate user
        user = await auth_service.authenticate_user(db, request.email, request.password)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password"
            )
        
        # Check if MFA is required
        if user.mfa_enabled and not request.mfa_code:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="MFA code required"
            )
        
        # Verify MFA if enabled
        if user.mfa_enabled and request.mfa_code:
            # TODO: Implement MFA verification
            pass
        
        # Generate tokens
        tokens = await auth_service.generate_tokens(user)
        
        # Update last login
        user.last_login = datetime.utcnow()
        await db.commit()
        
        logger.info(f"Successful login for user: {user.email}")
        
        return LoginResponse(
            access_token=tokens["access_token"],
            refresh_token=tokens["refresh_token"],
            token_type="bearer",
            expires_in=1800,
            user=UserData(
                id=str(user.id),
                email=user.email,
                name=user.name,
                role=user.role,
                permissions=user.permissions,
                mfa_enabled=user.mfa_enabled,
                is_verified=user.is_verified,
                last_login=user.last_login.isoformat() if user.last_login else None,
                created_at=user.created_at.isoformat() if user.created_at else None,
                updated_at=user.updated_at.isoformat() if user.updated_at else None
            )
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/refresh", response_model=RefreshResponse)
async def refresh_token(request: RefreshRequest):
    """Refresh access token endpoint"""
    logger.info("Token refresh attempt")
    
    try:
        new_token = await auth_service.refresh_access_token(request.refresh_token)
        
        return RefreshResponse(
            access_token=new_token,
            token_type="bearer",
            expires_in=1800
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Token refresh error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/register", response_model=RegisterResponse)
async def register(request: RegisterRequest, db: AsyncSession = Depends(get_db)):
    """User registration endpoint"""
    logger.info(f"Registration attempt for user: {request.email}")
    
    try:
        # Check if user already exists
        existing_user = await auth_service.get_user_by_email(db, request.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Create new user
        user = await auth_service.create_user(
            db=db,
            email=request.email,
            password=request.password,
            name=request.name,
            role="analyst"
        )
        
        logger.info(f"User registered successfully: {user.email}")
        
        return RegisterResponse(
            user=UserData(
                id=str(user.id),
                email=user.email,
                name=user.name,
                role=user.role,
                permissions=user.permissions,
                mfa_enabled=user.mfa_enabled,
                is_verified=user.is_verified,
                last_login=None,
                created_at=user.created_at.isoformat() if user.created_at else None,
                updated_at=user.updated_at.isoformat() if user.updated_at else None
            ),
            message="User registered successfully. Please check your email for verification."
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Registration error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/logout")
async def logout():
    """User logout endpoint"""
    logger.info("User logout")
    
    # TODO: Implement token blacklisting
    return {"message": "Successfully logged out"}

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    """Get current user information"""
    logger.info(f"User info request for: {current_user.email}")
    
    return UserResponse(
        user=UserData(
            id=str(current_user.id),
            email=current_user.email,
            name=current_user.name,
            role=current_user.role,
            permissions=current_user.permissions,
            mfa_enabled=current_user.mfa_enabled,
            is_verified=current_user.is_verified,
            last_login=current_user.last_login.isoformat() if current_user.last_login else None,
            created_at=current_user.created_at.isoformat() if current_user.created_at else None,
            updated_at=current_user.updated_at.isoformat() if current_user.updated_at else None
        )
    )

@router.post("/change-password", response_model=PasswordChangeResponse)
async def change_password(
    request: ChangePasswordRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Change user password"""
    logger.info(f"Password change attempt for user: {current_user.email}")
    
    try:
        # Verify current password
        if not auth_service.verify_password(request.current_password, current_user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Current password is incorrect"
            )
        
        # Update password
        await auth_service.update_user_password(db, current_user.id, request.new_password)
        
        logger.info(f"Password changed successfully for user: {current_user.email}")
        
        return PasswordChangeResponse(
            message="Password changed successfully"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Password change error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/forgot-password")
async def forgot_password(request: ForgotPasswordRequest, db: AsyncSession = Depends(get_db)):
    """Request password reset"""
    logger.info(f"Password reset request for: {request.email}")
    
    try:
        # Check if user exists
        user = await auth_service.get_user_by_email(db, request.email)
        if user:
            # TODO: Send password reset email
            pass
        
        # Always return success to prevent email enumeration
        return {"message": "If an account with that email exists, a reset link has been sent."}
        
    except Exception as e:
        logger.error(f"Forgot password error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/reset-password")
async def reset_password(request: ResetPasswordRequest, db: AsyncSession = Depends(get_db)):
    """Reset password with token"""
    logger.info("Password reset attempt")
    
    try:
        # TODO: Verify reset token and update password
        return {"message": "Password reset successfully"}
        
    except Exception as e:
        logger.error(f"Password reset error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/mfa/enable", response_model=MFAResponse)
async def enable_mfa(
    request: MFAEnableRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Enable MFA for user"""
    logger.info(f"MFA enable attempt for user: {current_user.email}")
    
    try:
        # Verify current password
        if not auth_service.verify_password(request.password, current_user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Password is incorrect"
            )
        
        # Enable MFA
        mfa_data = await auth_service.enable_mfa(db, current_user.id)
        
        logger.info(f"MFA enabled successfully for user: {current_user.email}")
        
        return MFAResponse(
            message="MFA enabled successfully",
            qr_code=mfa_data["qr_code"],
            backup_codes=mfa_data["backup_codes"]
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"MFA enable error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/mfa/disable", response_model=MFAResponse)
async def disable_mfa(
    request: MFADisableRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Disable MFA for user"""
    logger.info(f"MFA disable attempt for user: {current_user.email}")
    
    try:
        # Verify current password
        if not auth_service.verify_password(request.password, current_user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Password is incorrect"
            )
        
        # Disable MFA
        await auth_service.disable_mfa(db, current_user.id)
        
        logger.info(f"MFA disabled successfully for user: {current_user.email}")
        
        return MFAResponse(
            message="MFA disabled successfully"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"MFA disable error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.post("/mfa/verify")
async def verify_mfa_code(
    code: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Verify MFA code"""
    logger.info(f"MFA verification attempt for user: {current_user.email}")
    
    try:
        # TODO: Implement MFA verification logic
        return {"message": "MFA code verified successfully"}
        
    except Exception as e:
        logger.error(f"MFA verification error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )
