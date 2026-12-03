from flask import Flask, jsonify, render_template
from db import close_db, init_db
from routes.api import api


def create_app():
    app = Flask(__name__)
    app.json.ensure_ascii = False
    init_db()
    app.register_blueprint(api)
    app.teardown_appcontext(close_db)

    # Демонстраційна сторінка клієнтської частини
    @app.route("/api-demo")
    def api_demo():
        return render_template("api-demo.html")

    # Помилки повертаються у JSON, а не HTML
    for code, text in ((404, "Ресурс не знайдено"),
                       (405, "Метод не дозволений"),
                       (500, "Внутрішня помилка сервера")):
        app.register_error_handler(
            code, lambda e, t=text, c=code: (jsonify({"error": t}), c))
    return app


if __name__ == "__main__":
    create_app().run(debug=True)
