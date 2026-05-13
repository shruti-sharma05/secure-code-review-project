from flask import Flask, request
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Create database and user table
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
''')

# Insert demo user
username = "admin"
password = generate_password_hash("admin123")

cursor.execute("SELECT * FROM users WHERE username=?", (username,))
existing_user = cursor.fetchone()

if not existing_user:
    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, password)
    )

conn.commit()
conn.close()


@app.route('/')
def home():
    return '''
    <h1>Secure Login Page</h1>

    <form method="POST" action="/login">

    Username:
    <input type="text" name="username"><br><br>

    Password:
    <input type="password" name="password"><br><br>

    <input type="submit" value="Login">

    </form>
    '''


@app.route('/login', methods=['POST'])
def login():

    username = request.form['username']
    password = request.form['password']

    # Input validation
    if len(username) > 20 or len(password) > 20:
        return "Invalid Input"

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    # Secure parameterized query
    query = "SELECT * FROM users WHERE username=?"
    cursor.execute(query, (username,))

    user = cursor.fetchone()

    conn.close()

    if user:
        stored_password = user[2]

        if check_password_hash(stored_password, password):
            return "Login Successful"

    return "Invalid Credentials"


if __name__ == '__main__':
    app.run(debug=False)
