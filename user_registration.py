# US01 - User Registration

import hashlib
import secrets
from user_storage import load_users, save_users
def register_user(username, email, password, confirm_password):

    if not username.strip():
        return "Username cannot be empty"

    if len(username) < 3:
        return "Username must contain at least 3 characters"

    if not username.isalnum():
        return "Username must contain only letters and numbers"

    if not email.strip():
        return "Email cannot be empty"

    if "@" not in email:
        return "Invalid email address"

    if "." not in email.split("@")[-1]:
        return "Invalid email domain"

    if len(password) < 8:
        return "Password must contain at least 8 characters"

    if not any(char.isupper() for char in password):
        return "Password must contain an uppercase letter"

    if not any(char.islower() for char in password):
        return "Password must contain a lowercase letter"

    if not any(char.isdigit() for char in password):
        return "Password must contain a number"

    if password != confirm_password:
        return "Passwords do not match"


    users = load_users()

    # Check for duplicate accounts
    for user in users:
        if user["username"].lower() == username.lower():
            return "Username already exists"

        if user["email"].lower() == email.lower():
            return "Email already registered"

    # Securely hash the password
    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        600000
    ).hex()

    # Create the new user account
    new_user = {
        "username": username,
        "email": email,
        "salt": salt,
        "password_hash": password_hash
    }


    users.append(new_user)
    save_users(users)

    return "Registration successful"