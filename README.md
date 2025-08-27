/*
# These are the changes made while refactoring and you can check here...
# Refactoring Changes Documentation (Node.js Stack)

This document outlines the major issues identified in the original Flask application and the changes made during the migration to a Node.js, Express, and MongoDB stack.

### 1. Major Issues Identified in the Original Code

* **Critical Security Vulnerability (SQL Injection):** The code used f-strings to insert user input directly into SQL queries (`f"SELECT * FROM users WHERE id = '{user_id}'"`). This is a classic SQL injection vulnerability that would allow an attacker to execute arbitrary SQL commands on the database.
* **Critical Security Vulnerability (Plaintext Passwords):** Passwords were stored and checked in plaintext. If the database were ever compromised, all user passwords would be immediately exposed.
* **Poor Code Structure:** All logic was contained in a single `app.py` file with a global database connection, making it difficult to maintain, test, and scale.
* **No Proper Authentication/Authorization:** The `/login` endpoint returned a success status but did not provide a token or session to authenticate subsequent requests. All endpoints were effectively public.
* **Incorrect Data Handling:**
    * `request.get_data()` and `json.loads()` is a verbose way to handle JSON.
    * Returning data with `str(users)` resulted in poorly formatted, non-standard JSON responses.
    * No input validation was performed.
* **Inconsistent Error Handling:** Returned simple strings like `"User not found"` with a `200 OK` status code instead of proper HTTP status codes (e.g., `404 Not Found`) and JSON error messages.

### 2. Changes Made and Why

* **Technology Stack Migration:**
    * **Why:** Migrated to **Node.js, Express.js, and MongoDB**. This is a robust, popular, and highly scalable stack for building REST APIs. MongoDB's document model (BSON/JSON) is a natural fit for JavaScript.

* **Project Restructuring (MVC Pattern):**
    * **Why:** The code is now organized into a standard Model-View-Controller (MVC)-like structure (`models`, `routes`, `controllers`, `middleware`). This **Separation of Concerns** makes the application modular, easier to debug, and scalable.

* **Database Interaction & Security (Mongoose ODM):**
    * **Why:** Replaced raw SQL with the **Mongoose** Object Data Mapper (ODM). Mongoose provides built-in schema definition, data validation, and query sanitization, which is the primary defense against **NoSQL Injection attacks**.

* **Password Management (bcryptjs):**
    * **Why:** Passwords are now securely hashed using the industry-standard **bcrypt** algorithm. A Mongoose `pre-save` hook automatically hashes any new or modified password before it is stored, ensuring we never save plaintext. The `matchPassword` method securely compares passwords during login without ever decrypting them.

* **Authentication & Authorization (JWT):**
    * **Why:** Implemented stateless authentication using **JSON Web Tokens (JWT)**.
        * The `/api/auth/login` endpoint now issues a signed, secure token upon successful login.
        * A `protect` middleware function now guards protected routes. It verifies the JWT from the `Authorization: Bearer <token>` header on incoming requests, ensuring only authenticated users can access sensitive data.

* **Improved Routing and Data Handling:**
    * **Why:** Used Express Router to create clean, modular route files. The `express.json()` middleware handles JSON parsing automatically. All responses are now standard JSON with correct `Content-Type` headers.

* **Proper Error Handling and HTTP Status Codes:**
    * **Why:** Implemented `try...catch` blocks for asynchronous operations. The application now returns appropriate HTTP status codes (`200` for OK, `201` for Created, `400` for Bad Request, `401` for Unauthorized, `404` for Not Found) and meaningful JSON error messages.

*/
