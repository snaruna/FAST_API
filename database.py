
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
db_url="postgresql://postgres:Ka9170715713%40@localhost:5432/karuna_singh"
 #   "postgresql://postgres:<your_password>@localhost:5432/karuna"
engine= create_engine(db_url)
SessionLocal= sessionmaker(autocommit=False, autoflush=False , bind=engine )
