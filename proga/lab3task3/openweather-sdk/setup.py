#!/usr/bin/env python

import sys

# Проверяем Python версию
if sys.version_info < (3, 7):
    sys.exit("Требуется Python 3.7 или выше")

# Читаем README
try:
    with open("README.md", "r", encoding="utf-8") as f:
        long_description = f.read()
except:
    long_description = "SDK для работы с OpenWeather API"

# Основная часть
from setuptools import setup, find_packages

setup(
    name="openweather-sdk",
    version="0.1.0",
    author="Александр",
    author_email="ilchenkoa2015@mail.com",
    description="SDK для работы с OpenWeather API",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/zawinn/openweather-sdk",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.7",
    install_requires=["requests>=2.25.0"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)