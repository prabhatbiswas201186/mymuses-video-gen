"""Utility functions for video generation"""

import logging
from pathlib import Path
from typing import Optional


def get_logger(name: str) -> logging.Logger:
    """Get or create a logger"""
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger


def validate_image(image_path: str) -> bool:
    """Validate image file exists and is supported format"""
    path = Path(image_path)
    if not path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")
    
    supported_formats = {'.jpg', '.jpeg', '.png', '.gif', '.bmp'}
    if path.suffix.lower() not in supported_formats:
        raise ValueError(f"Unsupported image format: {path.suffix}")
    
    return True


def validate_audio(audio_path: str) -> bool:
    """Validate audio file exists and is supported format"""
    path = Path(audio_path)
    if not path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")
    
    supported_formats = {'.mp3', '.wav', '.aac', '.flac', '.ogg'}
    if path.suffix.lower() not in supported_formats:
        raise ValueError(f"Unsupported audio format: {path.suffix}")
    
    return True


def ensure_directory(directory: str) -> Path:
    """Ensure directory exists, create if needed"""
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    return path
