from flask import Flask, render_template, request, redirect, session
from flask_bcrypt import Bcrypt
import sqlite3
import re
import secrets

app = Flask(__name__)

app.secret_key = secrets.token_hex(32)

bcrypt = Bcrypt(app)

# ==========================================
# DATABASE CREATION
# ==========================================

def create_database():

    conn = sqlite3.connect("users.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT NOT NULL,

        email TEXT UNIQUE NOT NULL,

        password TEXT NOT NULL

    )
    """)

    conn.commit()

    conn.close()

create_database()

# ==========================================
# EMAIL VALIDATION
# ==========================================

def is_valid_email(email):

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    return re.match(pattern, email)

# ==========================================
# PASSWORD VALIDATION
# ==========================================

def is_strong_password(password):

    if len(password) < 8:
        return False

    if not re.search(r"[A-Z]", password):
        return False

    if not re.search(r"[a-z]", password):
        return False

    if not re.search(r"\d", password):
        return False

    if not re.search(r"[@$!%*?&]", password):
        return False

    return True

# ==========================================
# HOME PAGE
# ==========================================

@app.route('/')
def home():

    return redirect('/login')

# ==========================================
# REGISTER
# ==========================================

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username'].strip()
        email = request.form['email'].strip()
        password = request.form['password']

        if len(username) < 3:

            return "Username must contain at least 3 characters."

        if len(username) > 30:

            return "Username is too long."

        if not is_valid_email(email):

            return "Invalid Email Format."

        if not is_strong_password(password):

            return """
            Password must contain:
            <br>• Minimum 8 characters
            <br>• One uppercase letter
            <br>• One lowercase letter
            <br>• One number
            <br>• One special character
            """

        hashed_password = bcrypt.generate_password_hash(
            password
        ).decode('utf-8')

        conn = sqlite3.connect("users.db")

        cursor = conn.cursor()

        try:

            cursor.execute("""
            INSERT INTO users
            (username,email,password)
            VALUES (?,?,?)
            """, (
                username,
                email,
                hashed_password
            ))

            conn.commit()

        except sqlite3.IntegrityError:

            conn.close()

            return "Email already registered."

        conn.close()

        return redirect('/login')

    return render_template("register.html")

# ==========================================
# LOGIN
# ==========================================

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect("users.db")

        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        )

        user = cursor.fetchone()

        conn.close()

        if user:

            stored_password = user[3]

            if bcrypt.check_password_hash(
                stored_password,
                password
            ):

                session['user'] = user[1]

                return redirect('/dashboard')

        return "Invalid Email or Password."

    return render_template("login.html")

# ==========================================
# DASHBOARD
# ==========================================

@app.route('/dashboard')
def dashboard():

    if 'user' not in session:

        return redirect('/login')

    return render_template(
        "dashboard.html",
        username=session['user']
    )

# ==========================================
# LOGOUT
# ==========================================

@app.route('/logout')
def logout():

    session.clear()

    return redirect('/login')

# ==========================================
# RUN APP
# ==========================================

if __name__ == "__main__":

    app.run(debug=True)