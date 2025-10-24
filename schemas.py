from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    profile_picture_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    last_login_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    profile_picture_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    last_login_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Sessions(BaseModel):
    user_id: Optional[int]=None
    session_token: Optional[str]=None
    expires_at: Optional[Any]=None
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    created_at: Optional[Any]=None


class ReadSessions(BaseModel):
    user_id: Optional[int]=None
    session_token: Optional[str]=None
    expires_at: Optional[Any]=None
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class UserSettings(BaseModel):
    user_id: Optional[int]=None
    theme: Optional[str]=None
    notifications_enabled: Optional[int]=None
    language: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUserSettings(BaseModel):
    user_id: Optional[int]=None
    theme: Optional[str]=None
    notifications_enabled: Optional[int]=None
    language: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUserSettings(BaseModel):
    user_id: Optional[int]=None
    theme: Optional[str]=None
    notifications_enabled: Optional[int]=None
    language: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    profile_picture_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    last_login_at: Optional[str]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserSettingsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    theme: Optional[str]=None
    notifications_enabled: Optional[int]=None
    language: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    profile_picture_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    last_login_at: Optional[str]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSessionsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    session_token: Optional[str]=None
    expires_at: Optional[str]=None
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSessions(BaseModel):
    user_id: Optional[int]=None
    session_token: Optional[str]=None
    expires_at: Optional[str]=None
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True

