import pyaudio
import numpy as np
import wave
import time
from config import SAMPLE_RATE, CHANNELS, CHUNK_SIZE, FORMAT
from utils import logger, normalize_audio

class VoiceRecorder:
    def __init__(self):
        self.audio = pyaudio.PyAudio()
        self.stream = None
        self.frames = []
        self.is_recording = False

    def start_recording(self):
        """Start recording audio."""
        self.frames = []
        self.is_recording = True
        
        def callback(in_data, frame_count, time_info, status):
            if self.is_recording:
                self.frames.append(in_data)
            return (in_data, pyaudio.paContinue)

        self.stream = self.audio.open(
            format=self.audio.get_format_from_width(2),
            channels=CHANNELS,
            rate=SAMPLE_RATE,
            input=True,
            frames_per_buffer=CHUNK_SIZE,
            stream_callback=callback
        )
        
        logger.info("Started recording")
        self.stream.start_stream()

    def stop_recording(self):
        """Stop recording and return the recorded audio data."""
        if self.stream and self.is_recording:
            self.is_recording = False
            self.stream.stop_stream()
            self.stream.close()
            
            # Convert frames to numpy array
            audio_data = np.frombuffer(b''.join(self.frames), dtype=np.int16)
            audio_data = normalize_audio(audio_data)
            
            logger.info("Stopped recording")
            return audio_data
        return None

    def record_for_duration(self, duration):
        """Record audio for a specific duration."""
        self.start_recording()
        time.sleep(duration)
        return self.stop_recording()

    def __del__(self):
        """Cleanup when the object is destroyed."""
        if self.stream:
            self.stream.close()
        self.audio.terminate() 