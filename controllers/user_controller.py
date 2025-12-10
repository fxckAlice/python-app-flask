from flask import request, jsonify, render_template, redirect
from services.user_service import register, get_profile, delete_user, list_users
from services.auth_service import login, get_user_by_token


# ================================
# USER CONTROLLER
# ================================


# ---------- HTML PAGES ----------
def logout():
    resp = redirect("/")
    resp.delete_cookie("token")
    return resp

def login_page():
    return render_template("login.html")

def register_page():
    return render_template("register.html")

def users_page():
    users = list_users()
    return render_template("users.html", users=users)

def profile_page(id):
    user = get_profile(id)

    from services.article_service import list_articles_by_author
    articles = list_articles_by_author(id)

    return render_template("profile.html", user=user, articles=articles)



def get_all_users():
    users = list_users()
    return jsonify(users), 200

def register_user():
    email = request.form.get("email")
    password = request.form.get("password")
    full_name = request.form.get("full_name")

    user, error = register(email, password, full_name)

    if error:
        return render_template("register.html", error=error), 400

    return redirect("/login")



def login_user():
    email = request.form.get("email")
    password = request.form.get("password")

    auth, error = login(email, password)

    if error:
        return render_template("login.html", error=error), 400

    response = redirect(f"/users/{auth['user']['id']}")
    response.set_cookie("token", auth["token"])
    return response



def get_user():
    user_id = request.view_args.get("id")
    user = get_profile(user_id)

    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify(user), 200



def delete_user_controller(id):
    token = request.cookies.get("token")

    if not token:
        return redirect("/login")

    current_user = get_user_by_token(token)
    if not current_user:
        return redirect("/login")

    if current_user["id"] != id:
        return "Forbidden", 403

    delete_user(id)

    resp = redirect("/users")
    resp.delete_cookie("token")
    return resp
