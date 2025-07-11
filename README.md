# Voice Matcher App

A Python-based voice recognition application that mimics Google Assistant's Voice Match functionality. This app allows users to register their voice and identify speakers in real-time.

## Features

- Voice registration and storage
- Real-time speaker identification
- Support for multiple users
- Offline voice matching
- Simple CLI interface

## Setup

1. Install Python 3.8 or higher
2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. For PyAudio installation on Windows:
   ```bash
   pip install pipwin
   pipwin install pyaudio
   ```

## Usage

1. Run the main application:
   ```bash
   python main.py
   ```

2. Follow the CLI prompts to:
   - Register new voices
   - Test voice matching
   - Manage user profiles

## Project Structure

- `main.py`: Application entry point
- `voice_recorder.py`: Handles voice recording functionality
- `voice_processor.py`: Processes and extracts voice features
- `voice_matcher.py`: Implements voice matching algorithms
- `user_manager.py`: Manages user profiles and voiceprints
- `utils.py`: Utility functions and logging
- `config.py`: Configuration settings

## Testing

Run the test suite:
```bash
python -m pytest tests/
```

## License

MIT License 