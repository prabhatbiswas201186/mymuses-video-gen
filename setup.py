from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="mymuses-video-gen",
    version="0.1.0",
    author="MyMUSES Team",
    description="Product showcase video generator for MyMUSES fashion brand",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/prabhatbiswas201186/mymuses-video-gen",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "moviepy>=1.0.3",
        "opencv-python>=4.8.0",
        "Pillow>=10.0.0",
        "numpy>=1.24.3",
        "scipy>=1.11.2",
        "pydub>=0.25.1",
        "pyyaml>=6.0",
        "pydantic>=2.3.0",
        "click>=8.1.7",
        "tqdm>=4.66.1",
        "requests>=2.31.0",
    ],
    entry_points={
        "console_scripts": [
            "mymuses-gen=video_generator.cli:main",
        ],
    },
)
