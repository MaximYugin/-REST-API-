# ORM модели для базы данных через SQLAlchemy

from sqlalchemy import Column, Integer, String, Text, CHAR, TIMESTAMP
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Vacancy(Base):
    __tablename__ = "vacancies"

    id = Column(String(20), primary_key=True)
    name = Column(Text, nullable=False)
    url = Column(Text, nullable=False)
    employer = Column(Text)
    area = Column(Text)
    salary_from = Column(Integer)
    salary_to = Column(Integer)
    currency = Column(CHAR(3))
    published_at = Column(TIMESTAMP)
