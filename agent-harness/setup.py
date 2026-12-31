from setuptools import find_namespace_packages, setup

setup(
    name="cli-anything-modao-ai",
    version="1.0.0",
    description="Agent-native CLI harness for Modao AI (墨刀AI) desktop & Proto2 prototyping workflows",
    packages=find_namespace_packages(include=["cli_anything.*"]),
    package_data={
        "cli_anything.modao_ai": ["skills/*.md", "README.md"],
    },
    include_package_data=True,
    python_requires=">=3.10",
    install_requires=[
        "click>=8.1.0",
        "prompt-toolkit>=3.0.0",
    ],
    entry_points={
        "console_scripts": [
            "cli-anything-modao-ai=cli_anything.modao_ai.modao_ai_cli:main",
        ],
    },
)
