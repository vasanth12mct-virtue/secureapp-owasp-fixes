# SecureApp – OWASP Security Fixes

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Security](https://img.shields.io/badge/Security-5%20Fixes-success)
![Tests](https://img.shields.io/badge/Tests-5%20Passed-brightgreen)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-Enabled-blue)

## 1. Project Overview

SecureApp is an educational Python security project that demonstrates five common web application vulnerabilities and their secure coding solutions.

The main objective is to identify insecure coding practices, implement appropriate security fixes, and verify the fixes using automated tests.

This project includes vulnerable code examples, secure implementations, automated security tests, and continuous integration using GitHub Actions.

## 2. Security Vulnerabilities Fixed

The following five security issues have been addressed.

### 2.1 SQL Injection

**Problem:**

SQL Injection occurs when untrusted user input is directly included in SQL queries.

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

**Problem:**

XSS occurs when untrusted input is displayed as executable HTML or JavaScript.

**Before – Vulnerable Code**

```python
output = user_comment
```

import hashlib
import secrets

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
**Security Fix:** HTML escaping converts special characters into safe HTML entities.

**Test:** `test_xss_escaped`

### 2.3 Broken Access Control (IDOR)

**Problem:**

IDOR occurs when users can access resources belonging to other users by changing resource identifiers.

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

**Security Fix:** The database query checks both the document ID and the authenticated user's ownership.

**Test:** `test_idor_blocked`

### 2.4 Weak Password Storage

**Problem:**

Storing passwords directly as plain text can expose user credentials if the database is compromised.

**Before – Vulnerable Code**

```python
stored_password = password
```

**After – Secure Code**

```python
import hashlib
import secrets

salt = secrets.token_bytes(16)

password_hash = hashlib.pbkdf2_hmac(
    "sha256",
    password.encode("utf-8"),
    salt,
    600000
)
```

**Security Fix:** PBKDF2-HMAC-SHA256 with a unique random salt protects stored password values.

**Test:** `test_password_is_securely_hashed`

### 2.5 Cross-Site Request Forgery (CSRF)

**Problem:**

CSRF occurs when an application accepts unauthorized requests without verifying that they were intentionally submitted by the user.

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

**Security Fix:** Constant-time token comparison rejects missing or mismatched CSRF tokens. A real application must also generate and securely manage unpredictable session-bound tokens.

**Test:** `test_csrf_validation`

## 3. Project Structure

```text
secureapp-owasp-fixes/
│
├── app.py
│
├── test_app.py
│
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

### Step 1: Clone the Repository

```bash
git clone https://github.com/vasanth12mct-virtue/secureapp-owasp-fixes.git
```

### Step 2: Open the Project Folder

```bash
cd secureapp-owasp-fixes
```

### Step 3: Run Automated Security Tests

```bash
python -m unittest -v test_app.py
```

## 7. Security Test Results

All five automated security tests successfully passed in the GitHub Actions workflow.

| Security Test | Result |
|---|---|
| SQL Injection Protection | PASS |
| XSS Protection | PASS |
| IDOR Protection | PASS |
| Password Hashing | PASS |
| CSRF Validation | PASS |

**Test Summary:**

```text
Ran 5 tests

OK
```

## 8. Continuous Integration

GitHub Actions is configured to automatically execute the security tests whenever changes are pushed to the main branch or a pull request is created.

Workflow file:

`.github/workflows/security-tests.yml`

Successful execution confirms that all five automated tests passed.

## 9. Learning Outcomes

Through this project, the following concepts were practiced:

- Identifying common web application vulnerabilities.
- Understanding insecure and secure coding practices.
- Implementing SQL injection prevention.
- Preventing cross-site scripting.
- Applying access control checks.
- Securing password storage.
- Validating CSRF tokens.
- Writing automated security tests.
- Using GitHub Actions for continuous integration.

## 10. Conclusion

SecureApp demonstrates five important secure coding practices through a simple Python project.

Each security issue includes a vulnerable example, a secure implementation, and an automated test.

The project provides practical experience in identifying vulnerabilities and applying security improvements to application code.

## 11. Disclaimer

This project is developed for educational purposes only.

It demonstrates five selected security improvements and is not a complete OWASP Top 10 audit or a production-ready web application.

---

**Project:** SecureApp – OWASP Security Fixes

**Repository:** https://github.com/vasanth12mct-virtue/secureapp-owasp-fixes

**Platform:** GitHub
