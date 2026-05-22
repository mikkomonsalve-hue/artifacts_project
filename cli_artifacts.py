from artifact_framework import ArtifactManager

users = {}
current_user = None
manager = ArtifactManager("artifacts.json")

def signup():
    global users
    username = input("Choose username: ")
    password = input("Choose password: ")
    if username in users:
        print("User already exists.")
    else:
        users[username] = password
        print("Signup successful.")

def login():
    global current_user
    username = input("Username: ")
    password = input("Password: ")
    if users.get(username) == password:
        current_user = username
        print(f"Welcome, {username}!")
    else:
        print("Invalid credentials.")

def require_login():
    if not current_user:
        print("You must log in first.")
        return False
    return True

def menu():
    print("\n=== Artifact CLI ===")
    print("1. List Artifacts")
    print("2. View Artifact Detail")
    print("3. Create Artifact")
    print("4. Update Artifact")
    print("5. Delete Artifact")
    print("6. View Logs")
    print("7. Signup")
    print("8. Login")
    print("0. Exit")

def list_artifacts():
    for i, art in enumerate(manager.get_all_artifacts()):
        print(f"{i}. {art['name']} ({art['rarity']}, Power {art['power']})")

def view_artifact():
    idx = int(input("Index: "))
    art = manager.get_artifact(idx)
    if art:
        for k,v in art.items():
            print(f"{k}: {v}")

def create_artifact():
    if not require_login(): return
    name = input("Name: ")
    description = input("Description: ")
    origin = input("Origin: ")
    discovered_at = input("Discovered At (YYYY-MM-DD): ")
    manager.create_artifact(name, description, origin, discovered_at)
    print("Artifact created.")

def update_artifact():
    if not require_login(): return
    idx = int(input("Index: "))
    origin = input("New Origin: ")
    discovered_at = input("New Date: ")
    manager.update_artifact(idx, origin, discovered_at)
    print("Artifact updated.")

def delete_artifact():
    if not require_login(): return
    idx = int(input("Index: "))
    manager.delete_artifact(idx)
    print("Artifact deleted.")

def view_logs():
    for log in manager.get_logs():
        print(f"{log['timestamp']} - {log['action']}")

def main():
    while True:
        menu()
        choice = input("Choice: ")
        if choice == "1": list_artifacts()
        elif choice == "2": view_artifact()
        elif choice == "3": create_artifact()
        elif choice == "4": update_artifact()
        elif choice == "5": delete_artifact()
        elif choice == "6": view_logs()
        elif choice == "7": signup()
        elif choice == "8": login()
        elif choice == "0": break
        else: print("Invalid.")

if __name__ == "__main__":
    main()
