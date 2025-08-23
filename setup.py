#!/usr/bin/env python3

from setuptools import setup, find_packages
import os

# Read README
def read_readme():
    with open("README.md", "r", encoding="utf-8") as f:
        return f.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r") as f:
        return [line.strip() for line in f.readlines() if line.strip() and not line.startswith("#")]

setup(
    name="audiox",
    version="0.1.0",
    description="Universal CLI Audio Player with multi-source support",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    author="AudioX Team",
    author_email="hello@audiox.dev",
    url="https://github.com/username/audiox",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    entry_points={
        "console_scripts": [
            "audiox=audiox.cli:main",
        ],
    },
    python_requires=">=3.7",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov",
            "black",
            "flake8",
            "mypy",
        ],
        "youtube": ["yt-dlp"],
        "bilibili": ["yt-dlp"],
        "local": ["mutagen"],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Multimedia :: Sound/Audio :: Players",
        "Environment :: Console",
    ],
    keywords="audio player cli youtube bilibili music",
    project_urls={
        "Bug Reports": "https://github.com/username/audiox/issues",
        "Source": "https://github.com/username/audiox",
        "Documentation": "https://audiox.readthedocs.io/",
    },
)