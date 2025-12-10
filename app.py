from flask import Flask, jsonify, request, render_template

from db.connection import get_connection
from routes.routes import register_routes
from services.auth_service import get_user_by_token

app = Flask(__name__)

register_routes(app)

@app.cli.command("init-db")
def init_db_command():
    try:
        with open("db/migrations.sql", "r", encoding="utf-8") as f:
            sql = f.read()

        conn = get_connection()
        with conn:
            with conn.cursor() as cur:
                cur.execute(sql)

        conn.close()

        print("✅ Database initialized successfully!")
    except Exception as e:
        print("❌ Database initialization failed:", e)



@app.route("/")
def home_page():
    token = request.cookies.get("token")
    user = get_user_by_token(token) if token else None
    return render_template("home.html", user=user)



if __name__ == "__main__":
    app.run(debug=True)
