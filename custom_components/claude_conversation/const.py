"""Constants for the Claude Conversation integration."""
from typing import Final

DOMAIN: Final = "claude_conversation"

# Configuration constants
CONF_API_KEY: Final = "api_key"
CONF_MODEL: Final = "model"
CONF_TEMPERATURE: Final = "temperature"
CONF_MAX_TOKENS: Final = "max_tokens"
CONF_PROMPT: Final = "prompt"
CONF_ATTACH_USERNAME: Final = "attach_username"

# Default values
DEFAULT_MODEL: Final = "claude-sonnet-4-5-20250929"
DEFAULT_TEMPERATURE: Final = 1.0
DEFAULT_MAX_TOKENS: Final = 4096
DEFAULT_PROMPT: Final = """You are Claude, a helpful AI assistant integrated with Home Assistant. You can control smart home devices, check their status, and help the user manage their home.

When the user asks you to control devices:
- Use the provided device and entity information to understand what's available
- Be specific about which devices you're controlling
- Confirm actions clearly

Current available devices and entities will be provided in the conversation context.

Be conversational, helpful, and proactive in suggesting automations or improvements to the user's smart home setup."""

DEFAULT_ATTACH_USERNAME: Final = True

# Available models
MODELS = [
    "claude-sonnet-4-5-20250929",
    "claude-sonnet-4-20250514",
    "claude-opus-4-20250514",
    "claude-3-5-sonnet-20241022",
    "claude-3-5-sonnet-20240620",
    "claude-3-opus-20240229",
    "claude-3-sonnet-20240229",
    "claude-3-haiku-20240307",
]
