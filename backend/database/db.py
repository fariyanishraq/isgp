from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker, DeclarativeBase
from config.settings import get_settings

settings = get_settings()

conn_args = {"check_same_thread"} if settings.db_path.startswith("sqlite+aiosqlite") else{}
engine = create_engine(url=settings.db_path, connect_args=conn_args, echo= False)
session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine )