"""The Claude Conversation integration."""
from __future__ import annotations

import logging
from typing import Literal

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryNotReady

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)

PLATFORMS: list[Platform] = []


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up Claude Conversation from a config entry."""
    _LOGGER.debug("Setting up Claude Conversation integration")

    # Store the config entry data in hass.data
    hass.data.setdefault(DOMAIN, {})
    hass.data[DOMAIN][entry.entry_id] = entry.data

    # Register the conversation agent
    from homeassistant.components import conversation

    # Import our conversation agent
    from .conversation import ClaudeConversationAgent

    # Create and register the agent
    agent = ClaudeConversationAgent(hass, entry)
    conversation.async_set_agent(hass, entry, agent)

    _LOGGER.info("Claude Conversation integration setup complete")

    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    _LOGGER.debug("Unloading Claude Conversation integration")

    # Unregister the conversation agent
    from homeassistant.components import conversation
    conversation.async_unset_agent(hass, entry)

    # Remove data
    hass.data[DOMAIN].pop(entry.entry_id)

    return True


async def async_reload_entry(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Reload config entry."""
    await async_unload_entry(hass, entry)
    await async_setup_entry(hass, entry)
