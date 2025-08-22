from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.config import settings
from app.models.user import User
from app.core.logging import get_logger

logger = get_logger(__name__)

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class AuthService:
    def __init__(self):
        self.secret_key = settings.SECRET_KEY
        self.algorithm = "HS256"
        self.access_token_expire_minutes = 30
        self.refresh_token_expire_days = 7

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verify a password against its hash."""
        return pwd_context.verify(plain_password, hashed_password)

    def get_password_hash(self, password: str) -> str:
        """Generate password hash."""
        return pwd_context.hash(password)

    def create_access_token(self, data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
        """Create JWT access token."""
        to_encode = data.copy()
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=self.access_token_expire_minutes)
        
        to_encode.update({"exp": expire, "type": "access"})
        encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
        return encoded_jwt

    def create_refresh_token(self, data: Dict[str, Any]) -> str:
        """Create JWT refresh token."""
        to_encode = data.copy()
        expire = datetime.utcnow() + timedelta(days=self.refresh_token_expire_days)
        to_encode.update({"exp": expire, "type": "refresh"})
        encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
        return encoded_jwt

    def verify_token(self, token: str) -> Optional[Dict[str, Any]]:
        """Verify and decode JWT token."""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return payload
        except JWTError as e:
            logger.warning(f"JWT token verification failed: {e}")
            return None

    async def authenticate_user(self, db: AsyncSession, email: str, password: str) -> Optional[User]:
        """Authenticate user with email and password."""
        try:
            # Get user by email
            result = await db.execute(select(User).where(User.email == email))
            user = result.scalar_one_or_none()
            
            if not user:
                logger.warning(f"Authentication failed: User not found for email {email}")
                return None
            
            if not self.verify_password(password, user.password_hash):
                logger.warning(f"Authentication failed: Invalid password for user {email}")
                return None
            
            if not user.is_active:
                logger.warning(f"Authentication failed: Inactive user {email}")
                return None
            
            # Update last login
            user.last_login = datetime.utcnow()
            await db.commit()
            
            logger.info(f"User {email} authenticated successfully")
            return user
            
        except Exception as e:
            logger.error(f"Authentication error for user {email}: {e}")
            return None

    async def get_user_by_id(self, db: AsyncSession, user_id: str) -> Optional[User]:
        """Get user by ID."""
        try:
            result = await db.execute(select(User).where(User.id == user_id))
            return result.scalar_one_or_none()
        except Exception as e:
            logger.error(f"Error getting user by ID {user_id}: {e}")
            return None

    async def get_user_by_email(self, db: AsyncSession, email: str) -> Optional[User]:
        """Get user by email."""
        try:
            result = await db.execute(select(User).where(User.email == email))
            return result.scalar_one_or_none()
        except Exception as e:
            logger.error(f"Error getting user by email {email}: {e}")
            return None

    async def create_user(self, db: AsyncSession, email: str, password: str, name: str, role: str = "user") -> Optional[User]:
        """Create a new user."""
        try:
            # Check if user already exists
            existing_user = await self.get_user_by_email(db, email)
            if existing_user:
                logger.warning(f"User creation failed: Email {email} already exists")
                return None
            
            # Create new user
            hashed_password = self.get_password_hash(password)
            user = User(
                email=email,
                password_hash=hashed_password,
                name=name,
                role=role,
                permissions=["read"],  # Default permissions
                organization_id="default",  # TODO: Get from context
                is_active=True,
                is_verified=False,  # TODO: Implement email verification
                mfa_enabled=False
            )
            
            db.add(user)
            await db.commit()
            await db.refresh(user)
            
            logger.info(f"User {email} created successfully")
            return user
            
        except Exception as e:
            logger.error(f"Error creating user {email}: {e}")
            await db.rollback()
            return None

    async def update_user_password(self, db: AsyncSession, user_id: str, new_password: str) -> bool:
        """Update user password."""
        try:
            user = await self.get_user_by_id(db, user_id)
            if not user:
                return False
            
            user.password_hash = self.get_password_hash(new_password)
            user.updated_at = datetime.utcnow()
            await db.commit()
            
            logger.info(f"Password updated for user {user.email}")
            return True
            
        except Exception as e:
            logger.error(f"Error updating password for user {user_id}: {e}")
            await db.rollback()
            return False

    async def enable_mfa(self, db: AsyncSession, user_id: str, mfa_secret: str) -> bool:
        """Enable MFA for user."""
        try:
            user = await self.get_user_by_id(db, user_id)
            if not user:
                return False
            
            user.mfa_enabled = True
            user.mfa_secret = mfa_secret
            user.updated_at = datetime.utcnow()
            await db.commit()
            
            logger.info(f"MFA enabled for user {user.email}")
            return True
            
        except Exception as e:
            logger.error(f"Error enabling MFA for user {user_id}: {e}")
            await db.rollback()
            return False

    async def disable_mfa(self, db: AsyncSession, user_id: str) -> bool:
        """Disable MFA for user."""
        try:
            user = await self.get_user_by_id(db, user_id)
            if not user:
                return False
            
            user.mfa_enabled = False
            user.mfa_secret = None
            user.updated_at = datetime.utcnow()
            await db.commit()
            
            logger.info(f"MFA disabled for user {user.email}")
            return True
            
        except Exception as e:
            logger.error(f"Error disabling MFA for user {user_id}: {e}")
            await db.rollback()
            return False

    def generate_tokens(self, user: User) -> Dict[str, str]:
        """Generate access and refresh tokens for user."""
        token_data = {
            "sub": str(user.id),
            "email": user.email,
            "role": user.role,
            "permissions": user.permissions
        }
        
        access_token = self.create_access_token(token_data)
        refresh_token = self.create_refresh_token(token_data)
        
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }

    async def refresh_access_token(self, db: AsyncSession, refresh_token: str) -> Optional[Dict[str, str]]:
        """Refresh access token using refresh token."""
        try:
            payload = self.verify_token(refresh_token)
            if not payload or payload.get("type") != "refresh":
                return None
            
            user_id = payload.get("sub")
            if not user_id:
                return None
            
            user = await self.get_user_by_id(db, user_id)
            if not user or not user.is_active:
                return None
            
            # Generate new tokens
            return self.generate_tokens(user)
            
        except Exception as e:
            logger.error(f"Error refreshing token: {e}")
            return None

# Global auth service instance
auth_service = AuthService()
