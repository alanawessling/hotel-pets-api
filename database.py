
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import declarative_base, sessionmaker

conexao = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="Amandinha78@",
    host="localhost",
    port=3306,
    database="petschool"
)

engine = create_engine(conexao)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
