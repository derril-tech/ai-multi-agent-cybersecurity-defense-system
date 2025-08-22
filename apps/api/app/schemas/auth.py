from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict, Any
from datetime import datetime

# Request Models
class LoginRequest(BaseModel):
    email: EmailStr
    password: str
    mfa_code: Optional[str] = None

class RefreshRequest(BaseModel):
    refresh_token: str

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    name: str
    role: Optional[str] = "user"
    organization: Optional[str] = None

class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str

class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str

class MFAEnableRequest(BaseModel):
    mfa_secret: str
    mfa_code: str

class MFADisableRequest(BaseModel):
    mfa_code: str

# Response Models
class UserData(BaseModel):
    id: str
    email: str
    name: str
    role: str
    permissions: List[str]
    mfa_enabled: bool
    is_verified: bool
    last_login: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

class TokenData(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str

class LoginResponse(BaseModel):
    success: bool
    message: str
    data: Dict[str, Any]

class RefreshResponse(BaseModel):
    success: bool
    message: str
    data: TokenData

class UserResponse(BaseModel):
    success: bool
    message: str
    data: Dict[str, Any]

class RegisterResponse(BaseModel):
    success: bool
    message: str
    data: Dict[str, Any]

class PasswordChangeResponse(BaseModel):
    success: bool
    message: str

class MFAResponse(BaseModel):
    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None
