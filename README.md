# 🔐 Secure Login System

A cybersecurity-focused web application built using **Python, Flask, SQLite, and bcrypt** that provides secure user registration and login functionality. The system implements password hashing, input validation, session management, and protection against common web security threats such as SQL Injection.

---

## 🚀 Project Overview

Authentication is one of the most critical components of modern web applications. Many websites are vulnerable because they store passwords insecurely or fail to validate user inputs properly.

This project demonstrates how to build a secure authentication system by implementing industry-standard security practices including:

* Secure Password Hashing
* Input Validation
* SQL Injection Protection
* Session Management
* User Authentication and Authorization
* Secure Logout Mechanism

---

## 🎯 Key Features

### ✅ User Registration

* Create a new account
* Unique email validation
* Username validation
* Strong password enforcement

### ✅ Secure Password Hashing

Passwords are never stored in plain text.

The application uses **bcrypt** to hash passwords before storing them in the database.

Example:

```text
Original Password:
Gokul@123

Stored Password:
$2b$12$Vn4D2zL0m1vM...
```

---

### ✅ Secure Login

* Verify user credentials
* Compare hashed passwords securely
* Prevent unauthorized access

---

### ✅ SQL Injection Protection

Parameterized SQL queries are used throughout the application.

Example:

```python
cursor.execute(
    "SELECT * FROM users WHERE email=?",
    (email,)
)
```

This prevents attackers from manipulating database queries.

---

### ✅ Password Strength Validation

Passwords must contain:

* Minimum 8 characters
* At least one uppercase letter
* At least one lowercase letter
* At least one number
* At least one special character

Example:

```text
Valid Password:
Gokul@123
```

---

### ✅ Session Management

After successful login:

* User session is created
* Dashboard access is restricted to authenticated users

---

### ✅ Logout Functionality

Users can securely log out and terminate their active session.

---

## 🛠 Technologies Used

| Technology   | Purpose                 |
| ------------ | ----------------------- |
| Python       | Backend Programming     |
| Flask        | Web Framework           |
| SQLite       | Database                |
| bcrypt       | Password Hashing        |
| HTML         | Frontend Structure      |
| CSS          | Styling                 |
| Kali Linux   | Development Environment |
| Git & GitHub | Version Control         |

---

## 📂 Project Structure

```text
Secure-Login-System/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── templates/
│   ├── register.html
│   ├── login.html
│   └── dashboard.html
│
├── static/
│   └── style.css
│
├── users.db
│
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/GokulAnjaan-786/Secure-Login-System.git
```

### Navigate to Project Folder

```bash
cd Secure-Login-System
```

### Create Virtual Environment

```bash
python3 -m venv venv
```

### Activate Virtual Environment

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Application

Start the Flask application:

```bash
python app.py
```

Expected Output:

```text
* Running on http://127.0.0.1:5000
```

Open browser:

```text
http://127.0.0.1:5000
```

---

## 👤 Registration Process

1. Open Registration Page
2. Enter Username
3. Enter Email Address
4. Enter Strong Password
5. Click Register

The system:

* Validates input
* Hashes password using bcrypt
* Stores user securely in SQLite database

---

## 🔑 Login Process

1. Open Login Page
2. Enter Registered Email
3. Enter Password
4. Click Login

The system:

* Retrieves user data
* Verifies hashed password
* Creates secure session
* Redirects user to dashboard

---

## 📊 Security Features Implemented

| Security Feature            | Status |
| --------------------------- | ------ |
| Password Hashing (bcrypt)   | ✅      |
| SQL Injection Protection    | ✅      |
| Session Management          | ✅      |
| Secure Logout               | ✅      |
| Input Validation            | ✅      |
| Email Validation            | ✅      |
| Password Policy Enforcement | ✅      |
| Duplicate Email Prevention  | ✅      |

---

## 📸 Application Screens

### Registration Page

* Username
* Email
* Password
* Register Button

### Login Page

* Email
* Password
* Login Button

### Dashboard

* Welcome Message
* Authentication Status
* Session Status
* Logout Button

---

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

* Authentication Systems
* Password Security
* bcrypt Hashing
* SQL Injection Prevention
* Session Management
* Secure Web Development
* Flask Framework
* SQLite Database Management
* Cybersecurity Best Practices

---

## 🔮 Future Enhancements

* Two-Factor Authentication (2FA)
* Login Activity Logs
* Account Lockout After Multiple Failed Attempts
* Password Reset Functionality
* Email Verification
* CAPTCHA Protection
* Security Dashboard

---

## 👨‍💻 Author

### Gokul R

B.Tech Artificial Intelligence & Machine Learning

Cybersecurity Aspirant | AI Enthusiast | Python Developer

GitHub:
https://github.com/GokulAnjaan-786

---

## ⚠️ Disclaimer

This project was developed for educational and learning purposes to demonstrate secure authentication techniques and cybersecurity best practices. It should be further hardened before deployment in a production environment.

---

## ⭐ Support

If you found this project useful, please consider giving this repository a ⭐ on GitHub.
