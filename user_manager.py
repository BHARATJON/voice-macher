import json
from pathlib import Path
from config import VOICEPRINTS_DIR
from utils import logger, get_user_voiceprint_path

class UserManager:
    def __init__(self):
        self.users_file = VOICEPRINTS_DIR / "users.json"
        self.users = self._load_users()

    def _load_users(self):
        """Load user data from JSON file."""
        try:
            if self.users_file.exists():
                with open(self.users_file, 'r') as f:
                    return json.load(f)
            return {}
        except Exception as e:
            logger.error(f"Error loading users: {str(e)}")
            return {}

    def _save_users(self):
        """Save user data to JSON file."""
        try:
            with open(self.users_file, 'w') as f:
                json.dump(self.users, f, indent=4)
            logger.info("Saved users data")
        except Exception as e:
            logger.error(f"Error saving users: {str(e)}")

    def add_user(self, username, voiceprint_path):
        """Add a new user with their voiceprint."""
        if username in self.users:
            logger.warning(f"User {username} already exists")
            return False

        self.users[username] = {
            "voiceprint_path": str(voiceprint_path),
            "created_at": str(Path(voiceprint_path).stat().st_mtime)
        }
        self._save_users()
        logger.info(f"Added new user: {username}")
        return True

    def remove_user(self, username):
        """Remove a user and their voiceprint."""
        if username not in self.users:
            logger.warning(f"User {username} not found")
            return False

        # Remove voiceprint file
        voiceprint_path = Path(self.users[username]["voiceprint_path"])
        if voiceprint_path.exists():
            voiceprint_path.unlink()

        # Remove user from database
        del self.users[username]
        self._save_users()
        logger.info(f"Removed user: {username}")
        return True

    def get_user(self, username):
        """Get user information."""
        return self.users.get(username)

    def list_users(self):
        """List all registered users."""
        return list(self.users.keys())

    def get_voiceprint_path(self, username):
        """Get the voiceprint file path for a user."""
        user_data = self.get_user(username)
        if user_data:
            return Path(user_data["voiceprint_path"])
        return None

    def user_exists(self, username):
        """Check if a user exists."""
        return username in self.users 