import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()
URL_CONEXION = os.getenv("DATABASE_URL")

motor = create_engine(URL_CONEXION)
Sesionlocal = sessionmaker(autocommit=False, autoflush=False, bind=motor)
base = declarative_base()

def obtener_sesion():
    db= Sesionlocal()
    try: 
        yield db 
    finally:
        db.close()

