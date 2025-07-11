import numpy as np
from config import MATCH_THRESHOLD
from utils import logger, calculate_similarity
from voice_processor import VoiceProcessor
from user_manager import UserManager

class VoiceMatcher:
    def __init__(self):
        self.voice_processor = VoiceProcessor()
        self.user_manager = UserManager()

    def register_voice(self, username, audio_data):
        """Register a new voice for a user."""
        try:
            # Extract embedding
            embedding = self.voice_processor.extract_embedding(audio_data)
            if embedding is None:
                logger.error("Failed to extract voice embedding")
                return False

            # Save embedding
            voiceprint_path = self.user_manager.get_voiceprint_path(username)
            if voiceprint_path is None:
                voiceprint_path = self.user_manager.users_file.parent / f"{username}.npy"
            
            self.voice_processor.save_embedding(embedding, voiceprint_path)
            
            # Add user to database
            return self.user_manager.add_user(username, voiceprint_path)
        except Exception as e:
            logger.error(f"Error registering voice: {str(e)}")
            return False

    def identify_speaker(self, audio_data):
        """Identify the speaker from audio data."""
        try:
            # Extract embedding from input audio
            input_embedding = self.voice_processor.extract_embedding(audio_data)
            if input_embedding is None:
                logger.error("Failed to extract input voice embedding")
                return None

            best_match = None
            highest_similarity = 0

            # Compare with all registered users
            for username in self.user_manager.list_users():
                voiceprint_path = self.user_manager.get_voiceprint_path(username)
                if voiceprint_path and voiceprint_path.exists():
                    stored_embedding = self.voice_processor.load_embedding(voiceprint_path)
                    if stored_embedding is not None:
                        similarity = calculate_similarity(input_embedding, stored_embedding)
                        if similarity > highest_similarity:
                            highest_similarity = similarity
                            best_match = username

            # Return best match if it exceeds threshold
            if highest_similarity >= MATCH_THRESHOLD:
                logger.info(f"Identified speaker: {best_match} (similarity: {highest_similarity:.2f})")
                return best_match
            else:
                logger.info("No matching speaker found")
                return None
        except Exception as e:
            logger.error(f"Error identifying speaker: {str(e)}")
            return None

    def verify_speaker(self, username, audio_data):
        """Verify if the audio matches a specific user."""
        try:
            if not self.user_manager.user_exists(username):
                logger.warning(f"User {username} not found")
                return False

            # Extract embedding from input audio
            input_embedding = self.voice_processor.extract_embedding(audio_data)
            if input_embedding is None:
                logger.error("Failed to extract input voice embedding")
                return False

            # Load user's voiceprint
            voiceprint_path = self.user_manager.get_voiceprint_path(username)
            if not voiceprint_path or not voiceprint_path.exists():
                logger.error(f"Voiceprint not found for user {username}")
                return False

            stored_embedding = self.voice_processor.load_embedding(voiceprint_path)
            if stored_embedding is None:
                logger.error("Failed to load stored voiceprint")
                return False

            # Calculate similarity
            similarity = calculate_similarity(input_embedding, stored_embedding)
            is_match = similarity >= MATCH_THRESHOLD
            
            logger.info(f"Verification result for {username}: {'Match' if is_match else 'No match'} (similarity: {similarity:.2f})")
            return is_match
        except Exception as e:
            logger.error(f"Error verifying speaker: {str(e)}")
            return False 