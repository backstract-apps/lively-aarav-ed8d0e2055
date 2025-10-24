from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    profile_picture_url = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    last_login_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Sessions(Base):
    __tablename__ = 'sessions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    session_token = Column(String, primary_key=False )
    expires_at = Column(String, primary_key=False )
    ip_address = Column(String, primary_key=False )
    user_agent = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )


class UserSettings(Base):
    __tablename__ = 'user_settings'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    theme = Column(String, primary_key=False )
    notifications_enabled = Column(Integer, primary_key=False )
    language = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


