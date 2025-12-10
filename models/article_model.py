from db.connection import execute_query


# ================================
# ARTICLE MODEL (CRUD)
# ================================

def create_article(author_id, title, body):
    article_id = execute_query(
        """
        INSERT INTO articles (author_id, title, body)
        VALUES (%s, %s, %s)
        RETURNING id;
        """,
        (author_id, title, body),
        fetchone=True
    )["id"]

    return get_article_by_id(article_id)


def get_article_by_id(article_id):
    return execute_query(
        """
        SELECT a.id,
               a.title,
               a.body,
               a.author_id,
               a.created_at,
               a.updated_at,
               u.full_name AS author_name
        FROM articles a
        JOIN users u ON u.id = a.author_id
        WHERE a.id = %s;
        """,
        (article_id,),
        fetchone=True
    )


def get_articles_by_author(author_id):
    return execute_query(
        """
        SELECT id, title, body, created_at, updated_at
        FROM articles
        WHERE author_id = %s
        ORDER BY created_at DESC;
        """,
        (author_id,),
        fetch=True
    )


def get_all_articles():
    return execute_query(
        """
        SELECT a.id,
               a.title,
               SUBSTRING(a.body FOR 200) AS preview,
               a.created_at,
               u.full_name AS author_name
        FROM articles a
        JOIN users u ON u.id = a.author_id
        ORDER BY a.created_at DESC;
        """,
        fetch=True
    )


def delete_article(article_id):
    execute_query(
        "DELETE FROM articles WHERE id = %s;",
        (article_id,)
    )
