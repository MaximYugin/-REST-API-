# Pydantic-модели для ответа API

from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class VacancyBase(BaseModel):
    id: str
    name: str
    url: str
    employer: Optional[str]
    area: Optional[str]
    salary_from: Optional[int]
    salary_to: Optional[int]
    currency: Optional[str]
    published_at: datetime

    class Config:
        orm_mode = True
