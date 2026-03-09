import setuptools

setuptools.setup(
    name="llama",
    version="0.1.0",
    description="Meta LLaMA large language model",
    packages=setuptools.find_packages(),
    install_requires=[
        "torch",
        "sentencepiece",
        "transformers",
    ],
    python_requires=">=3.7",
)