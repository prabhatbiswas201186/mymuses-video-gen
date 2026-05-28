"""MyMUSES Video Generator Package"""

from .core import ProductShowcaseGenerator
from .templates import TemplateManager
from .effects import EffectsProcessor

__version__ = "0.1.0"
__author__ = "MyMUSES Team"

__all__ = [
    "ProductShowcaseGenerator",
    "TemplateManager",
    "EffectsProcessor",
]
