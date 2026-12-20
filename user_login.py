
# US02 - User Login

import hashlib
import hmac
from user_storage import load_users


def login_user(username, password):

    # Validate user input
    if not username.strip():
        return "Username cannot be empty"

    if not password:
        return "Password cannot be empty"

    # Load registered users
    users = load_users()

    # Find the registered user
    for user in users:

        if user["username"].lower() == username.lower():

            # Retrieve the stored salt
            salt = bytes.fromhex(user["salt"])

            # Hash the entered password
            password_hash = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode("utf-8"),
                salt,
                600000
            ).hex()

            # Compare password hashes
            if hmac.compare_digest(
                password_hash,
                user["password_hash"]
            ):
                return "Login successful"

            return "Invalid username or password"

    return "Invalid username or password"
