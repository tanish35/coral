from pathlib import Path
from typing import Dict, Any, List
from src.agents.research_agent import ResearchAgent
from src.agents.transcription_agent import TranscriptionAgent

class PitchBuddySystem:
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.research_agent = ResearchAgent(config)
        self.transcription_agent = TranscriptionAgent(config)
        
    def process_pitch(self, 
                     audio_file: Path, 
                     context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a pitch recording with all agents
        
        Args:
            audio_file: Path to the pitch recording
            context: Dictionary containing pitch context like audience, purpose, etc.
            
        Returns:
            Dict containing all analysis results
        """
        # Step 1: Transcribe the pitch
        transcription = self.transcription_agent.transcribe_audio(audio_file)
        
        # Step 2: Get research insights
        research_insights = self.research_agent.research_topic(
            topic=context.get('topic', ''),
            context=context
        )
        
        return {
            'transcription': transcription,
            'research_insights': research_insights,
        }
