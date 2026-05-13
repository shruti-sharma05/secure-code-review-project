# Secure Code Review Project

## Project Overview

This project demonstrates a security review of a Flask web application. The application was analyzed to identify vulnerabilities, and secure coding practices were applied to fix them.

---

# Technologies Used

- Python
- Flask
- SQLite
- Bandit
- Kali Linux
- VMware
- GitHub

---

# Vulnerabilities Identified

## 1. SQL Injection

The application initially used an unsafe SQL query that directly inserted user input into the database query.

### Vulnerable Code

```python
query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
```

---

## 2. Debug Mode Enabled

The Flask application was running in debug mode.

```python
app.run(debug=True)
```

---

# Security Fixes Applied

## Secure Parameterized Query

```python
query = "SELECT * FROM users WHERE username=?"
cursor.execute(query, (username,))
```

---

## Password Hashing

Implemented secure password hashing using:

```python
generate_password_hash()
check_password_hash()
```

---

## Disabled Debug Mode

```python
app.run(debug=False)
```

---

# Security Tool Used

## Bandit

Bandit was used to scan the application and identify vulnerabilities.

### Command Used

```bash
bandit app.py
```

---

# Project Workflow

1. Created vulnerable Flask application
2. Performed security scan using Bandit
3. Identified vulnerabilities
4. Applied secure coding fixes
5. Re-scanned the application

---

# Project Structure

```text
secure-code-review/
│
├── app.py
├── README.md
└── screenshots/
```

---

# Conclusion

This project successfully demonstrated how vulnerabilities in a web application can be identified and fixed using secure coding practices.

---

# Author

Shruti Sharma