# Contributing to CTF-Toolkit

Thank you for your interest in contributing to CTF-Toolkit! This document provides guidelines and instructions for contributing to the project.

## Code of Conduct

Please be respectful and constructive in all interactions. We aim to maintain a welcoming and inclusive community for all contributors.

## How to Contribute

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When creating a bug report, include:

- A clear and descriptive title
- Steps to reproduce the issue
- Expected behavior vs. actual behavior
- Screenshots or terminal output if applicable
- Your operating system and Python version
- Any relevant error messages or logs

### Suggesting Enhancements

Enhancement suggestions are welcome! Please:

- Use a clear and descriptive title
- Provide a detailed explanation of the proposed enhancement
- Explain why the enhancement would be useful
- Provide examples of how the enhancement would work

### Pull Requests

1. Fork the repository
2. Create a new branch for your feature or bugfix
3. Make your changes following the coding standards below
4. Test your changes thoroughly
5. Commit your changes with clear, descriptive messages
6. Push to your fork and submit a pull request

## Development Setup

### Prerequisites

- Python 3.8 or higher
- uv package manager
- Git

### Setting Up the Development Environment

1. Clone the repository:
```bash
git clone https://github.com/TheRealFredP3D/CTF-Toolkit.git
cd CTF-Toolkit
```

2. Create a virtual environment and install dependencies:
```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
```

3. Install development dependencies:
```bash
uv pip install -e ".[dev]"
```

4. Create a `.env` file from the example:
```bash
cp .env.example .env
```

5. Configure your environment variables in `.env`

### Running Tests

```bash
pytest
```

### Code Formatting

We use Black for code formatting and Ruff for linting:

```bash
# Format code
black .

# Lint code
ruff check .
```

## Coding Standards

### Python Style

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and concise
- Use type hints where appropriate

### Commit Messages

Use clear and descriptive commit messages:

```
feat: add new feature
fix: resolve bug in terminal output
docs: update README with new instructions
style: format code with black
refactor: simplify plugin manager logic
test: add unit tests for LLM manager
chore: update dependencies
```

### Documentation

- Update the README for user-facing changes
- Update the CHANGELOG for significant changes
- Add inline comments for complex logic
- Keep docstrings up to date

## Project Structure

```
CTF-Toolkit/
|-- ctf_toolkit.py          # Main application code
|-- requirements.txt         # Python dependencies
|-- pyproject.toml          # Project configuration
|-- .env.example            # Environment variables template
|-- .gitignore              # Git ignore rules
|-- README.md               # Project documentation
|-- CHANGELOG.md            # Version history
|-- LICENSE                 # MIT License
|-- CONTRIBUTING.md         # Contribution guidelines
```

## Feature Development

When developing new features:

1. Create an issue first to discuss the feature
2. Create a new branch from `main`
3. Implement the feature with tests
4. Update documentation as needed
5. Submit a pull request for review

## Release Process

Releases are managed using semantic versioning:

1. Update version in `pyproject.toml`
2. Update version in `ctf_toolkit.py`
3. Update `CHANGELOG.md` with release notes
4. Create a git tag: `git tag v1.0.0`
5. Push the tag: `git push origin v1.0.0`

## Questions?

If you have questions about contributing, feel free to:
- Open an issue on GitHub
- Start a discussion in the repository
- Contact the maintainers

Thank you for contributing to CTF-Toolkit!
