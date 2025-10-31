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
    username = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Categories(Base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    slug = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    is_trending = Column(Integer, primary_key=False )


class Articles(Base):
    __tablename__ = 'articles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    category_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    content = Column(String, primary_key=False )
    author = Column(String, primary_key=False )
    published_at = Column(DateTime, primary_key=False )
    image_url = Column(String, primary_key=False )
    view_count = Column(Integer, primary_key=False )
    like_count = Column(Integer, primary_key=False )
    comment_count = Column(Integer, primary_key=False )
    is_published = Column(Integer, primary_key=False )


class UserPreferences(Base):
    __tablename__ = 'user_preferences'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    theme_mode = Column(String, primary_key=False )
    ai_recommendations_enabled = Column(Integer, primary_key=False )
    offline_sync_enabled = Column(Integer, primary_key=False )


class UserInterests(Base):
    __tablename__ = 'user_interests'
    user_id = Column(Integer, primary_key=True )
    category_id = Column(Integer, primary_key=True )
    interest_score = Column(Integer, primary_key=False )


class Likes(Base):
    __tablename__ = 'likes'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    article_id = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Comments(Base):
    __tablename__ = 'comments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    article_id = Column(Integer, primary_key=False )
    parent_comment_id = Column(Integer, primary_key=False )
    content = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class OfflineContent(Base):
    __tablename__ = 'offline_content'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    article_id = Column(Integer, primary_key=False )
    downloaded_at = Column(DateTime, primary_key=False )


