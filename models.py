from sqlalchemy import Column, Integer, String, ForeignKey, Time
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
import asyncio


class Base(DeclarativeBase):
    pass


engine = create_async_engine("sqlite+aiosqlite:///redaktorbot.db", echo=True)
Async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


class User(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True)
    nickname = Column(String)
    first_name = Column(String)
    last_name = Column(String, nullable=True)


class Profile(Base):
    __tablename__ = "profile"
    user_id = Column(Integer, ForeignKey("user.id"), nullable=False, primary_key=True)
    city = Column(String, index=True)
    time = Column(Time)


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

asyncio.run(init_db())
