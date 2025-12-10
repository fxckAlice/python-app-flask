from controllers.user_controller import (
    logout,
    login_page,
    register_page,
    users_page,
    profile_page,
    get_all_users,
    register_user,
    login_user,
    get_user,
    delete_user_controller
)

from controllers.article_controller import (
    articles_page,
    new_article_page,
    article_page,
    create_article_controller,
    get_article_controller,
    get_articles_controller,
    delete_article_controller
)


# ================================
# REGISTER ROUTES
# ================================

def register_routes(app):

    # ---------- USERS ----------
    # HTML pages
    app.add_url_rule("/login", view_func=login_page, methods=["GET"])
    app.add_url_rule("/register", view_func=register_page, methods=["GET"])
    app.add_url_rule("/users", view_func=users_page, methods=["GET"])
    app.add_url_rule("/users/<int:id>", view_func=profile_page, methods=["GET"])
    app.add_url_rule("/logout", view_func=logout, methods=["POST"])

    app.add_url_rule(
        "/users",
        view_func=get_all_users,
        methods=["GET"]
    )

    app.add_url_rule(
        "/users",
        view_func=register_user,
        methods=["POST"]
    )

    app.add_url_rule(
        "/login",
        view_func=login_user,
        methods=["POST"]
    )

    app.add_url_rule(
        "/users/<int:id>",
        view_func=get_user,
        methods=["GET"]
    )

    app.add_url_rule(
        "/users/<int:id>",
        view_func=delete_user_controller,
        methods=["DELETE"]
    )
    app.add_url_rule(
        "/users/<int:id>/delete",
        view_func=delete_user_controller,
        methods=["POST"]
    )

    # ---------- ARTICLES ----------
    app.add_url_rule("/articles", view_func=articles_page, methods=["GET"])
    app.add_url_rule("/articles/new", view_func=new_article_page, methods=["GET"])
    app.add_url_rule("/articles/<int:id>", view_func=article_page, methods=["GET"])
    app.add_url_rule(
        "/articles",
        view_func=create_article_controller,
        methods=["POST"]
    )

    app.add_url_rule(
        "/articles",
        view_func=get_articles_controller,
        methods=["GET"]
    )

    app.add_url_rule(
        "/articles/<int:id>",
        view_func=get_article_controller,
        methods=["GET"]
    )

    app.add_url_rule(
        "/articles/<int:id>",
        view_func=delete_article_controller,
        methods=["DELETE"]
    )
    app.add_url_rule(
        "/articles/<int:id>/delete",
        view_func=delete_article_controller,
        methods=["POST"]
    )
