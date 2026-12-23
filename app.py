
import sqlite3
import hashlib
import secrets
import hmac
import html


# 1. SQL Injection Protection
def get_user_by_username(connection, username):
    cursor = connection.cursor()
    cursor.execute(
        "SELECT id, username FROM users WHERE username = ?",
        (username,)
    )
    return cursor.fetchone()


# 2. Cross-Site Scripting (XSS) Protection
def render_comment(comment):
    return html.escape(comment, quote=True)


# 3. Broken Access Control / IDOR Protection
def get_document_for_user(connection, document_id, current_user_id):
    cursor = connection.cursor()
    cursor.execute(
        "SELECT id, owner_id, content FROM documents "
        "WHERE id = ? AND owner_id = ?",
        (document_id, current_user_id)
    )
    document = cursor.fetchone()

    if document is None:
        raise PermissionError("Access denied")

    return document


# 4. Secure Password Hashing
def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600000
    )

    return salt.hex() + ":" + password_hash.hex()


def verify_password(password, stored_hash):
    try:
        salt_hex, expected_hash = stored_hash.split(":")
        salt = bytes.fromhex(salt_hex)
    except (ValueError, TypeError):
        return False

    actual_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600000
    )

    return hmac.compare_digest(actual_hash.hex(), expected_hash)


# 5. Cross-Site Request Forgery (CSRF) Protection
def validate_csrf_token(session_token, submitted_token):
    if not session_token or not submitted_token:
        return False

    return secrets.compare_digest(session_token, submitted_token)

