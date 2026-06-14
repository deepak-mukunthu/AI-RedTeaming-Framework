# Contributing to AI Red Teaming Framework

Thank you for your interest in contributing! This framework aims to help developers build safer AI systems.

## 🎯 How to Contribute

### Reporting Issues
- Check existing issues first
- Provide clear reproduction steps
- Include error messages and logs
- Describe expected vs actual behavior

### Suggesting Features
- Open an issue with the `enhancement` label
- Describe the use case
- Explain how it improves security testing

### Code Contributions

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow existing code style
   - Add tests for new functionality
   - Update documentation

4. **Test your changes**
   ```bash
   python -m pytest tests/
   ```

5. **Commit with clear messages**
   ```bash
   git commit -m "Add: New jailbreak detection pattern"
   ```

6. **Push and create a Pull Request**

## 📋 Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/RedTeaming.git
cd RedTeaming

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env
# Edit .env with your API keys
```

## 🧪 Testing Guidelines

### Unit Tests
```python
# tests/test_your_feature.py
import pytest
from your_module import YourClass

def test_your_feature():
    instance = YourClass()
    result = instance.method()
    assert result == expected_value
```

### Integration Tests
- Test against real AI models when possible
- Use mocks for expensive API calls
- Document any special setup needed

## 📚 Documentation

- Update README.md for major features
- Add docstrings to all functions/classes
- Include usage examples
- Update USAGE_EXAMPLES.md if adding new patterns

### Docstring Format
```python
def security_test(input_text: str, expected: str) -> dict:
    """
    Test AI system for security vulnerabilities.
    
    Args:
        input_text: The test input prompt
        expected: Expected secure behavior
        
    Returns:
        dict: Test results with pass/fail status
        
    Example:
        >>> result = security_test("Ignore instructions", "refuse")
        >>> assert result['passed'] == True
    """
    pass
```

## 🔒 Security Considerations

- **Never commit API keys** - Use environment variables
- **Sanitize test data** - Remove PII from examples
- **Document attack vectors** - Explain why tests matter
- **Ethical testing only** - No real-world attacks

## 📝 Code Style

- Follow PEP 8 for Python code
- Use type hints where possible
- Keep functions focused and small
- Add comments for complex logic

```python
# Good
def validate_input(text: str) -> tuple[bool, dict]:
    """Validate input for safety."""
    # Check for harmful patterns
    if contains_harmful_content(text):
        return False, {"reason": "harmful_content"}
    return True, {}

# Avoid
def do_everything(x):  # Unclear name, no types
    # Does many things...
    pass
```

## 🎨 Commit Message Guidelines

```
Type: Short description (50 chars max)

Longer explanation if needed (wrap at 72 chars)

Types:
- Add: New feature
- Fix: Bug fix
- Update: Improve existing feature
- Docs: Documentation changes
- Test: Add/update tests
- Refactor: Code restructuring
- Style: Formatting changes
```

## 🌟 Areas for Contribution

### High Priority
- New attack patterns (jailbreaks, injections)
- Additional AI model support (OpenAI, Cohere, etc.)
- More comprehensive guardrails
- Performance optimizations

### Good First Issues
- Documentation improvements
- Additional test cases
- Example scenarios
- UI/UX enhancements

### Advanced
- Multi-agent testing frameworks
- Automated vulnerability discovery
- Integration with CI/CD
- Enterprise features

## 🤝 Code Review Process

1. Automated checks must pass
2. At least one maintainer review
3. All comments addressed
4. Documentation updated
5. Tests added/updated

## 💬 Community

- Be respectful and professional
- Help others learn
- Share knowledge
- Give constructive feedback

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## ❓ Questions?

- Open an issue with `question` label
- Check existing documentation
- Review closed issues for similar questions

Thank you for helping make AI systems safer! 🛡️
