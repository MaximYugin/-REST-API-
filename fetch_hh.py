import requests
import json
import time

API_URL = "https://api.hh.ru/vacancies"

def fetch_page(query="Python", per_page=5, page=0):
    params = {
        "text": query,
        "per_page": per_page,
        "page": page
    }
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/118.0 Safari/537.36"
    }
    resp = requests.get(API_URL, params=params, headers=headers, timeout=10)
    resp.raise_for_status()
    return resp.json()

def extract(item):
    salary = item.get("salary") or {}
    return {
        "id": item.get("id"),
        "name": item.get("name"),
        "url": item.get("alternate_url"),
        "employer": (item.get("employer") or {}).get("name"),
        "area": (item.get("area") or {}).get("name"),
        "salary_from": salary.get("from"),
        "salary_to": salary.get("to"),
        "currency": salary.get("currency"),
        "published_at": item.get("published_at"),
    }

def main():
    all_items = []
    for page in range(3):  # первые 3 страницы
        data = fetch_page(query="Python", per_page=20, page=page)
        items = [extract(i) for i in data.get("items", [])]
        all_items.extend(items)
        print(f"Страница {page} → {len(items)} вакансий")
        time.sleep(1)  # пауза, чтобы не заспамить API

    with open("vacancies_all.json", "w", encoding="utf-8") as f:
        json.dump(all_items, f, ensure_ascii=False, indent=2)

    print(f"Saved {len(all_items)} vacancies to vacancies_all.json")

if __name__ == "__main__":
    main()

