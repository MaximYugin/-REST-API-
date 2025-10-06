# скрипт записи в базу

import json
import asyncio
from datetime import datetime
from db import AsyncSessionLocal, init_db
from models import Vacancy
from datetime import datetime, timezone


async def load_json_to_db(json_file):
    await init_db()  # создаём таблицы
    async with AsyncSessionLocal() as session:
        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        for item in data:
            # Обработка даты
            pub_str = item["published_at"]
            if pub_str.endswith("Z"):
                pub_str = pub_str[:-1] + "+00:00"
            dt = datetime.fromisoformat(pub_str)
            if dt.tzinfo is not None:
                dt = dt.astimezone(timezone.utc).replace(tzinfo=None)

            vac = Vacancy(
                id=item["id"],
                name=item["name"],
                url=item["url"],
                employer=item["employer"],
                area=item["area"],
                salary_from=item.get("salary_from"),
                salary_to=item.get("salary_to"),
                currency=item.get("currency"),
                published_at=dt
            )
            await session.merge(vac)  # merge чтобы не дублировать
        await session.commit()
    print(f"Загружено {len(data)} вакансий в базу")


if __name__ == "__main__":
    asyncio.run(load_json_to_db("vacancies_all.json"))
