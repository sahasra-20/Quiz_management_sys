import csv

class UserManager:
    def __init__(self):
        self.file_path = "users.csv"

    def add_user(self, username, password):
        users = self._load_users()
        if username in users:
            return False  
        with open(self.file_path, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([username, password])
        return True

    def check_user(self, username, password):
        users = self._load_users()
        return users.get(username) == password

    def _load_users(self):
        try:
            with open(self.file_path, "r") as f:
                reader = csv.reader(f)
                return {row[0]: row[1] for row in reader}
        except FileNotFoundError:
            return {}