from models.article_model import (
    create_article as model_create_article,
    get_article_by_id,
    get_articles_by_author,
    get_all_articles,
    delete_article as model_delete_article
)
from models.user_model import get_user_by_id


# ================================
# ARTICLE SERVICE: ADD LOGIC
# ================================

def create_article(author_id: int, title: str, body: str):
    if not title.strip():
        return None, "Title is required"

    if not body.strip():
        return None, "Body is required"

    user = get_user_by_id(author_id)
    if not user:
        return None, "Author not found"

    article = model_create_article(author_id, title, body)
    return article, None


def list_articles():
    return get_all_articles()


def list_articles_by_author(author_id: int):
    return get_articles_by_author(author_id)


def view_article(article_id: int):
    return get_article_by_id(article_id)


def delete_article(article_id: int, requester_id: int):
    article = get_article_by_id(article_id)
    if not article:
        return False, "Not found"

    if article["author_id"] != requester_id:
        return False, "Forbidden"

    model_delete_article(article_id)
    return True, None

