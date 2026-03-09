import setuptools
import os
from accelerate import __version__

setuptools.setup(
    name="accelerate",
    version=__version__,
    description="A simple way to train and use PyTorch models with multi-GPU, TPU, and mixed-precision",
    author="The HuggingFace team",
    author_email="thomas@huggingface.co",
    url="https://github.com/huggingface/accelerate",
    license="Apache",
    packages=setuptools.find_packages(),
    install_requires=[
        "packaging",
        "pyyaml",
        "torch>=1.4.0",
        "filelock",
    ],
    extras_require={
        "testing": ["pytest", "pytest-xdist", "pytest-cov", "datasets"],
        "dev": ["black", "isort", "flake8", "pre-commit"],
    },
    scripts=[
        os.path.join("src", "accelerate", "commands", "launch.py"),
    ],
    entry_points={
        "console_scripts": [
            "accelerate=accelerate.commands.launch:main",
        ]
    },
    python_requires=">=3.7.0",
)