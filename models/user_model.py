from db.connection import execute_query


# ================================
# USER MODEL (CRUD MINIMUM)
# ================================
def get_all_users():
    return execute_query(
        """
        SELECT id, email, full_name, created_at, updated_at
        FROM users
        ORDER BY id;
        """,
        fetch=True
    )


def create_user(email, password_hash, full_name):
    user_id = execute_query(
        """
        INSERT INTO users (email, password_hash, full_name)
        VALUES (%s, %s, %s)
        RETURNING id;
        """,
        (email, password_hash, full_name),
        fetchone=True
    )["id"]

    return get_user_by_id(user_id)


def get_user_by_id(user_id):
    return execute_query(
        """
        SELECT id, email, full_name, created_at, updated_at
        FROM users
        WHERE id = %s;
        """,
        (user_id,),
        fetchone=True
    )


def get_user_by_email(email):
    return execute_query(
        """
        SELECT *
        FROM users
        WHERE email = %s;
        """,
        (email,),
        fetchone=True
    )


def delete_user(user_id):
    execute_query(
        "DELETE FROM users WHERE id = %s;",
        (user_id,)
    )
