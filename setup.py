from setuptools import setup, find_packages

setup(
    name="iflow-mcp_sjquant-llm-bridge-mcp",
    version="0.1.2",
    packages=find_packages(),
    install_requires=[
        "pydantic>=2.10.6",
        "pydantic-ai>=0.0.39",
        "mcp[cli]>=0.1.0",
        "python-dotenv>=1.0.0",
    ],
    entry_points={
        "console_scripts": [
            "llm-bridge-mcp=llm_bridge_mcp:main",
        ],
    },
    python_requires=">=3.11",
)
