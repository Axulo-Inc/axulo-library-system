"""
Axulo Inc - Library Management System Setup
"""

from setuptools import setup, find_packages
import os

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="axulo-library-system",
    version="1.0.0",
    author="Axulo Inc",
    author_email="developers@axulo-inc.com",
    description="A professional library management system developed by Axulo Inc",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/axulo-inc/axulo-library-system",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Education",
        "Intended Audience :: End Users/Desktop",
        "License :: Other/Proprietary License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Education",
        "Topic :: Office/Business",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    include_package_data=True,
    entry_points={
        "console_scripts": [
            "axulo-library=main:main",
            "axulo-web=app:main",
        ],
    },
    project_urls={
        "Documentation": "https://github.com/axulo-inc/axulo-library-system/docs",
        "Source": "https://github.com/axulo-inc/axulo-library-system",
        "Tracker": "https://github.com/axulo-inc/axulo-library-system/issues",
    },
)
