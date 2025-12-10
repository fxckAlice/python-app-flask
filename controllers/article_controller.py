from flask import request, jsonify, render_template, redirect
from services.article_service import (
    create_article, list_articles,
    list_articles_by_author, view_article,
    delete_article
)
from services.auth_service import get_user_by_token


# ================================
# ARTICLE CONTROLLER
# ================================
def articles_page():
    articles = list_articles()
    return render_template("articles.html", articles=articles)


def new_article_page():
    token = request.cookies.get("token")
    if not token:
        return redirect("/login")

    user = get_user_by_token(token)
    if not user:
        return redirect("/login")

    return render_template("new_article.html")


def article_page(id):
    article = view_article(id)
    if not article:
        return "Article not found", 404

    # проверяем, может ли текущий пользователь удалять
    token = request.cookies.get("token")
    current_user = get_user_by_token(token) if token else None

    can_delete = current_user and current_user["id"] == article["author_id"]

    return render_template("article.html", article=article, can_delete=can_delete)

def create_article_controller():
    token = request.cookies.get("token")
    if not token:
        return redirect("/login")

    user = get_user_by_token(token)
    if not user:
        return redirect("/login")

    title = request.form.get("title")
    body = request.form.get("body")

    article, error = create_article(user["id"], title, body)

    if error:
        return render_template("new_article.html", error=error), 400

    return redirect(f"/articles/{article['id']}")


def get_article_controller():
    article_id = request.view_args.get("id")
    article = view_article(article_id)

    if not article:
        return jsonify({"error": "Article not found"}), 404

    return jsonify(article), 200


def get_articles_controller():
    author_id = request.args.get("author_id")

    if author_id:
        articles = list_articles_by_author(author_id)
    else:
        articles = list_articles()

    return jsonify(articles), 200


def delete_article_controller(id):
    token = request.cookies.get("token")
    if not token:
        return redirect("/login")

    user = get_user_by_token(token)
    if not user:
        return redirect("/login")

    ok, error = delete_article(id, user["id"])

    if not ok:
        return error, 403

    return redirect("/articles")
