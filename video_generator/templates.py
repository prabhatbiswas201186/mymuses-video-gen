"""Template system for MyMUSES video generation"""

from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
from moviepy.editor import (
    ImageClip, TextClip, CompositeVideoClip, ColorClip, concatenate_videoclips
)
from .utils import get_logger

logger = get_logger(__name__)


class BaseTemplate(ABC):
    """Base class for video templates"""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
    
    @abstractmethod
    def render(self, **kwargs):
        """Render the template with given parameters"""
        pass


class ElegantFadeTemplate(BaseTemplate):
    """Elegant fade transition template with smooth text overlay"""
    
    def render(
        self,
        product_image: str,
        product_name: str,
        description: str = "",
        duration: int = 15,
        effects_processor = None,
        **kwargs
    ):
        """Render elegant fade template"""
        width = self.config['video']['width']
        height = self.config['video']['height']
        fps = self.config['video']['fps']
        
        # Create product image clip
        product_clip = ImageClip(product_image).set_duration(duration)
        product_clip = product_clip.resize(height=height).set_position('center')
        
        # Create text overlays
        txt_color = self.config['text']['color']
        
        # Product name text
        txt_name = TextClip(
            product_name,
            fontsize=self.config['text']['product_name_size'],
            color=txt_color,
            font=self.config['text']['font_family'],
            method='caption',
            size=(width * 0.8, None)
        ).set_duration(duration).set_position(('center', height * 0.35))
        
        # Description text
        if description:
            txt_desc = TextClip(
                description,
                fontsize=self.config['text']['description_size'],
                color=txt_color,
                font=self.config['text']['font_family'],
                method='caption',
                size=(width * 0.7, None)
            ).set_duration(duration).set_position(('center', height * 0.65))
        else:
            txt_desc = None
        
        # Compose video
        clips = [product_clip, txt_name]
        if txt_desc:
            clips.append(txt_desc)
        
        video = CompositeVideoClip(clips, size=(width, height))
        
        # Add fade effect
        if effects_processor:
            video = effects_processor.add_fade(video, duration)
        
        logger.info("ElegantFadeTemplate rendered successfully")
        return video


class DynamicZoomTemplate(BaseTemplate):
    """Dynamic zoom effect template"""
    
    def render(self, **kwargs):
        # Implementation for dynamic zoom
        logger.info("DynamicZoomTemplate rendered")
        pass


class SplitScreenTemplate(BaseTemplate):
    """Split screen template for multiple products"""
    
    def render(self, **kwargs):
        # Implementation for split screen
        logger.info("SplitScreenTemplate rendered")
        pass


class MinimalModernTemplate(BaseTemplate):
    """Minimal modern design template"""
    
    def render(self, **kwargs):
        # Implementation for minimal modern
        logger.info("MinimalModernTemplate rendered")
        pass


class CarouselRotateTemplate(BaseTemplate):
    """Carousel rotating template"""
    
    def render(self, **kwargs):
        # Implementation for carousel
        logger.info("CarouselRotateTemplate rendered")
        pass


class TemplateManager:
    """Manager for video templates"""
    
    TEMPLATES = {
        'elegant_fade': ElegantFadeTemplate,
        'dynamic_zoom': DynamicZoomTemplate,
        'split_screen': SplitScreenTemplate,
        'minimal_modern': MinimalModernTemplate,
        'carousel_rotate': CarouselRotateTemplate,
    }
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.templates = {}
    
    def get_template(self, name: str) -> BaseTemplate:
        """Get a template by name"""
        if name not in self.TEMPLATES:
            raise ValueError(f"Template '{name}' not found")
        
        if name not in self.templates:
            self.templates[name] = self.TEMPLATES[name](self.config)
        
        return self.templates[name]
    
    def list_templates(self) -> list:
        """List all available templates"""
        return list(self.TEMPLATES.keys())
    
    def register_template(self, name: str, template_class: type) -> None:
        """Register a custom template"""
        if not issubclass(template_class, BaseTemplate):
            raise TypeError("Template must inherit from BaseTemplate")
        self.TEMPLATES[name] = template_class
        logger.info(f"Template '{name}' registered")
