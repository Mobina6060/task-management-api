
users = []


def get_users():
    return users


def create_user(user_id: int, name: str, email: str):
    # Prevent duplicate user IDs
    for user in users:
        if user["id"] == user_id:
            return {"error": "User already exists"}

    user = {
        "id": user_id,
        "name": name,
        "email": email
    }

    users.append(user)
    return user
