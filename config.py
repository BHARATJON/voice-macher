import os
from pathlib import Path

# Base directories
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
VOICEPRINTS_DIR = DATA_DIR / "voiceprints"
LOGS_DIR = BASE_DIR / "logs"

# Create necessary directories
for directory in [DATA_DIR, VOICEPRINTS_DIR, LOGS_DIR]:
    directory.mkdir(exist_ok=True)

# Audio settings
SAMPLE_RATE = 16000
CHANNELS = 1
CHUNK_SIZE = 1024
FORMAT = "wav"

# Voice registration settings
REGISTRATION_PHRASE = "Hey Assistant"
MIN_RECORDING_DURATION = 3  # seconds
MAX_RECORDING_DURATION = 10  # seconds

# Voice matching settings
MATCH_THRESHOLD = 0.75  # Similarity threshold for voice matching
MIN_MATCHING_DURATION = 2  # seconds

# Logging settings
LOG_FILE = LOGS_DIR / "voice_matcher.log"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_LEVEL = "INFO" 