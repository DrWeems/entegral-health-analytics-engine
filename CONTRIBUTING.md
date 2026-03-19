# Contributing to Entegral Health Analytics Engine

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing.

## 🚀 Getting Started

### 1. Fork and Clone

```bash
git clone https://github.com/<your-username>/entegral-health-analytics-engine.git
cd entegral-health-analytics-engine
```

### 2. Set Up Development Environment

```bash
python -m venv venv
source venv/bin/activate
pip install -e ".[dev]"
pre-commit install
```

### 3. Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
```

## 📝 Development Workflow

### Code Style

- We use **Black** for formatting (line length: 99)
- Imports are sorted with **isort** (Black-compatible profile)
- Linting with **flake8**
- Type hints checked with **mypy**

Pre-commit hooks will enforce these automatically:

```bash
pre-commit run --all-files
```

### Writing Tests

- All new features must include tests
- Tests go in the `tests/` directory
- Use pytest fixtures from `conftest.py`
- Aim for >70% coverage

```bash
pytest --cov=src/entegral --cov-report=term-missing
```

### Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add new variant filtering function
fix: correct fold change calculation for zero means
docs: update deployment guide
test: add tests for pathway analysis
refactor: extract data loading into separate module
```

## 🔀 Pull Request Process

1. Update documentation if needed
2. Add tests for new functionality
3. Ensure all tests pass: `pytest`
4. Ensure code quality: `pre-commit run --all-files`
5. Update `CHANGELOG.md` with your changes
6. Submit a PR against the `main` branch
7. Fill out the PR template completely

## 🐛 Reporting Bugs

Use the [Bug Report](https://github.com/DrWeems/entegral-health-analytics-engine/issues/new?template=bug_report.md) template.

## 💡 Requesting Features

Use the [Feature Request](https://github.com/DrWeems/entegral-health-analytics-engine/issues/new?template=feature_request.md) template.

## 📋 Code of Conduct

Please read our [Code of Conduct](CODE_OF_CONDUCT.md) before contributing.

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.
