from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="otodus",
    version="1.0.1",
    author="AKM Korishee Apurbo",
    author_email="bandinvisible8@gmail.com",
    description="Otodus - The Megalodon of Automated Pentesting with AI Agents",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/IMApurbo/otodus",
    project_urls={
        "Bug Tracker": "https://github.com/IMApurbo/otodus/issues",
        "Source Code": "https://github.com/IMApurbo/otodus",
    },
    packages=find_packages(),
    package_data={
        "otodus": ["prompts/*.txt"],  # ← This packs all .txt files in prompts/
    },
    include_package_data=True,  # Ensures package_data is respected
    install_requires=[
        "Flask>=2.0.0",
        "requests>=2.28.0",
        "crawlerx==1.1.1",
        "platformdirs>=4.0.0",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Security",
        "Intended Audience :: Information Technology",
        "Development Status :: 4 - Beta",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "otodus = otodus.otodus:main",  # Correct path
        ],
    },
    license="MIT",
    zip_safe=False,
)
