from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/categories/')
async def get_categories(db: Session = Depends(get_db)):
    try:
        return await service.get_categories(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_preferences/id/')
async def get_user_preferences_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_user_preferences_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/likes/')
async def get_likes(db: Session = Depends(get_db)):
    try:
        return await service.get_likes(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/comments/')
async def get_comments(db: Session = Depends(get_db)):
    try:
        return await service.get_comments(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/comments/')
async def post_comments(raw_data: schemas.PostComments, db: Session = Depends(get_db)):
    try:
        return await service.post_comments(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/user_interests/user_id/')
async def put_user_interests_user_id(raw_data: schemas.PutUserInterestsUserId, db: Session = Depends(get_db)):
    try:
        return await service.put_user_interests_user_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/user_interests/user_id/')
async def delete_user_interests_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_user_interests_user_id(db, user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_interests/')
async def get_user_interests(db: Session = Depends(get_db)):
    try:
        return await service.get_user_interests(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/offline_content/')
async def get_offline_content(db: Session = Depends(get_db)):
    try:
        return await service.get_offline_content(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/categories/')
async def post_categories(raw_data: schemas.PostCategories, db: Session = Depends(get_db)):
    try:
        return await service.post_categories(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/offline_content/')
async def post_offline_content(raw_data: schemas.PostOfflineContent, db: Session = Depends(get_db)):
    try:
        return await service.post_offline_content(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/articles/id/')
async def delete_articles_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_articles_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/articles/')
async def post_articles(raw_data: schemas.PostArticles, db: Session = Depends(get_db)):
    try:
        return await service.post_articles(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/articles/id/')
async def put_articles_id(raw_data: schemas.PutArticlesId, db: Session = Depends(get_db)):
    try:
        return await service.put_articles_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_interests/user_id/')
async def get_user_interests_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_user_interests_user_id(db, user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/categories/id/')
async def put_categories_id(raw_data: schemas.PutCategoriesId, db: Session = Depends(get_db)):
    try:
        return await service.put_categories_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/offline_content/id/')
async def delete_offline_content_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_offline_content_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/user_interests/')
async def post_user_interests(raw_data: schemas.PostUserInterests, db: Session = Depends(get_db)):
    try:
        return await service.post_user_interests(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/comments/id/')
async def get_comments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_comments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/offline_content/id/')
async def put_offline_content_id(raw_data: schemas.PutOfflineContentId, db: Session = Depends(get_db)):
    try:
        return await service.put_offline_content_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/likes/id/')
async def get_likes_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_likes_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/user_preferences/')
async def post_user_preferences(raw_data: schemas.PostUserPreferences, db: Session = Depends(get_db)):
    try:
        return await service.post_user_preferences(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/categories/id/')
async def delete_categories_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_categories_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/categories/id/')
async def get_categories_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_categories_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/offline_content/id/')
async def get_offline_content_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_offline_content_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_preferences/')
async def get_user_preferences(db: Session = Depends(get_db)):
    try:
        return await service.get_user_preferences(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/likes/')
async def post_likes(raw_data: schemas.PostLikes, db: Session = Depends(get_db)):
    try:
        return await service.post_likes(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/likes/id/')
async def put_likes_id(raw_data: schemas.PutLikesId, db: Session = Depends(get_db)):
    try:
        return await service.put_likes_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/likes/id/')
async def delete_likes_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_likes_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/articles/')
async def get_articles(db: Session = Depends(get_db)):
    try:
        return await service.get_articles(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/articles/id/')
async def get_articles_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_articles_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/user_preferences/id/')
async def put_user_preferences_id(raw_data: schemas.PutUserPreferencesId, db: Session = Depends(get_db)):
    try:
        return await service.put_user_preferences_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/user_preferences/id/')
async def delete_user_preferences_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_user_preferences_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/comments/id/')
async def put_comments_id(raw_data: schemas.PutCommentsId, db: Session = Depends(get_db)):
    try:
        return await service.put_comments_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/comments/id/')
async def delete_comments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_comments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

