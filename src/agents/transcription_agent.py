import os
from pathlib import Path
from typing import Dict, Any
from dotenv import load_dotenv

load_dotenv()

class TranscriptionAgent:
    def __init__(self, config: Dict[str, Any]):
        self.api_key = config['ELEVENLABS_API_KEY']
        
    def transcribe_audio(self, audio_file: Path) -> str:
        """
        Transcribe audio file using ElevenLabs API
        
        Args:
            audio_file: Path to the audio file
            
        Returns:
            str: Transcribed text
        """
        try:
                import requests
                url = "https://api.elevenlabs.io/v1/speech-to-text"
                headers = {
                    "xi-api-key": self.api_key
                }
                files = {
                    "audio": open(audio_file, "rb")
                }
                response = requests.post(url, headers=headers, files=files)
                response.raise_for_status()
                result = response.json()
                return result.get("text", "")
            
        except Exception as e:
            raise Exception(f"Error in transcription: {str(e)}")
