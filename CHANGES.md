# CHANGES.md

## 🔍 Major Issues Identified

- Passwords were stored in plaintext in the database.
- All SQL queries were vulnerable to SQL injection.
- Application returned raw strings instead of proper JSON.
- No input validation was implemented (e.g., missing name/email/password).
- No error handling using try-except blocks.
- All code was written in one file (not modularized).

---

## ✅ Changes Made

- Installed `bcrypt` to hash and securely store passwords.
- Converted all SQL queries to use parameterized statements (`?` placeholders).
- Rewrote API responses to return JSON using `jsonify(...)`.
- Added input validation checks before performing database operations.
- Wrapped risky logic in `try-except` blocks for safer error handling.
- Installed missing dependencies (`flask`, `bcrypt`).

---

## ⚙️ Assumptions / Trade-offs

- Continued using SQLite for simplicity (ideal for a small test app).
- Left the app in a single file (`app.py`) for now to prioritize core issues.
- Assumed passwords are hashed at creation and not updated later.

---

## 🕐 What I Would Do With More Time

- Split the code into modular components:
  - `/routes` for route handlers
  - `/db` for database connection
  - `/utils` for password helpers
- Add request schema validation using Pydantic or Marshmallow.
- Use `.env` file for configuration/secrets.
- Add unit tests with `pytest` or `unittest`.
- Implement JWT authentication for login.
- Add logging and error monitoring.

---

## 🤖 AI Usage

- Used **ChatGPT** to:
  - Review legacy code
  - Generate secure Flask patterns (e.g., password hashing, error handling)
  - Draft this markdown file
- All AI-generated content was reviewed and modified before use.

