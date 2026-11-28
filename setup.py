from setuptools import setup, find_packages

setup(
    name="indotools-nlp",
    version="0.1.0",
    author="indomaker12",
    author_email="indomaker12@gmail.com",
    description="Open-source NLP toolkit for Bahasa Indonesia and low-resource South/Southeast Asian languages",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/indomaker12/indotools-nlp",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
    install_requires=[],
    extras_require={
        "claude": ["anthropic>=0.20.0"],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Natural Language :: Indonesian",
        "Topic :: Text Processing :: Linguistic",
    ],
    entry_points={
        "console_scripts": [
            "indotools=src.cli:main",
        ],
    },
)
