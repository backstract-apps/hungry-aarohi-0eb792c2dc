from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return None
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            return None


async def get_categories(db: Session):

    query = db.query(models.Categories)

    categories_all = query.all()
    categories_all = (
        [new_data.to_dict() for new_data in categories_all]
        if categories_all
        else categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_all": categories_all},
    }
    return res


async def get_user_preferences_id(db: Session, id: int):

    query = db.query(models.UserPreferences)
    query = query.filter(and_(models.UserPreferences.id == id))

    user_preferences_one = query.first()

    user_preferences_one = (
        (
            user_preferences_one.to_dict()
            if hasattr(user_preferences_one, "to_dict")
            else vars(user_preferences_one)
        )
        if user_preferences_one
        else user_preferences_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_preferences_one": user_preferences_one},
    }
    return res


async def get_likes(db: Session):

    query = db.query(models.Likes)

    likes_all = query.all()
    likes_all = (
        [new_data.to_dict() for new_data in likes_all] if likes_all else likes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"likes_all": likes_all},
    }
    return res


async def get_comments(db: Session):

    query = db.query(models.Comments)

    comments_all = query.all()
    comments_all = (
        [new_data.to_dict() for new_data in comments_all]
        if comments_all
        else comments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_all": comments_all},
    }
    return res


async def post_comments(db: Session, raw_data: schemas.PostComments):
    user_id: int = raw_data.user_id
    article_id: int = raw_data.article_id
    parent_comment_id: int = raw_data.parent_comment_id
    content: str = raw_data.content
    created_at: str = convert_to_datetime(raw_data.created_at)
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "content": content,
        "user_id": user_id,
        "article_id": article_id,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "parent_comment_id": parent_comment_id,
    }
    new_comments = models.Comments(**record_to_be_added)
    db.add(new_comments)
    db.commit()
    db.refresh(new_comments)
    comments_inserted_record = new_comments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_inserted_record": comments_inserted_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_user_interests_user_id(
    db: Session, raw_data: schemas.PutUserInterestsUserId
):
    user_id: int = raw_data.user_id
    category_id: int = raw_data.category_id
    interest_score: int = raw_data.interest_score

    query = db.query(models.UserInterests)
    query = query.filter(and_(models.UserInterests.user_id == user_id))
    user_interests_edited_record = query.first()

    if user_interests_edited_record:
        for key, value in {
            "user_id": user_id,
            "category_id": category_id,
            "interest_score": interest_score,
        }.items():
            setattr(user_interests_edited_record, key, value)

        db.commit()
        db.refresh(user_interests_edited_record)

        user_interests_edited_record = (
            user_interests_edited_record.to_dict()
            if hasattr(user_interests_edited_record, "to_dict")
            else vars(user_interests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_interests_edited_record": user_interests_edited_record},
    }
    return res


async def delete_user_interests_user_id(db: Session, user_id: int):

    query = db.query(models.UserInterests)
    query = query.filter(and_(models.UserInterests.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_interests_deleted = record_to_delete.to_dict()
    else:
        user_interests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_interests_deleted": user_interests_deleted},
    }
    return res


async def get_user_interests(db: Session):

    query = db.query(models.UserInterests)

    user_interests_all = query.all()
    user_interests_all = (
        [new_data.to_dict() for new_data in user_interests_all]
        if user_interests_all
        else user_interests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_interests_all": user_interests_all},
    }
    return res


async def get_offline_content(db: Session):

    query = db.query(models.OfflineContent)

    offline_content_all = query.all()
    offline_content_all = (
        [new_data.to_dict() for new_data in offline_content_all]
        if offline_content_all
        else offline_content_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"offline_content_all": offline_content_all},
    }
    return res


async def post_categories(db: Session, raw_data: schemas.PostCategories):
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    is_trending: int = raw_data.is_trending

    record_to_be_added = {
        "name": name,
        "slug": slug,
        "description": description,
        "is_trending": is_trending,
    }
    new_categories = models.Categories(**record_to_be_added)
    db.add(new_categories)
    db.commit()
    db.refresh(new_categories)
    categories_inserted_record = new_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_inserted_record": categories_inserted_record},
    }
    return res


async def post_offline_content(db: Session, raw_data: schemas.PostOfflineContent):
    user_id: int = raw_data.user_id
    article_id: int = raw_data.article_id
    downloaded_at: str = convert_to_datetime(raw_data.downloaded_at)

    record_to_be_added = {
        "user_id": user_id,
        "article_id": article_id,
        "downloaded_at": downloaded_at,
    }
    new_offline_content = models.OfflineContent(**record_to_be_added)
    db.add(new_offline_content)
    db.commit()
    db.refresh(new_offline_content)
    offline_content_inserted_record = new_offline_content.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"offline_content_inserted_record": offline_content_inserted_record},
    }
    return res


async def delete_articles_id(db: Session, id: int):

    query = db.query(models.Articles)
    query = query.filter(and_(models.Articles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        articles_deleted = record_to_delete.to_dict()
    else:
        articles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"articles_deleted": articles_deleted},
    }
    return res


async def post_articles(db: Session, raw_data: schemas.PostArticles):
    category_id: int = raw_data.category_id
    title: str = raw_data.title
    content: str = raw_data.content
    author: str = raw_data.author
    published_at: str = convert_to_datetime(raw_data.published_at)
    image_url: str = raw_data.image_url
    view_count: int = raw_data.view_count
    like_count: int = raw_data.like_count
    comment_count: int = raw_data.comment_count
    is_published: int = raw_data.is_published

    record_to_be_added = {
        "title": title,
        "author": author,
        "content": content,
        "image_url": image_url,
        "like_count": like_count,
        "view_count": view_count,
        "category_id": category_id,
        "is_published": is_published,
        "published_at": published_at,
        "comment_count": comment_count,
    }
    new_articles = models.Articles(**record_to_be_added)
    db.add(new_articles)
    db.commit()
    db.refresh(new_articles)
    articles_inserted_record = new_articles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"articles_inserted_record": articles_inserted_record},
    }
    return res


async def put_articles_id(db: Session, raw_data: schemas.PutArticlesId):
    id: int = raw_data.id
    category_id: int = raw_data.category_id
    title: str = raw_data.title
    content: str = raw_data.content
    author: str = raw_data.author
    published_at: str = convert_to_datetime(raw_data.published_at)
    image_url: str = raw_data.image_url
    view_count: int = raw_data.view_count
    like_count: int = raw_data.like_count
    comment_count: int = raw_data.comment_count
    is_published: int = raw_data.is_published

    query = db.query(models.Articles)
    query = query.filter(and_(models.Articles.id == id))
    articles_edited_record = query.first()

    if articles_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "author": author,
            "content": content,
            "image_url": image_url,
            "like_count": like_count,
            "view_count": view_count,
            "category_id": category_id,
            "is_published": is_published,
            "published_at": published_at,
            "comment_count": comment_count,
        }.items():
            setattr(articles_edited_record, key, value)

        db.commit()
        db.refresh(articles_edited_record)

        articles_edited_record = (
            articles_edited_record.to_dict()
            if hasattr(articles_edited_record, "to_dict")
            else vars(articles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"articles_edited_record": articles_edited_record},
    }
    return res


async def get_user_interests_user_id(db: Session, user_id: int):

    query = db.query(models.UserInterests)
    query = query.filter(and_(models.UserInterests.user_id == user_id))

    user_interests_one = query.first()

    user_interests_one = (
        (
            user_interests_one.to_dict()
            if hasattr(user_interests_one, "to_dict")
            else vars(user_interests_one)
        )
        if user_interests_one
        else user_interests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_interests_one": user_interests_one},
    }
    return res


async def put_categories_id(db: Session, raw_data: schemas.PutCategoriesId):
    id: int = raw_data.id
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    is_trending: int = raw_data.is_trending

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))
    categories_edited_record = query.first()

    if categories_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "slug": slug,
            "description": description,
            "is_trending": is_trending,
        }.items():
            setattr(categories_edited_record, key, value)

        db.commit()
        db.refresh(categories_edited_record)

        categories_edited_record = (
            categories_edited_record.to_dict()
            if hasattr(categories_edited_record, "to_dict")
            else vars(categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_edited_record": categories_edited_record},
    }
    return res


async def delete_offline_content_id(db: Session, id: int):

    query = db.query(models.OfflineContent)
    query = query.filter(and_(models.OfflineContent.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        offline_content_deleted = record_to_delete.to_dict()
    else:
        offline_content_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"offline_content_deleted": offline_content_deleted},
    }
    return res


async def post_user_interests(db: Session, raw_data: schemas.PostUserInterests):
    user_id: int = raw_data.user_id
    category_id: int = raw_data.category_id
    interest_score: int = raw_data.interest_score

    record_to_be_added = {
        "user_id": user_id,
        "category_id": category_id,
        "interest_score": interest_score,
    }
    new_user_interests = models.UserInterests(**record_to_be_added)
    db.add(new_user_interests)
    db.commit()
    db.refresh(new_user_interests)
    user_interests_inserted_record = new_user_interests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_interests_inserted_record": user_interests_inserted_record},
    }
    return res


async def get_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    comments_one = query.first()

    comments_one = (
        (
            comments_one.to_dict()
            if hasattr(comments_one, "to_dict")
            else vars(comments_one)
        )
        if comments_one
        else comments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_one": comments_one},
    }
    return res


async def put_offline_content_id(db: Session, raw_data: schemas.PutOfflineContentId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    article_id: int = raw_data.article_id
    downloaded_at: str = convert_to_datetime(raw_data.downloaded_at)

    query = db.query(models.OfflineContent)
    query = query.filter(and_(models.OfflineContent.id == id))
    offline_content_edited_record = query.first()

    if offline_content_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "article_id": article_id,
            "downloaded_at": downloaded_at,
        }.items():
            setattr(offline_content_edited_record, key, value)

        db.commit()
        db.refresh(offline_content_edited_record)

        offline_content_edited_record = (
            offline_content_edited_record.to_dict()
            if hasattr(offline_content_edited_record, "to_dict")
            else vars(offline_content_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"offline_content_edited_record": offline_content_edited_record},
    }
    return res


async def get_likes_id(db: Session, id: int):

    query = db.query(models.Likes)
    query = query.filter(and_(models.Likes.id == id))

    likes_one = query.first()

    likes_one = (
        (likes_one.to_dict() if hasattr(likes_one, "to_dict") else vars(likes_one))
        if likes_one
        else likes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"likes_one": likes_one},
    }
    return res


async def post_user_preferences(db: Session, raw_data: schemas.PostUserPreferences):
    user_id: int = raw_data.user_id
    theme_mode: str = raw_data.theme_mode
    ai_recommendations_enabled: int = raw_data.ai_recommendations_enabled
    offline_sync_enabled: int = raw_data.offline_sync_enabled

    record_to_be_added = {
        "user_id": user_id,
        "theme_mode": theme_mode,
        "offline_sync_enabled": offline_sync_enabled,
        "ai_recommendations_enabled": ai_recommendations_enabled,
    }
    new_user_preferences = models.UserPreferences(**record_to_be_added)
    db.add(new_user_preferences)
    db.commit()
    db.refresh(new_user_preferences)
    user_preferences_inserted_record = new_user_preferences.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_preferences_inserted_record": user_preferences_inserted_record},
    }
    return res


async def delete_categories_id(db: Session, id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        categories_deleted = record_to_delete.to_dict()
    else:
        categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_deleted": categories_deleted},
    }
    return res


async def get_categories_id(db: Session, id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    categories_one = query.first()

    categories_one = (
        (
            categories_one.to_dict()
            if hasattr(categories_one, "to_dict")
            else vars(categories_one)
        )
        if categories_one
        else categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_one": categories_one},
    }
    return res


async def get_offline_content_id(db: Session, id: int):

    query = db.query(models.OfflineContent)
    query = query.filter(and_(models.OfflineContent.id == id))

    offline_content_one = query.first()

    offline_content_one = (
        (
            offline_content_one.to_dict()
            if hasattr(offline_content_one, "to_dict")
            else vars(offline_content_one)
        )
        if offline_content_one
        else offline_content_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"offline_content_one": offline_content_one},
    }
    return res


async def get_user_preferences(db: Session):

    query = db.query(models.UserPreferences)

    user_preferences_all = query.all()
    user_preferences_all = (
        [new_data.to_dict() for new_data in user_preferences_all]
        if user_preferences_all
        else user_preferences_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_preferences_all": user_preferences_all},
    }
    return res


async def post_likes(db: Session, raw_data: schemas.PostLikes):
    user_id: int = raw_data.user_id
    article_id: int = raw_data.article_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "article_id": article_id,
        "created_at": created_at,
    }
    new_likes = models.Likes(**record_to_be_added)
    db.add(new_likes)
    db.commit()
    db.refresh(new_likes)
    likes_inserted_record = new_likes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"likes_inserted_record": likes_inserted_record},
    }
    return res


async def put_likes_id(db: Session, raw_data: schemas.PutLikesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    article_id: int = raw_data.article_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Likes)
    query = query.filter(and_(models.Likes.id == id))
    likes_edited_record = query.first()

    if likes_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "article_id": article_id,
            "created_at": created_at,
        }.items():
            setattr(likes_edited_record, key, value)

        db.commit()
        db.refresh(likes_edited_record)

        likes_edited_record = (
            likes_edited_record.to_dict()
            if hasattr(likes_edited_record, "to_dict")
            else vars(likes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"likes_edited_record": likes_edited_record},
    }
    return res


async def delete_likes_id(db: Session, id: int):

    query = db.query(models.Likes)
    query = query.filter(and_(models.Likes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        likes_deleted = record_to_delete.to_dict()
    else:
        likes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"likes_deleted": likes_deleted},
    }
    return res


async def get_articles(db: Session):

    query = db.query(models.Articles)

    articles_all = query.all()
    articles_all = (
        [new_data.to_dict() for new_data in articles_all]
        if articles_all
        else articles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"articles_all": articles_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "status": status,
        "username": username,
        "created_at": created_at,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "username": username,
            "created_at": created_at,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_articles_id(db: Session, id: int):

    query = db.query(models.Articles)
    query = query.filter(and_(models.Articles.id == id))

    articles_one = query.first()

    articles_one = (
        (
            articles_one.to_dict()
            if hasattr(articles_one, "to_dict")
            else vars(articles_one)
        )
        if articles_one
        else articles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"articles_one": articles_one},
    }
    return res


async def put_user_preferences_id(db: Session, raw_data: schemas.PutUserPreferencesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    theme_mode: str = raw_data.theme_mode
    ai_recommendations_enabled: int = raw_data.ai_recommendations_enabled
    offline_sync_enabled: int = raw_data.offline_sync_enabled

    query = db.query(models.UserPreferences)
    query = query.filter(and_(models.UserPreferences.id == id))
    user_preferences_edited_record = query.first()

    if user_preferences_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "theme_mode": theme_mode,
            "offline_sync_enabled": offline_sync_enabled,
            "ai_recommendations_enabled": ai_recommendations_enabled,
        }.items():
            setattr(user_preferences_edited_record, key, value)

        db.commit()
        db.refresh(user_preferences_edited_record)

        user_preferences_edited_record = (
            user_preferences_edited_record.to_dict()
            if hasattr(user_preferences_edited_record, "to_dict")
            else vars(user_preferences_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_preferences_edited_record": user_preferences_edited_record},
    }
    return res


async def delete_user_preferences_id(db: Session, id: int):

    query = db.query(models.UserPreferences)
    query = query.filter(and_(models.UserPreferences.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_preferences_deleted = record_to_delete.to_dict()
    else:
        user_preferences_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_preferences_deleted": user_preferences_deleted},
    }
    return res


async def put_comments_id(db: Session, raw_data: schemas.PutCommentsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    article_id: int = raw_data.article_id
    parent_comment_id: int = raw_data.parent_comment_id
    content: str = raw_data.content
    created_at: str = convert_to_datetime(raw_data.created_at)
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))
    comments_edited_record = query.first()

    if comments_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "user_id": user_id,
            "article_id": article_id,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "parent_comment_id": parent_comment_id,
        }.items():
            setattr(comments_edited_record, key, value)

        db.commit()
        db.refresh(comments_edited_record)

        comments_edited_record = (
            comments_edited_record.to_dict()
            if hasattr(comments_edited_record, "to_dict")
            else vars(comments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_edited_record": comments_edited_record},
    }
    return res


async def delete_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        comments_deleted = record_to_delete.to_dict()
    else:
        comments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_deleted": comments_deleted},
    }
    return res
