# database/db_setup.py
from sqlalchemy import create_engine, Column, String, Integer, Date, Time, ForeignKey, TIMESTAMP
from sqlalchemy.orm import declarative_base, sessionmaker
from config import config

Base = declarative_base()

class Student(Base):
    __tablename__ = 'students'
    student_id = Column(String(80), primary_key=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    matric_no = Column(String(50), unique=True, nullable=False)
    student_class = Column(String(50))
    created_at = Column(TIMESTAMP)

class Attendance(Base):
    __tablename__ = 'attendance'
    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(String(80), ForeignKey('students.student_id', ondelete="CASCADE"), nullable=False)
    date = Column(Date, nullable=False)
    time = Column(Time, nullable=False)
    course_code = Column(String(50))
    status = Column(String(20), default='Present')
    created_at = Column(TIMESTAMP)

def get_engine():
    dbtype = config.DB_TYPE.lower()
    if dbtype == "sqlite":
        url = f"sqlite:///{config.DB_NAME}.db"
    elif dbtype in ("postgresql", "supabase"):
        # if SUPABASE_DB_URL is provided use it
        if config.SUPABASE_DB_URL:
            url = config.SUPABASE_DB_URL
        else:
            url = f"postgresql://{config.DB_USER}:{config.DB_PASSWORD}@{config.DB_HOST}:{config.DB_PORT}/{config.DB_NAME}"
    elif dbtype == "mysql":
        url = f"mysql+mysqldb://{config.DB_USER}:{config.DB_PASSWORD}@{config.DB_HOST}:{config.DB_PORT}/{config.DB_NAME}"
    else:
        raise ValueError("Unsupported DB type")
    engine = create_engine(url, echo=False, future=True)
    return engine

def init_db():
    engine = get_engine()
    Base.metadata.create_all(engine)
    return engine

def get_session():
    engine = get_engine()
    Session = sessionmaker(bind=engine, autoflush=False, future=True, expire_on_commit=False)
    return Session()
