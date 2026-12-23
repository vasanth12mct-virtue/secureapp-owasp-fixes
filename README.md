# SecureApp – OWASP Security Fixes

**Python Security | Secure Coding | GitHub Actions**

## 1. Project Overview

SecureApp is an educational Python security project demonstrating five common web application vulnerabilities and their secure coding solutions.

The objective is to identify insecure coding practices, implement appropriate security fixes, and verify those fixes using automated security tests.

This project includes vulnerable code examples, secure implementations, automated tests, and continuous integration using GitHub Actions.

## 2. Security Vulnerabilities Fixed

### 2.1 SQL Injection

**Problem:** Untrusted user input can manipulate SQL queries when directly concatenated into SQL statements.

**Before – Vulnerable Code**

```python
query = "SELECT * FROM users WHERE username = '" + username + "'"
cursor.execute(query)
```

**After – Secure Code**

```python
cursor.execute(
    "SELECT id, username FROM users WHERE username = ?",
    (username,)
)
```

**Security Fix:** Parameterized SQL queries prevent user input from being interpreted as SQL commands.

**Test:** `test_sql_injection_blocked`

### 2.2 Cross-Site Scripting (XSS)

**Problem:** Untrusted input may execute malicious HTML or JavaScript when displayed without proper escaping.

**Before – Vulnerable Code**

```python
output = user_comment
```

**After – Secure Code**

```python
import html

def render_comment(comment):
    return html.escape(comment, quote=True)
```

**Security Fix:** HTML escaping converts special characters into safe HTML entities.

**Test:** `test_xss_escaped`

### 2.3 Broken Access Control (IDOR)

**Problem:** Users may access resources belonging to other users by changing resource identifiers.

**Before – Vulnerable Code**

```python
cursor.execute(
    "SELECT * FROM documents WHERE id = ?",
    (document_id,)
)
```

**After – Secure Code**

```python
cursor.execute(
    "SELECT id, owner_id, content FROM documents "
    "WHERE id = ? AND owner_id = ?",
    (document_id, current_user_id)
)
```

**Security Fix:** The query checks both the document ID and authenticated user's ownership.

**Test:** `test_idor_blocked`

### 2.4 Weak Password Storage

**Problem:** Plain-text password storage can expose user credentials if the database is compromised.

**Before – Vulnerable Code**

```python
stored_password = password
```

**After – Secure Code**

```python
import hashlib
import secrets
import hmac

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

    return hmac.compare_digest(
        actual_hash.hex(),
        expected_hash
    )
```

**Security Fix:** PBKDF2-HMAC-SHA256 with a unique random salt protects stored password values. Constant-time comparison is used during verification.

**Test:** `test_password_is_securely_hashed`

### 2.5 Cross-Site Request Forgery (CSRF)

**Problem:** Unauthorized requests may be accepted without validating a CSRF token.

**Before – Vulnerable Code**

```python
def validate_request():
    return True
```

**After – Secure Code**

```python
import secrets

def validate_csrf_token(session_token, submitted_token):
    if not session_token or not submitted_token:
        return False

    return secrets.compare_digest(
        session_token,
        submitted_token
    )
```

**Security Fix:** Constant-time token comparison rejects missing or mismatched tokens. A real application must generate unpredictable tokens and securely bind them to user sessions.

**Test:** `test_csrf_validation`

## 3. Project Structure

```text
secureapp-owasp-fixes/
│
├── app.py
├── test_app.py
├── README.md
│
└── .github/
    └── workflows/
        └── security-tests.yml
```

## 4. Technologies Used

- Python 3.12
- SQLite
- HTML Escaping
- PBKDF2-HMAC-SHA256
- Python unittest
- GitHub
- GitHub Actions

## 5. Requirements

- Python 3.12 or later
- Git
- No external Python packages required

## 6. How to Run the Project

**Step 1: Clone the repository**

```bash
git clone https://github.com/vasanth12mct-virtue/secureapp-owasp-fixes.git
```

**Step 2: Open the project folder**

```bash
cd secureapp-owasp-fixes
```

**Step 3: Run automated security tests**

```bash
python -m unittest -v test_app.py
```

## 7. Security Test Results

Five automated security tests are included.

| Security Test | Expected Result |
|---|---|
| SQL Injection Protection | PASS |
| XSS Protection | PASS |
| IDOR Protection | PASS |
| Password Hashing | PASS |
| CSRF Validation | PASS |

**Verified test output:**

```text
Ran 5 tests

OK
```

## 8. Continuous Integration

GitHub Actions automatically executes the security tests when changes are pushed to the main branch or when a pull request is created.

**Workflow file:**

`.github/workflows/security-tests.yml`

The workflow uses Python 3.12 and runs the automated test suite.

## 9. Learning Outcomes

Through this project, the following concepts were practiced:

- Identifying common web application vulnerabilities.
- Understanding insecure and secure coding practices.
- Preventing SQL injection.
- Preventing cross-site scripting.
- Applying access control checks.
- Securing password storage.
- Validating CSRF tokens.
- Writing automated security tests.
- Using GitHub Actions for continuous integration.

## 10. Conclusion

SecureApp demonstrates five important secure coding practices through a simple Python project.

Each selected vulnerability includes a vulnerable example, a secure implementation, and an automated test.

The project provides practical experience in identifying security weaknesses and applying secure coding improvements.

## 11. Disclaimer

This project is developed for educational purposes only.

It demonstrates five selected security improvements and is not a complete OWASP Top 10 audit or a production-ready web application.

---

**Project:** SecureApp – OWASP Security Fixes

**Repository:** https://github.com/vasanth12mct-virtue/secureapp-owasp-fixes

**Platform:** GitHub
