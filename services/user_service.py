from models.user_model import (
    create_user as model_create_user,
    get_user_by_id,
    delete_user as model_delete_user,
    get_all_users as model_get_all_users
)
from db.connection import execute_query
from services.auth_service import hash_password


# ================================
# USER SERVICE: ADDING LOGIC
# ================================

def list_users():
    return model_get_all_users()


def register(email: str, password: str, full_name: str):
    if not email or "@" not in email:
        return None, "Invalid email"

    if not password or len(password) < 4:
        return None, "Password too short"
    existing = execute_query(
        "SELECT id FROM users WHERE email = %s;",
        (email,),
        fetchone=True
    )
    if existing:
        return None, "Email already used"

    password_hash = hash_password(password)
    user = model_create_user(email, password_hash, full_name)
    return user, None


def get_profile(user_id: int):
    return get_user_by_id(user_id)


def delete_user(user_id: int):
    execute_query(
        "DELETE FROM articles WHERE author_id = %s;",
        (user_id,)
    )
    model_delete_user(user_id)

    return True
