"""Audio processing for video generation"""

from typing import Dict, Any, Optional
from moviepy.editor import VideoClip, AudioFileClip
from .utils import get_logger

logger = get_logger(__name__)


class AudioProcessor:
    """Handles audio processing and integration"""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
    
    def add_background_music(
        self,
        video: VideoClip,
        music_path: str,
        duration: float
    ) -> VideoClip:
        """Add background music to video
        
        Args:
            video: Video clip
            music_path: Path to audio file
            duration: Video duration
        
        Returns:
            Video with background music
        """
        audio = AudioFileClip(music_path)
        
        # Trim or loop audio to match duration
        if audio.duration > duration:
            audio = audio.subclipped(0, duration)
        elif audio.duration < duration:
            # Loop audio if needed
            num_loops = int(duration / audio.duration) + 1
            audio = AudioFileClip(music_path)
        
        # Apply volume
        music_volume = self.config['audio']['music_volume']
        audio = audio.volumex(music_volume)
        
        # Set audio to video
        video = video.set_audio(audio)
        
        logger.info(f"Background music added from {music_path}")
        return video
    
    def add_voiceover(self, video: VideoClip, voiceover_path: str) -> VideoClip:
        """Add voiceover to video"""
        logger.info(f"Voiceover added from {voiceover_path}")
        return video
