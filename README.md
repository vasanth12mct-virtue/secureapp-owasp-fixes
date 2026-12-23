
# SecureApp – OWASP Security Fixes

## Project Overview

SecureApp is a beginner-friendly Python security project demonstrating five common web application vulnerabilities and their secure coding solutions.

The project includes vulnerable code examples, secure implementations and automated security tests.

## Security Vulnerabilities Fixed

### 1. SQL Injection
- Before: SQL queries built using unsafe string formatting.
- After: Parameterized SQL queries.
- Test: test_sql_injection_blocked

### 2. Cross-Site Scripting (XSS)
- Before: User input displayed without escaping.
- After: HTML output escaping using Python html.escape().
- Test: test_xss_escaped

### 3. Broken Access Control (IDOR)
- Before: Documents retrieved using document ID without checking ownership.
- After: Database query checks both document ID and owner ID.
- Test: test_idor_blocked

### 4. Weak Password Storage
- Before: Passwords stored as plain text.
- After: PBKDF2-HMAC-SHA256 with unique random salt.
- Test: test_password_is_securely_hashed

### 5. Cross-Site Request Forgery (CSRF)
- Before: Requests accepted without token validation.
- After: Constant-time CSRF token comparison.
- Test: test_csrf_validation

## Project Files

- app.py – Secure implementations
- test_app.py – Automated security tests
- .github/workflows/security-tests.yml – GitHub Actions workflow

## Requirements

- Python 3.12 or later
- No external Python packages required

## How to Run

Clone the repository:

    git clone https://github.com/vasanth12mct-virtue/secureapp-owasp-fixes.git

Enter the project folder:

    cd secureapp-owasp-fixes

Run security tests:

    python -m unittest -v test_app.py

## Test Results

All five automated security tests passed successfully.

GitHub Actions is configured to run tests automatically when changes are pushed to the main branch.

## Technologies Used

- Python
- SQLite
- HTML escaping
- PBKDF2 password hashing
- GitHub
- GitHub Actions

## Disclaimer

This is an educational security project. It demonstrates secure coding patterns and is not a production-ready web application or a complete OWASP Top 10 audit.

