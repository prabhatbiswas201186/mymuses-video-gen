"""Core video generation logic for MyMUSES product showcases"""

import os
import yaml
from pathlib import Path
from typing import Optional, Dict, Any
from moviepy.editor import (
    VideoFileClip, ImageClip, TextClip, CompositeVideoClip,
    concatenate_videoclips, ColorClip, AudioFileClip
)
from PIL import Image
import numpy as np
from .templates import TemplateManager
from .effects import EffectsProcessor
from .audio import AudioProcessor
from .utils import validate_image, validate_audio, get_logger

logger = get_logger(__name__)


class ProductShowcaseGenerator:
    """Main video generator for MyMUSES product showcases"""
    
    def __init__(
        self,
        template: str = "elegant_fade",
        output_dir: str = "./videos",
        config_path: Optional[str] = None,
        brand_colors: Optional[Dict[str, str]] = None
    ):
        """Initialize the video generator
        
        Args:
            template: Template name to use
            output_dir: Output directory for generated videos
            config_path: Path to config.yaml file
            brand_colors: Custom brand colors dictionary
        """
        self.template = template
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Load configuration
        config_path = config_path or Path(__file__).parent.parent / "config.yaml"
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)
        
        # Override brand colors if provided
        if brand_colors:
            self.config['brand'].update(brand_colors)
        
        # Initialize components
        self.template_manager = TemplateManager(self.config)
        self.effects_processor = EffectsProcessor(self.config)
        self.audio_processor = AudioProcessor(self.config)
        
        logger.info(f"ProductShowcaseGenerator initialized with template: {template}")
    
    def create_showcase(
        self,
        product_image: str,
        product_name: str,
        description: str = "",
        music_path: Optional[str] = None,
        duration: int = 15,
        output_filename: Optional[str] = None,
        **kwargs
    ) -> str:
        """Create a product showcase video
        
        Args:
            product_image: Path to product image
            product_name: Name of the product
            description: Product description text
            music_path: Path to background music file
            duration: Video duration in seconds
            output_filename: Custom output filename
            **kwargs: Additional template-specific parameters
        
        Returns:
            Path to generated video file
        """
        # Validate inputs
        validate_image(product_image)
        if music_path:
            validate_audio(music_path)
        
        # Generate output filename
        if not output_filename:
            safe_name = product_name.lower().replace(" ", "_")
            output_filename = f"{safe_name}_{self.template}.mp4"
        
        output_path = self.output_dir / output_filename
        
        logger.info(f"Creating showcase video: {output_filename}")
        
        # Get template
        template = self.template_manager.get_template(self.template)
        
        # Create video using template
        video = template.render(
            product_image=product_image,
            product_name=product_name,
            description=description,
            duration=duration,
            effects_processor=self.effects_processor,
            **kwargs
        )
        
        # Add audio if provided
        if music_path:
            video = self.audio_processor.add_background_music(
                video, music_path, duration
            )
        
        # Write to file
        logger.info(f"Writing video to {output_path}")
        video.write_videofile(
            str(output_path),
            fps=self.config['video']['fps'],
            codec=self.config['video']['codec'],
            preset=self.config['video']['preset'],
            verbose=False,
            logger=None
        )
        
        logger.info(f"Video created successfully: {output_path}")
        return str(output_path)
    
    def batch_create(
        self,
        products: list,
        music_path: Optional[str] = None,
    ) -> list:
        """Create multiple showcase videos in batch
        
        Args:
            products: List of product dictionaries with keys:
                - product_image: Path to image
                - product_name: Name of product
                - description: Optional description
            music_path: Optional background music for all videos
        
        Returns:
            List of paths to generated videos
        """
        videos = []
        for i, product in enumerate(products, 1):
            logger.info(f"Processing product {i}/{len(products)}")
            try:
                video_path = self.create_showcase(
                    product_image=product['product_image'],
                    product_name=product['product_name'],
                    description=product.get('description', ''),
                    music_path=music_path,
                    output_filename=product.get('output_filename')
                )
                videos.append(video_path)
            except Exception as e:
                logger.error(f"Failed to create video for {product.get('product_name', 'Unknown')}: {e}")
        
        return videos
    
    def get_available_templates(self) -> list:
        """Get list of available templates"""
        return self.template_manager.list_templates()
    
    def set_template(self, template: str) -> None:
        """Change the active template"""
        if template not in self.get_available_templates():
            raise ValueError(f"Template '{template}' not found")
        self.template = template
        logger.info(f"Template changed to: {template}")
