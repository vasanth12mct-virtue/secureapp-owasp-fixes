
import sqlite3
import unittest

from app import (
    get_user_by_username,
    render_comment,
    get_document_for_user,
    hash_password,
    verify_password,
    validate_csrf_token,
)


class SecurityTests(unittest.TestCase):

    def setUp(self):
        self.db = sqlite3.connect(":memory:")

        self.db.execute(
            "CREATE TABLE users (id INTEGER, username TEXT)"
        )
        self.db.execute(
            "INSERT INTO users VALUES (1, 'vasanth')"
        )

        self.db.execute(
            "CREATE TABLE documents "
            "(id INTEGER, owner_id INTEGER, content TEXT)"
        )
        self.db.execute(
            "INSERT INTO documents VALUES (1, 101, 'Private data')"
        )

    def tearDown(self):
        self.db.close()

    # Test 1: SQL Injection
    def test_sql_injection_blocked(self):
        result = get_user_by_username(
            self.db, "' OR '1'='1"
        )
        self.assertIsNone(result)

    # Test 2: XSS
    def test_xss_escaped(self):
        result = render_comment("<script>alert(1)</script>")
        self.assertNotIn("<script>", result)
        self.assertIn("&lt;script&gt;", result)

    # Test 3: IDOR / Access Control
    def test_idor_blocked(self):
        with self.assertRaises(PermissionError):
            get_document_for_user(self.db, 1, 999)

    # Test 4: Password Hashing
    def test_password_is_securely_hashed(self):
        stored = hash_password("StrongPassword123")
        self.assertNotIn("StrongPassword123", stored)
        self.assertTrue(verify_password("StrongPassword123", stored))
        self.assertFalse(verify_password("WrongPassword", stored))

    # Test 5: CSRF
    def test_csrf_validation(self):
        self.assertTrue(validate_csrf_token("abc123", "abc123"))
        self.assertFalse(validate_csrf_token("abc123", "wrong"))
        self.assertFalse(validate_csrf_token("abc123", ""))


if __name__ == "__main__":
    unittest.main()
