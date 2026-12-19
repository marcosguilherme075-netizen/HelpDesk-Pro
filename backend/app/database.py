import os

from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy import text
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

caminho_env = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(caminho_env)

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL não encontrada no arquivo .env")

engine = create_engine(DATABASE_URL)

with engine.connect() as conexao:
    resultado = conexao.execute(text("SELECT 1"))
    print("Conexão com PostgreSQL funcionando!")

Base = declarative_base()    
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)