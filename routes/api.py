from flask import Blueprint, jsonify, request
from db import get_db

api = Blueprint("api", __name__, url_prefix="/api")


def to_dict(row):
    return {"id": row["id"], "title": row["title"], "done": bool(row["done"])}


def find_task(task_id):
    return get_db().execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()


def error(message, code):
    return jsonify({"error": message}), code


def check(data, required):
    """Базова перевірка тіла запиту. Повертає текст помилки або None."""
    if not isinstance(data, dict):
        return "Тіло запиту має бути JSON-об'єктом"
    for field in required:
        if field not in data:
            return f"Відсутнє поле {field}"
    if "title" in data and (not isinstance(data["title"], str) or not data["title"].strip()):
        return "Поле title має бути непорожнім рядком"
    if "done" in data and not isinstance(data["done"], bool):
        return "Поле done має бути true або false"
    return None


@api.get("/tasks")
def get_tasks():
    rows = get_db().execute("SELECT * FROM tasks ORDER BY id").fetchall()
    return jsonify([to_dict(r) for r in rows])


@api.get("/tasks/<int:task_id>")
def get_task(task_id):
    row = find_task(task_id)
    if row is None:
        return error("Задачу не знайдено", 404)
    return jsonify(to_dict(row))


@api.post("/tasks")
def create_task():
    data = request.get_json(silent=True)
    message = check(data, ["title"])
    if message:
        return error(message, 400)
    db = get_db()
    cur = db.execute("INSERT INTO tasks (title, done) VALUES (?, ?)",
                     (data["title"].strip(), data.get("done", False)))
    db.commit()
    return jsonify(to_dict(find_task(cur.lastrowid))), 201


def save(task_id, required):
    """Спільна логіка для PUT і PATCH."""
    row = find_task(task_id)
    if row is None:
        return error("Задачу не знайдено", 404)
    data = request.get_json(silent=True)
    message = check(data, required)
    if message:
        return error(message, 400)
    if not {"title", "done"} & data.keys():
        return error("Потрібне поле title або done", 400)
    db = get_db()
    db.execute("UPDATE tasks SET title = ?, done = ? WHERE id = ?",
               (data.get("title", row["title"]).strip(),
                data.get("done", bool(row["done"])), task_id))
    db.commit()
    return jsonify(to_dict(find_task(task_id)))


@api.put("/tasks/<int:task_id>")
def replace_task(task_id):
    return save(task_id, ["title", "done"])


@api.patch("/tasks/<int:task_id>")
def update_task(task_id):
    return save(task_id, [])


@api.delete("/tasks/<int:task_id>")
def delete_task(task_id):
    if find_task(task_id) is None:
        return error("Задачу не знайдено", 404)
    db = get_db()
    db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    db.commit()
    return "", 204
