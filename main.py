from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import engine
from models import Base, User
from routes import users_router
import uvicorn

@asynccontextmanager
async def lifespan(app: FastAPI):
    # 🔼 При старте приложения
    print("🔧 Создаём таблицы...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Таблицы готовы")

    yield  # ← здесь работает приложение

    # 🔽 При остановке
    print("🛑 Закрываем соединение с БД...")
    await engine.dispose()
    print("🔌 БД отключена")
    
app = FastAPI(lifespan=lifespan)

app.include_router(router=users_router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

    






