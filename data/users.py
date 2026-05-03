import json
import os
import uuid  # 🔥 for unique build IDs

FILE_PATH = "data/users.json"


# 🔥 LOAD USERS
def load_users():
    if not os.path.exists(FILE_PATH):
        return []

    try:
        with open(FILE_PATH, "r") as f:
            return json.load(f)
    except:
        return []  # 🔥 prevents crash if file is empty/corrupt


# 🔥 SAVE USERS
def save_users(users):
    with open(FILE_PATH, "w") as f:
        json.dump(users, f, indent=4)


# 🔐 CREATE USER
def create_user(username, password):
    users = load_users()

    for user in users:
        if user["username"] == username:
            return False

    users.append({
        "username": username,
        "password": password,
        "builds": []
    })

    save_users(users)
    return True


# 🔐 VALIDATE USER
def validate_user(username, password):
    users = load_users()

    for user in users:
        if user["username"] == username and user["password"] == password:
            return user

    return None


# 💾 ADD BUILD (UPDATED WITH ID)
def add_build_to_user(username, build_data):
    users = load_users()

    for user in users:
        if user["username"] == username:

            # 🔥 ADD UNIQUE ID
            build_data["id"] = str(uuid.uuid4())

            user["builds"].append(build_data)
            save_users(users)
            return True

    return False


# 📦 GET USER BUILDS (🔥 NEW)
def get_user_builds(username):
    users = load_users()

    for user in users:
        if user["username"] == username:
            return user.get("builds", [])

    return []


# ❌ DELETE BUILD (🔥 NEW FOR FUTURE)
def delete_build(username, build_id):
    users = load_users()

    for user in users:
        if user["username"] == username:
            user["builds"] = [
                b for b in user["builds"]
                if b.get("id") != build_id
            ]
            save_users(users)
            return True

    return False


# 🔄 UPDATE BUILD
def update_build(username, build_id, build_data):
    users = load_users()

    for user in users:
        if user["username"] == username:
            for build in user["builds"]:
                if build.get("id") == build_id:
                    build.update(build_data)
                    save_users(users)
                    return True

    return False

def duplicate_build(username, build_id):
    users = load_users()

    for user in users:
        if user["username"] == username:
            for build in user["builds"]:
                if build.get("id") == build_id:
                    # Create a copy
                    new_build = build.copy()
                    new_build["id"] = str(uuid.uuid4())
                    new_build["name"] = new_build["name"] + " (Copy)"
                    user["builds"].append(new_build)
                    save_users(users)
                    return True

    return False