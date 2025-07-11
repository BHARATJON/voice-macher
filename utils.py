import logging
import os
from pathlib import Path
import numpy as np
from config import LOG_FILE, LOG_FORMAT, LOG_LEVEL

def setup_logging():
    """Configure logging for the application."""
    logging.basicConfig(
        filename=LOG_FILE,
        format=LOG_FORMAT,
        level=getattr(logging, LOG_LEVEL)
    )
    return logging.getLogger(__name__)

def normalize_audio(audio_data):
    """Normalize audio data to prevent clipping."""
    return audio_data / np.max(np.abs(audio_data))

def save_audio(audio_data, filepath, sample_rate):
    """Save audio data to a WAV file."""
    from scipy.io import wavfile
    wavfile.write(filepath, sample_rate, audio_data)

def load_audio(filepath):
    """Load audio data from a WAV file."""
    from scipy.io import wavfile
    sample_rate, audio_data = wavfile.read(filepath)
    return audio_data, sample_rate

def get_user_voiceprint_path(username):
    """Get the path for a user's voiceprint file."""
    from config import VOICEPRINTS_DIR
    return VOICEPRINTS_DIR / f"{username}.npy"

def ensure_directory(directory):
    """Ensure a directory exists, create if it doesn't."""
    Path(directory).mkdir(parents=True, exist_ok=True)

def calculate_similarity(embedding1, embedding2):
    """Calculate cosine similarity between two embeddings."""
    return np.dot(embedding1, embedding2) / (np.linalg.norm(embedding1) * np.linalg.norm(embedding2))

# Initialize logger
logger = setup_logging() 