from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List, Optional
import json
import os
import uvicorn
from datetime import datetime

app = FastAPI(
    title="Python Glossary API",
    description="API для управления терминами Python",
    version="1.1",
    docs_url="/docs"
)

DB_FILE = "python_glossary.json"

def load_data():
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    initial_data = [
        {
            "id": 1, 
            "keyword": "декоратор", 
            "definition": "Функция @decorator", 
            "category": "функции",
            "created_at": datetime.now().isoformat()
        },
        {
            "id": 2, 
            "keyword": "генератор", 
            "definition": "Функция с yield", 
            "category": "функции",
            "created_at": datetime.now().isoformat()
        },
        {
            "id": 3, 
            "keyword": "лямбда", 
            "definition": "Анонимная функция", 
            "category": "функции",
            "created_at": datetime.now().isoformat()
        }
    ]
    save_data(initial_data)
    return initial_data

def save_data(data):
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

class Term(BaseModel):
    keyword: str = Field(..., min_length=1, max_length=100)
    definition: str = Field(..., min_length=1, max_length=500)
    category: Optional[str] = Field("общее", max_length=50)

@app.get("/")
def root():
    return {"message": "Python Glossary API", "endpoints": ["/docs", "/terms/"]}

@app.get("/terms/")
def get_all_terms():
    return load_data()

@app.get("/terms/{keyword}")
def get_term(keyword: str):
    data = load_data()
    for term in data:
        if term["keyword"].lower() == keyword.lower():
            return term
    raise HTTPException(status_code=404, detail=f"Термин '{keyword}' не найден")

@app.post("/terms/")
def create_term(term: Term):
    data = load_data()
    
    for t in data:
        if t["keyword"].lower() == term.keyword.lower():
            raise HTTPException(status_code=400, detail="Термин уже существует")
    
    new_id = max([t.get("id", 0) for t in data], default=0) + 1
    new_term = {
        "id": new_id,
        "keyword": term.keyword,
        "definition": term.definition,
        "category": term.category,
        "created_at": datetime.now().isoformat()
    }
    
    data.append(new_term)
    save_data(data)
    return new_term

@app.put("/terms/{keyword}")
def update_term(keyword: str, term: Term):
    data = load_data()
    updated = False
    
    for t in data:
        if t["keyword"].lower() == keyword.lower():
            t["definition"] = term.definition
            t["category"] = term.category
            t["updated_at"] = datetime.now().isoformat()
            updated = True
            break
    
    if not updated:
        raise HTTPException(status_code=404, detail=f"Термин '{keyword}' не найден")
    
    save_data(data)
    return {"message": f"Термин '{keyword}' обновлен"}

@app.delete("/terms/{keyword}")
def delete_term(keyword: str):
    data = load_data()
    new_data = [t for t in data if t["keyword"].lower() != keyword.lower()]
    
    if len(new_data) == len(data):
        raise HTTPException(status_code=404, detail=f"Термин '{keyword}' не найден")
    
    save_data(new_data)
    return {"message": f"Термин '{keyword}' удален", "remaining": len(new_data)}

@app.get("/search/")
def search_terms(q: str = ""):
    if not q:
        return {"message": "Укажите поисковый запрос (параметр q)"}
    
    data = load_data()
    results = []
    
    for term in data:
        if (q.lower() in term["keyword"].lower() or 
            q.lower() in term["definition"].lower()):
            results.append(term)
    
    return {
        "query": q,
        "results": results,
        "count": len(results)
    }

@app.get("/categories/")
def get_categories():
    data = load_data()
    categories = {}
    
    for term in data:
        category = term.get("category", "без категории")
        if category in categories:
            categories[category] += 1
        else:
            categories[category] = 1
    
    return {
        "categories": categories,
        "total_categories": len(categories)
    }


if __name__ == "__main__":
    import socket
    
    def find_free_port(start_port=8000):
        for port in range(start_port, 8100):
            try:
                with socket.socket() as s:
                    s.bind(('', port))
                    return port
            except OSError:
                continue
        return 8000
    
    port = find_free_port()
    
    print("=" * 50)
    print(f"Python Glossary API запускается на порту {port}...")
    print(f"Сервер: http://localhost:{port}")
    print(f"Документация: http://localhost:{port}/docs")
    print("=" * 50)
    print("Доступные эндпоинты:")
    print("  GET  /                 - Информация")
    print("  GET  /terms/           - Все термины")
    print("  GET  /terms/{keyword}  - Конкретный термин")
    print("  POST /terms/           - Создать термин")
    print("  PUT  /terms/{keyword}  - Обновить термин")
    print("  DELETE /terms/{keyword} - Удалить термин")
    print("  GET  /search/?q=...    - Поиск терминов")
    print("  GET  /categories/      - Все категории")
    print("=" * 50)
    
    uvicorn.run(app, host="0.0.0.0", port=port)