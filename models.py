
from sqlalchemy import String, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from typing import Optional


class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(30), index=True)
    username: Mapped[Optional[str]] = mapped_column(String(30), index=True)
    password: Mapped[str] = mapped_column(String(255), nullable=False)
    

    