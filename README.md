# Лабораторна робота №6. Інтеграція клієнтської частини з API

**Команда:** Андрій Полощук

## Опис
Вебсторінка «Список задач» показує задачі з API, створеного в ЛР №5, і дозволяє додавати нові через форму. Користувач бачить повідомлення про успіх або помилку.

## Ендпоінти
| Метод | Адреса | Поля |
|---|---|---|
| GET | `/api/tasks` | отримує `id`, `title`, `done` |
| POST | `/api/tasks` | надсилає `title`, `done` |

## Структура
- HTML-шаблони: `templates/base.html`, `templates/api-demo.html`
- JavaScript: `static/js/api-demo.js`
- Маршрут `/api-demo`: `app.py`

## Запуск
```
pip install -r requirements.txt
python app.py
```
Сторінка: http://127.0.0.1:5000/api-demo

## Скриншоти
![Список даних](screenshots/list.png)

![Додавання запису](screenshots/add.png)

![Успішне додавання](screenshots/success.png)

![Помилка](screenshots/error.png)

## Висновки
Створено вебсторінку, інтегровану з REST API. Для запитів використано fetch та async/await. Реалізовано валідацію форми, перевірку response.ok та повідомлення про помилки. Сторінка і API мають одне джерело, тому CORS не потрібен.
