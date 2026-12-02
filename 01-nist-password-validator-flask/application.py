"""Module for running the main Flask web application routes and password form."""
import os
from flask import Flask, render_template_string, request
from password_validator import validate_nist_password
from security_logger import log_failed_login

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", os.urandom(24))


def load_common_passwords(filename="CommonPasswords.txt"):
    """Loads common passwords from file into a set for fast lookup."""
    common_passwords = set()
    filepath = os.path.join(os.path.dirname(__file__), filename)
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                common_passwords.add(line.strip().lower())
    except FileNotFoundError:
        print(f"Warning: {filepath} not found. Defaulting to empty blocklist.")
    return common_passwords


COMMON_PASSWORDS = load_common_passwords()


@app.route('/')
def home():
    """Serves the home page route."""
    return 'Flask Server Active! <a href="/update-password">Go to Password Form</a>'


@app.route('/update-password', methods=['GET', 'POST'])
def update_password():
    """Handles the password update form and NIST validation checks."""
    message = ""
    if request.method == 'POST':
        username = request.form.get('username', 'test_user')
        new_password = request.form.get('new_password', '')
        
        is_valid, message = validate_nist_password(new_password, COMMON_PASSWORDS)
        
        if not is_valid:
            client_ip = request.remote_addr
            log_failed_login(username, client_ip)
            
    form_html = """
    <!doctype html>
    <title>Update Password - NIST Compliance</title>
    <h2>Update Password Form</h2>
    <form method="post">
      Username: <input type="text" name="username" value="test_user"><br><br>
      New Password: <input type="password" name="new_password"><br><br>
      <input type="submit" value="Update Password">
    </form>
    <p style="color: red;">{{ message }}</p>
    <br><a href="/">Back to Home</a>
    """
    return render_template_string(form_html, message=message)
