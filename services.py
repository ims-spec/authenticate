from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import Depends, HTTPException, status
from database import get_db
from models import User
from schemas import UserSchema
from jose import jwt, JWTError
from passlib.context import CryptContext
from datetime import datetime, timedelta

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# проверка пароля
def verify_password(plain_password, crypted_password):
    return pwd_context.verify(plain_password, crypted_password)

def create_jwt_token(data: dict):
    payload = {
        "sub": data["email"],
        "exp": datetime.utcnow() + timedelta(hours=1)
    }

    return jwt.encode(payload, "my_secret_key", algorithm="HS256")



async def get_all_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User))
    users = result.scalars().all()
    return {"users": users}

async def get_one_user(id: int, db:AsyncSession = Depends(get_db)):
    result = await db.execute(select(User))


async def create_user(data: UserSchema, db: AsyncSession = Depends(get_db)):
    crypted_password = pwd_context.hash(data.password)
    user = User(email=data.email, password=crypted_password, username=data.username)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

async def sign_in(email, password, db: AsyncSession = Depends(get_db)):
    # Ищем пользователя по email
    result = await db.execute(select(User).where(User.email==email))
    user = result.scalar_one_or_none()
    
    # делаем проверку
    if not user or verify_password(password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный email или пароль",
            headers={"WWW-Authenticate":"Bearer"}
        )

    # создаеём jwt
    access_token = create_jwt_token(data={"sub":user.email})
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {"email": user.email, "username": user.username}
    }
    