import hashlib
import secrets
from models.user_model import get_user_by_email
from db.connection import execute_query


# ================================
# SIMPLE PASSWORD + TOKEN LOGIC
# ================================

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def check_password(password: str, password_hash: str) -> bool:
    return hash_password(password) == password_hash


def generate_token() -> str:
    return secrets.token_hex(32)


def login(email: str, password: str):
    user = get_user_by_email(email)
    if not user:
        return None, "Invalid credentials"

    if not check_password(password, user["password_hash"]):
        return None, "Invalid credentials"

    token = generate_token()

    execute_query(
        """
        INSERT INTO sessions (user_id, token, expires_at)
        VALUES (%s, %s, NOW() + INTERVAL '7 days');
        """,
        (user["id"], token)
    )

    return {
        "token": token,
        "user": {
            "id": user["id"],
            "email": user["email"],
            "full_name": user["full_name"]
        }
    }, None


def get_user_by_token(token: str):
    session = execute_query(
        """
        SELECT user_id
        FROM sessions
        WHERE token = %s AND expires_at > NOW();
        """,
        (token,),
        fetchone=True
    )

    if not session:
        return None

    from models.user_model import get_user_by_id
    return get_user_by_id(session["user_id"])
