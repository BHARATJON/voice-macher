import numpy as np
from resemblyzer import VoiceEncoder, preprocess_wav
from pathlib import Path
import sounddevice as sd
from config import SAMPLE_RATE
from utils import logger, save_audio, load_audio

class VoiceProcessor:
    def __init__(self):
        self.encoder = VoiceEncoder()
        logger.info("Initialized VoiceEncoder")

    def extract_embedding(self, audio_data):
        """Extract voice embedding from audio data."""
        try:
            # Ensure audio is in the correct format
            if isinstance(audio_data, np.ndarray):
                # Save temporarily and reload to ensure correct format
                temp_path = Path("temp_audio.wav")
                save_audio(audio_data, temp_path, SAMPLE_RATE)
                wav = preprocess_wav(temp_path)
                temp_path.unlink()  # Delete temporary file
            else:
                wav = preprocess_wav(audio_data)

            # Extract embedding
            embedding = self.encoder.embed_utterance(wav)
            logger.info("Successfully extracted voice embedding")
            return embedding
        except Exception as e:
            logger.error(f"Error extracting embedding: {str(e)}")
            return None

    def process_audio_file(self, file_path):
        """Process an audio file and extract its embedding."""
        try:
            wav = preprocess_wav(file_path)
            embedding = self.encoder.embed_utterance(wav)
            logger.info(f"Successfully processed audio file: {file_path}")
            return embedding
        except Exception as e:
            logger.error(f"Error processing audio file {file_path}: {str(e)}")
            return None

    def play_audio(self, audio_data):
        """Play audio data through speakers."""
        try:
            sd.play(audio_data, SAMPLE_RATE)
            sd.wait()
            logger.info("Played audio successfully")
        except Exception as e:
            logger.error(f"Error playing audio: {str(e)}")

    def save_embedding(self, embedding, file_path):
        """Save voice embedding to a file."""
        try:
            np.save(file_path, embedding)
            logger.info(f"Saved embedding to {file_path}")
        except Exception as e:
            logger.error(f"Error saving embedding: {str(e)}")

    def load_embedding(self, file_path):
        """Load voice embedding from a file."""
        try:
            embedding = np.load(file_path)
            logger.info(f"Loaded embedding from {file_path}")
            return embedding
        except Exception as e:
            logger.error(f"Error loading embedding: {str(e)}")
            return None 