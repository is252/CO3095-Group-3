# US01 - User Registration

def register_user(username, email, password, confirm_password):

    if not username.strip():
        return "Username cannot be empty"

    if len(username) < 5:
        return "Username must contain at least 5 characters"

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

    return "Registration details are valid"

if __name__ == "__main__":
    print(register_user(
        "TestUser",
        "test@example.com",
        "Password123",
        "Password123"
    ))