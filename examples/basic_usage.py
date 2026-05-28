#!/usr/bin/env python3
"""Basic usage example of MyMUSES video generator"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from video_generator import ProductShowcaseGenerator


def main():
    """Create a simple product showcase video"""
    
    # Initialize generator with default elegant_fade template
    generator = ProductShowcaseGenerator(
        template='elegant_fade',
        output_dir='./videos',
        brand_colors={
            'primary': '#FF69B4',  # Hot Pink
            'secondary': '#FFFFFF'  # White
        }
    )
    
    # Example: Create a video for a summer dress
    # Note: Replace with actual image path
    example_video = generator.create_showcase(
        product_image='examples/sample_product.jpg',  # Add your image
        product_name='Summer Collection',
        description='Premium sustainable fashion',
        duration=15,
        output_filename='summer_collection_showcase.mp4'
    )
    
    print(f"✓ Video created: {example_video}")
    
    # List available templates
    templates = generator.get_available_templates()
    print(f"\n✓ Available templates: {', '.join(templates)}")


if __name__ == '__main__':
    main()
