# MyMUSES Video Generator

A powerful product showcase video generation tool for MyMUSES female fashion clothing brand.

## Features

- 🎬 **15-second product showcase videos** in 4K resolution (21:9 aspect ratio)
- 🎨 **Customizable templates** for different product types
- 📝 **Dynamic text overlays** with product names and descriptions
- 🎵 **Background music integration**
- ✨ **Smooth transitions and effects**
- 🔄 **Batch video generation** for multiple products
- 📦 **Template management** system

## Quick Start

### Prerequisites

- Python 3.8+
- FFmpeg
- pip (Python package manager)

### Installation

```bash
git clone https://github.com/prabhatbiswas201186/mymuses-video-gen.git
cd mymuses-video-gen
pip install -r requirements.txt
```

### Basic Usage

```python
from video_generator import ProductShowcaseGenerator

# Initialize generator
generator = ProductShowcaseGenerator(
    template='elegant_fade',
    output_dir='./videos',
    brand_colors={'primary': '#FF69B4', 'secondary': '#FFFFFF'}
)

# Generate a product showcase video
video = generator.create_showcase(
    product_image='product.jpg',
    product_name='Summer Dress Collection',
    description='Premium fabric, sustainable fashion',
    music_path='background_music.mp3',
    duration=15
)

print(f"Video generated: {video}")
```

## Specifications

- **Resolution**: 4K (3840 × 2160)
- **Aspect Ratio**: 21:9 (ultra-wide)
- **Duration**: 15 seconds
- **Frame Rate**: 30 fps
- **Audio**: Optional background music

## Available Templates

1. **elegant_fade** - Smooth fade transitions with text overlay
2. **dynamic_zoom** - Product zoom effect with rotating text
3. **split_screen** - Multiple product showcase in one video
4. **minimal_modern** - Clean, minimalist design
5. **carousel_rotate** - Rotating product carousel

## Configuration

Edit `config.yaml` to customize:
- Brand colors
- Font styles
- Transition effects
- Music fade in/out timing
- Text positioning

## Project Structure

```
mymuses-video-gen/
├── README.md
├── requirements.txt
├── setup.py
├── config.yaml
├── video_generator/
│   ├── __init__.py
│   ├── core.py
│   ├── templates.py
│   ├── effects.py
│   ├── audio.py
│   └── utils.py
├── templates/
│   ├── elegant_fade/
│   ├── dynamic_zoom/
│   ├── split_screen/
│   ├── minimal_modern/
│   └── carousel_rotate/
├── examples/
│   ├── basic_usage.py
│   ├── batch_generation.py
│   └── custom_template.py
├── tests/
│   ├── test_generator.py
│   ├── test_templates.py
│   └── test_effects.py
└── docs/
    ├── installation.md
    ├── usage_guide.md
    ├── template_creation.md
    └── api_reference.md
```

## Examples

### Generate Single Video

```bash
python examples/basic_usage.py
```

### Batch Generation

```bash
python examples/batch_generation.py --products_file products.csv
```

### Create Custom Template

See `docs/template_creation.md` for detailed instructions.

## License

MIT License - See LICENSE file for details

## Contact

For questions or support, please reach out to the MyMUSES team.
