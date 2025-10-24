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

@router.post('/user_settings/')
async def post_user_settings(raw_data: schemas.PostUserSettings, db: Session = Depends(get_db)):
    try:
        return await service.post_user_settings(db, raw_data)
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

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/user_settings/id/')
async def delete_user_settings_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_user_settings_id(db, id)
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

@router.get('/sessions/id/')
async def get_sessions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_sessions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_settings/id/')
async def get_user_settings_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_user_settings_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/user_settings/id/')
async def put_user_settings_id(raw_data: schemas.PutUserSettingsId, db: Session = Depends(get_db)):
    try:
        return await service.put_user_settings_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_settings/')
async def get_user_settings(db: Session = Depends(get_db)):
    try:
        return await service.get_user_settings(db)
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

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/sessions/')
async def get_sessions(db: Session = Depends(get_db)):
    try:
        return await service.get_sessions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/sessions/id/')
async def put_sessions_id(raw_data: schemas.PutSessionsId, db: Session = Depends(get_db)):
    try:
        return await service.put_sessions_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/sessions/')
async def post_sessions(raw_data: schemas.PostSessions, db: Session = Depends(get_db)):
    try:
        return await service.post_sessions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/sessions/id/')
async def delete_sessions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_sessions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

