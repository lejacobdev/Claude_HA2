# Contributing to Claude Conversation

Thank you for your interest in contributing to Claude Conversation! This document provides guidelines for contributing to the project.

## Getting Started

1. Fork the repository
2. Clone your fork locally
3. Create a new branch for your feature or bugfix
4. Make your changes
5. Test thoroughly
6. Submit a pull request

## Development Setup

### Prerequisites

- Home Assistant (latest stable version recommended)
- Python 3.11 or higher
- Anthropic API account for testing

### Local Development

1. Clone the repository:
   ```bash
   git clone https://github.com/smmarczak/Claude_HA2.git
   cd Claude_HA2
   ```

2. Copy to your Home Assistant config:
   ```bash
   cp -r custom_components/claude_conversation /path/to/homeassistant/config/custom_components/
   ```

3. Restart Home Assistant

4. Add the integration and test your changes

## Code Style

- Follow PEP 8 style guidelines
- Use type hints for function parameters and return values
- Add docstrings to all functions and classes
- Keep functions focused and single-purpose
- Use descriptive variable names

### Example:

```python
async def async_process(
    self, user_input: conversation.ConversationInput
) -> conversation.ConversationResult:
    """Process a conversation input and return a result.

    Args:
        user_input: The conversation input from the user

    Returns:
        The conversation result with Claude's response
    """
    # Implementation
```

## Testing

Before submitting a pull request:

1. **Manual Testing**:
   - Test the integration setup
   - Test basic voice commands
   - Test device control
   - Test error handling
   - Test with different models

2. **Check for Errors**:
   - Review Home Assistant logs
   - Test with debug logging enabled
   - Ensure no exceptions are raised

3. **Test Different Scenarios**:
   - New installation
   - Upgrade from previous version
   - Multiple entities
   - Network failures
   - API errors

## Pull Request Process

1. **Before Submitting**:
   - Ensure your code follows the style guidelines
   - Test thoroughly
   - Update documentation if needed
   - Update CHANGELOG if applicable

2. **PR Description**:
   - Clearly describe what your PR does
   - Reference any related issues
   - Include screenshots/videos if relevant
   - List any breaking changes

3. **PR Title Format**:
   - Use clear, descriptive titles
   - Examples:
     - "Add support for custom tool definitions"
     - "Fix: Handle API timeout errors gracefully"
     - "Docs: Update installation instructions"

4. **Review Process**:
   - Address reviewer feedback
   - Keep the PR focused on one feature/fix
   - Be patient and respectful

## Areas for Contribution

We welcome contributions in these areas:

### Features

- Custom tool definitions
- Advanced context management
- Conversation memory persistence
- Multi-language support
- Integration with Home Assistant automations
- Scene creation via conversation

### Improvements

- Performance optimizations
- Better error handling
- Improved logging
- Code refactoring
- Documentation enhancements

### Bug Fixes

- API error handling
- Edge cases
- Compatibility issues
- UI/UX improvements

### Documentation

- Tutorial videos
- Blog posts
- Translation to other languages
- FAQ additions
- Example use cases

## Reporting Bugs

When reporting bugs, please include:

1. **Description**: Clear description of the issue
2. **Steps to Reproduce**: Detailed steps to reproduce the bug
3. **Expected Behavior**: What you expected to happen
4. **Actual Behavior**: What actually happened
5. **Environment**:
   - Home Assistant version
   - Integration version
   - Claude model used
   - Browser (if UI-related)
6. **Logs**: Relevant log entries (enable debug logging)
7. **Screenshots**: If applicable

### Example Bug Report:

```markdown
**Description**
Claude fails to control lights when using color names

**Steps to Reproduce**
1. Say "Make the living room lights blue"
2. Check the lights

**Expected Behavior**
Lights should turn blue

**Actual Behavior**
Lights don't change color, error in logs

**Environment**
- Home Assistant: 2024.1.0
- Integration: 1.0.0
- Model: claude-sonnet-4-5-20250929

**Logs**
```
ERROR custom_components.claude_conversation: Invalid color name
```
```

## Feature Requests

We welcome feature requests! Please:

1. **Check Existing Issues**: See if someone already requested it
2. **Be Specific**: Clearly describe the feature and use case
3. **Explain Benefits**: Why would this be useful?
4. **Consider Alternatives**: Are there other ways to achieve this?

### Example Feature Request:

```markdown
**Feature Request: Custom Tool Definitions**

**Description**
Allow users to define custom tools that Claude can use

**Use Case**
Users want Claude to interact with custom integrations not covered
by the default tools

**Proposed Solution**
Add a configuration option for custom tool schemas

**Alternatives**
Could use template sensors, but direct tool access would be cleaner

**Additional Context**
This would enable integration with custom components like custom
security systems, pool controllers, etc.
```

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Assume good intentions
- Help others learn and grow

## Questions?

- Open an issue with the "question" label
- Join discussions on GitHub Discussions
- Check the Home Assistant community forums

## License

By contributing, you agree that your contributions will be licensed under the same license as the project (MIT License).

## Recognition

Contributors will be recognized in:
- GitHub contributors list
- Release notes (for significant contributions)
- README credits section

Thank you for contributing to making smart homes smarter with Claude! 🏠🤖
