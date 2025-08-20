from fastapi import APIRouter, Depends
from services import get_all_users, create_user, sign_in
from database import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models import User
from schemas import UserSchema


users_router = APIRouter(prefix="/users", tags=["User"])


# @users_router.get("/all")
# async def get_users(db: AsyncSession = Depends(get_db)):
#     result = await db.execute(select(User))
#     users = result.scalars().all()
#     return {"users": users}

@users_router.get("/all")
async def get_users(db: AsyncSession = Depends(get_db)):
    users = await get_all_users(db)
    return users
    
@users_router.post("/create")
async def create(data: UserSchema, db: AsyncSession = Depends(get_db)):
    new_user = await create_user(data, db)
    return new_user

@users_router.post("login")
async def login(email:str, password:str, db:AsyncSession = Depends(get_db)):
    enter = await sign_in(email, password, db)