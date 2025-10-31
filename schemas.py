from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    is_trending: Optional[int]=None


class ReadCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    is_trending: Optional[int]=None
    class Config:
        from_attributes = True


class Articles(BaseModel):
    category_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    author: Optional[str]=None
    published_at: Optional[Any]=None
    image_url: Optional[str]=None
    view_count: Optional[int]=None
    like_count: Optional[int]=None
    comment_count: Optional[int]=None
    is_published: Optional[int]=None


class ReadArticles(BaseModel):
    category_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    author: Optional[str]=None
    published_at: Optional[Any]=None
    image_url: Optional[str]=None
    view_count: Optional[int]=None
    like_count: Optional[int]=None
    comment_count: Optional[int]=None
    is_published: Optional[int]=None
    class Config:
        from_attributes = True


class UserPreferences(BaseModel):
    user_id: Optional[int]=None
    theme_mode: Optional[str]=None
    ai_recommendations_enabled: Optional[int]=None
    offline_sync_enabled: Optional[int]=None


class ReadUserPreferences(BaseModel):
    user_id: Optional[int]=None
    theme_mode: Optional[str]=None
    ai_recommendations_enabled: Optional[int]=None
    offline_sync_enabled: Optional[int]=None
    class Config:
        from_attributes = True


class UserInterests(BaseModel):
    user_id: int
    category_id: int
    interest_score: Optional[int]=None


class ReadUserInterests(BaseModel):
    user_id: int
    category_id: int
    interest_score: Optional[int]=None
    class Config:
        from_attributes = True


class Likes(BaseModel):
    user_id: Optional[int]=None
    article_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadLikes(BaseModel):
    user_id: Optional[int]=None
    article_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    user_id: Optional[int]=None
    article_id: Optional[int]=None
    parent_comment_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadComments(BaseModel):
    user_id: Optional[int]=None
    article_id: Optional[int]=None
    parent_comment_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class OfflineContent(BaseModel):
    user_id: Optional[int]=None
    article_id: Optional[int]=None
    downloaded_at: Optional[Any]=None


class ReadOfflineContent(BaseModel):
    user_id: Optional[int]=None
    article_id: Optional[int]=None
    downloaded_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostComments(BaseModel):
    user_id: Optional[int]=None
    article_id: Optional[int]=None
    parent_comment_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutUserInterestsUserId(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    interest_score: Optional[int]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    is_trending: Optional[int]=None

    class Config:
        from_attributes = True



class PostOfflineContent(BaseModel):
    user_id: Optional[int]=None
    article_id: Optional[int]=None
    downloaded_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostArticles(BaseModel):
    category_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    author: Optional[str]=None
    published_at: Optional[str]=None
    image_url: Optional[str]=None
    view_count: Optional[int]=None
    like_count: Optional[int]=None
    comment_count: Optional[int]=None
    is_published: Optional[int]=None

    class Config:
        from_attributes = True



class PutArticlesId(BaseModel):
    id: Optional[int]=None
    category_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    author: Optional[str]=None
    published_at: Optional[str]=None
    image_url: Optional[str]=None
    view_count: Optional[int]=None
    like_count: Optional[int]=None
    comment_count: Optional[int]=None
    is_published: Optional[int]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    is_trending: Optional[int]=None

    class Config:
        from_attributes = True



class PostUserInterests(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    interest_score: Optional[int]=None

    class Config:
        from_attributes = True



class PutOfflineContentId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    article_id: Optional[int]=None
    downloaded_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserPreferences(BaseModel):
    user_id: Optional[int]=None
    theme_mode: Optional[str]=None
    ai_recommendations_enabled: Optional[int]=None
    offline_sync_enabled: Optional[int]=None

    class Config:
        from_attributes = True



class PostLikes(BaseModel):
    user_id: Optional[int]=None
    article_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLikesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    article_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserPreferencesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    theme_mode: Optional[str]=None
    ai_recommendations_enabled: Optional[int]=None
    offline_sync_enabled: Optional[int]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    article_id: Optional[int]=None
    parent_comment_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True

