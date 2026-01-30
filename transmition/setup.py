#!/usr/bin/env python3
"""
项目安装脚本
用于将PlutoSDR发射程序安装为Python包
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="plutosdr_tx",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="PlutoSDR音频发射程序，支持QAM16调制",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/plutosdr_tx",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
    install_requires=[
        "numpy>=1.20.0",
        "pyadi-iio>=0.0.15",
        "crcmod>=1.7",
    ],
    entry_points={
        'console_scripts': [
            'plutosdr_tx=transmition.tx:main',
        ],
    },
)
