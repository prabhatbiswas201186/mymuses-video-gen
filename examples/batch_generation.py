#!/usr/bin/env python3
"""Batch video generation example"""

import sys
from pathlib import Path
import csv

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from video_generator import ProductShowcaseGenerator


def load_products_from_csv(csv_file: str) -> list:
    """Load product information from CSV file
    
    Expected CSV format:
    product_image,product_name,description
    path/to/image1.jpg,Product 1,Description 1
    path/to/image2.jpg,Product 2,Description 2
    """
    products = []
    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            products.append(row)
    return products


def main():
    """Generate multiple product showcase videos in batch"""
    
    generator = ProductShowcaseGenerator(
        template='elegant_fade',
        output_dir='./videos'
    )
    
    # Example products
    products = [
        {
            'product_image': 'examples/dress1.jpg',
            'product_name': 'Elegant Evening Dress',
            'description': 'Premium fabric, comfortable fit',
            'output_filename': 'evening_dress.mp4'
        },
        {
            'product_image': 'examples/dress2.jpg',
            'product_name': 'Casual Summer Wear',
            'description': 'Light and breathable',
            'output_filename': 'summer_wear.mp4'
        },
        {
            'product_image': 'examples/dress3.jpg',
            'product_name': 'Professional Blazer',
            'description': 'Office-ready style',
            'output_filename': 'professional_blazer.mp4'
        }
    ]
    
    # Or load from CSV
    # products = load_products_from_csv('products.csv')
    # background_music = 'music/background_music.mp3'
    
    print(f"Generating {len(products)} showcase videos...\n")
    
    videos = generator.batch_create(
        products=products,
        music_path=None  # Optional: set to 'path/to/music.mp3' to add music
    )
    
    print(f"\n✓ Successfully created {len(videos)} videos!")
    for video in videos:
        print(f"  - {video}")


if __name__ == '__main__':
    main()
