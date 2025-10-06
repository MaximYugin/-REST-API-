from fastapi import FastAPI, Depends, Query
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from db import AsyncSessionLocal
from models import Vacancy
from schemas import VacancyBase

app = FastAPI(title="Vacancies API")

# Dependency для сессии
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

@app.get("/vacancies", response_model=List[VacancyBase])
async def get_vacancies(
    db: AsyncSession = Depends(get_db),
    q: Optional[str] = Query(None, description="Поиск по названию вакансии"),
    area: Optional[str] = Query(None, description="Фильтр по городу"),
    salary_from: Optional[int] = Query(None, description="Фильтр по минимальной зарплате"),
    sort_by: Optional[str] = Query("published_at", description="Сортировка: published_at | salary_from")
):
    stmt = select(Vacancy)

    if q:
        stmt = stmt.where(Vacancy.name.ilike(f"%{q}%"))
    if area:
        stmt = stmt.where(Vacancy.area.ilike(f"%{area}%"))
    if salary_from:
        stmt = stmt.where(Vacancy.salary_from >= salary_from)

    # Сортировка
    if sort_by == "salary_from":
        stmt = stmt.order_by(Vacancy.salary_from.desc())
    else:
        stmt = stmt.order_by(Vacancy.published_at.desc())

    result = await db.execute(stmt)
    vacancies = result.scalars().all()
    return vacancies
