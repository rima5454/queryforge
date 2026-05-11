from setuptools import setup, find_packages

setup(
    name="queryforge",
    version="1.0.0",
    description="AI-powered SQL query optimizer with multi-LLM backend support",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="rima5454",
    url="https://github.com/rima5454/queryforge",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.10",
    install_requires=[
        "httpx>=0.24.0",
        "pydantic>=2.0",
        "rich>=13.0",
        "click>=8.0",
        "uvicorn>=0.23.0",
        "fastapi>=0.100.0",
        "sqlparse>=0.4.0",
    ],
    extras_require={
        "dev": ["pytest>=7.0", "pytest-asyncio>=0.21", "ruff>=0.1.0"],
    },
    entry_points={
        "console_scripts": [
            "queryforge=queryforge.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Database",
        "Programming Language :: Python :: 3.10",
    ],
    keywords=["ai", "sql", "query-optimizer", "llm", "multi-api"],
)
