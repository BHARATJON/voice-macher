import time
import sys
from config import REGISTRATION_PHRASE, MIN_RECORDING_DURATION, MAX_RECORDING_DURATION
from voice_recorder import VoiceRecorder
from voice_matcher import VoiceMatcher
from utils import logger

class VoiceMatcherApp:
    def __init__(self):
        self.recorder = VoiceRecorder()
        self.matcher = VoiceMatcher()

    def register_new_user(self):
        """Register a new user's voice."""
        print("\n=== Register New User ===")
        username = input("Enter username: ").strip()
        
        if self.matcher.user_manager.user_exists(username):
            print(f"User '{username}' already exists!")
            return

        print(f"\nPlease say: '{REGISTRATION_PHRASE}'")
        print("Recording will start in 3 seconds...")
        time.sleep(3)

        print("Recording...")
        audio_data = self.recorder.record_for_duration(MIN_RECORDING_DURATION)
        
        if audio_data is None:
            print("Recording failed!")
            return

        print("Processing voice...")
        if self.matcher.register_voice(username, audio_data):
            print(f"Successfully registered user: {username}")
        else:
            print("Registration failed!")

    def identify_speaker(self):
        """Identify the current speaker."""
        print("\n=== Identify Speaker ===")
        print("Please speak...")
        print("Recording will start in 3 seconds...")
        time.sleep(3)

        print("Recording...")
        audio_data = self.recorder.record_for_duration(MIN_RECORDING_DURATION)
        
        if audio_data is None:
            print("Recording failed!")
            return

        print("Processing voice...")
        speaker = self.matcher.identify_speaker(audio_data)
        
        if speaker:
            print(f"Identified speaker: {speaker}")
        else:
            print("No matching speaker found!")

    def verify_speaker(self):
        """Verify if the current speaker matches a specific user."""
        print("\n=== Verify Speaker ===")
        username = input("Enter username to verify: ").strip()
        
        if not self.matcher.user_manager.user_exists(username):
            print(f"User '{username}' not found!")
            return

        print("Please speak...")
        print("Recording will start in 3 seconds...")
        time.sleep(3)

        print("Recording...")
        audio_data = self.recorder.record_for_duration(MIN_RECORDING_DURATION)
        
        if audio_data is None:
            print("Recording failed!")
            return

        print("Processing voice...")
        if self.matcher.verify_speaker(username, audio_data):
            print(f"Voice matches user: {username}")
        else:
            print("Voice does not match!")

    def list_users(self):
        """List all registered users."""
        print("\n=== Registered Users ===")
        users = self.matcher.user_manager.list_users()
        if users:
            for user in users:
                print(f"- {user}")
        else:
            print("No users registered!")

    def remove_user(self):
        """Remove a registered user."""
        print("\n=== Remove User ===")
        username = input("Enter username to remove: ").strip()
        
        if not self.matcher.user_manager.user_exists(username):
            print(f"User '{username}' not found!")
            return

        confirm = input(f"Are you sure you want to remove user '{username}'? (y/n): ").strip().lower()
        if confirm == 'y':
            if self.matcher.user_manager.remove_user(username):
                print(f"Successfully removed user: {username}")
            else:
                print("Failed to remove user!")
        else:
            print("Operation cancelled.")

    def show_menu(self):
        """Display the main menu."""
        print("\n=== Voice Matcher App ===")
        print("1. Register New User")
        print("2. Identify Speaker")
        print("3. Verify Speaker")
        print("4. List Users")
        print("5. Remove User")
        print("6. Exit")
        return input("Select an option (1-6): ").strip()

    def run(self):
        """Run the main application loop."""
        print("Welcome to Voice Matcher App!")
        
        while True:
            choice = self.show_menu()
            
            try:
                if choice == '1':
                    self.register_new_user()
                elif choice == '2':
                    self.identify_speaker()
                elif choice == '3':
                    self.verify_speaker()
                elif choice == '4':
                    self.list_users()
                elif choice == '5':
                    self.remove_user()
                elif choice == '6':
                    print("\nGoodbye!")
                    break
                else:
                    print("Invalid option! Please try again.")
            except KeyboardInterrupt:
                print("\nOperation cancelled by user.")
            except Exception as e:
                logger.error(f"Error in main loop: {str(e)}")
                print("An error occurred! Please try again.")

if __name__ == "__main__":
    try:
        app = VoiceMatcherApp()
        app.run()
    except KeyboardInterrupt:
        print("\nApplication terminated by user.")
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}")
        print("A fatal error occurred! Application terminated.")
        sys.exit(1) 