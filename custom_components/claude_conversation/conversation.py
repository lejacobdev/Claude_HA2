"""Conversation agent for Claude integration."""
from __future__ import annotations

import json
import logging
from typing import Any, Literal

import anthropic
from anthropic.types import MessageParam, TextBlock, ToolUseBlock

from homeassistant.components import conversation
from homeassistant.components.conversation import AbstractConversationAgent
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import ATTR_NAME, MATCH_ALL
from homeassistant.core import HomeAssistant
from homeassistant.helpers import area_registry as ar, device_registry as dr, entity_registry as er, intent
from homeassistant.util import ulid

from .const import (
    CONF_API_KEY,
    CONF_ATTACH_USERNAME,
    CONF_MAX_TOKENS,
    CONF_MODEL,
    CONF_PROMPT,
    CONF_TEMPERATURE,
    DEFAULT_ATTACH_USERNAME,
    DEFAULT_MAX_TOKENS,
    DEFAULT_MODEL,
    DEFAULT_PROMPT,
    DEFAULT_TEMPERATURE,
)

_LOGGER = logging.getLogger(__name__)


class ClaudeConversationAgent(AbstractConversationAgent):
    """Claude conversation agent."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        """Initialize the agent."""
        self.hass = hass
        self.entry = entry
        self.history: dict[str, list[MessageParam]] = {}

    @property
    def attribution(self) -> conversation.AttributionResult | None:
        """Return attribution for the agent."""
        return {"name": "Powered by Claude", "url": "https://www.anthropic.com"}

    @property
    def supported_languages(self) -> list[str]:
        """Return list of supported languages."""
        return MATCH_ALL

    async def async_process(
        self, user_input: conversation.ConversationInput
    ) -> conversation.ConversationResult:
        """Process a sentence."""
        _LOGGER.debug("Processing conversation input: %s", user_input.text)

        # Get configuration
        api_key = self.entry.data.get(CONF_API_KEY)
        model = self.entry.data.get(CONF_MODEL, DEFAULT_MODEL)
        temperature = self.entry.data.get(CONF_TEMPERATURE, DEFAULT_TEMPERATURE)
        max_tokens = self.entry.data.get(CONF_MAX_TOKENS, DEFAULT_MAX_TOKENS)
        prompt = self.entry.data.get(CONF_PROMPT, DEFAULT_PROMPT)
        attach_username = self.entry.data.get(CONF_ATTACH_USERNAME, DEFAULT_ATTACH_USERNAME)

        # Create Anthropic client
        client = anthropic.AsyncAnthropic(api_key=api_key)

        # Get conversation history
        conversation_id = user_input.conversation_id or ulid.ulid()
        if conversation_id not in self.history:
            self.history[conversation_id] = []

        # Prepare the exposed entities context
        exposed_entities = self._get_exposed_entities()
        context_prompt = self._build_context_prompt(exposed_entities)

        # Build the full system prompt
        system_prompt = f"{prompt}\n\n{context_prompt}"

        # Add username if configured
        if attach_username and user_input.context and user_input.context.user_id:
            user = await self.hass.auth.async_get_user(user_input.context.user_id)
            if user and user.name:
                system_prompt = f"{system_prompt}\n\nThe user's name is {user.name}."

        # Add user message to history
        user_message = user_input.text
        self.history[conversation_id].append({
            "role": "user",
            "content": user_message,
        })

        # Define tools for controlling Home Assistant
        tools = self._get_tools()

        try:
            # Call Claude API with tool use
            response = await client.messages.create(
                model=model,
                max_tokens=max_tokens,
                temperature=temperature,
                system=system_prompt,
                messages=self.history[conversation_id],
                tools=tools,
            )

            _LOGGER.debug("Claude API response: %s", response)

            # Process the response and handle tool calls
            response_text = ""
            tool_results = []

            for block in response.content:
                if isinstance(block, TextBlock):
                    response_text += block.text
                elif isinstance(block, ToolUseBlock):
                    # Execute the tool call
                    tool_result = await self._execute_tool(block, user_input.context)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": json.dumps(tool_result),
                    })

            # Add assistant response to history
            self.history[conversation_id].append({
                "role": "assistant",
                "content": response.content,
            })

            # If there were tool calls, get a follow-up response
            if tool_results:
                # Add tool results to history
                self.history[conversation_id].append({
                    "role": "user",
                    "content": tool_results,
                })

                # Get final response after tool execution
                follow_up = await client.messages.create(
                    model=model,
                    max_tokens=max_tokens,
                    temperature=temperature,
                    system=system_prompt,
                    messages=self.history[conversation_id],
                    tools=tools,
                )

                # Extract text from follow-up
                response_text = ""
                for block in follow_up.content:
                    if isinstance(block, TextBlock):
                        response_text += block.text

                # Add to history
                self.history[conversation_id].append({
                    "role": "assistant",
                    "content": follow_up.content,
                })

            intent_response = intent.IntentResponse(language=user_input.language)
            intent_response.async_set_speech(response_text)

            return conversation.ConversationResult(
                response=intent_response,
                conversation_id=conversation_id,
            )

        except anthropic.APIError as err:
            _LOGGER.error("Claude API error: %s", err)
            intent_response = intent.IntentResponse(language=user_input.language)
            intent_response.async_set_error(
                intent.IntentResponseErrorCode.UNKNOWN,
                f"Sorry, I encountered an error: {err}",
            )
            return conversation.ConversationResult(
                response=intent_response,
                conversation_id=conversation_id,
            )

    def _get_exposed_entities(self) -> list[dict[str, Any]]:
        """Get entities exposed to conversation."""
        entity_registry = er.async_get(self.hass)
        area_registry = ar.async_get(self.hass)
        device_registry = dr.async_get(self.hass)

        exposed_entities = []

        for state in self.hass.states.async_all():
            entity_id = state.entity_id

            # Check if entity is exposed to conversation
            entity_entry = entity_registry.async_get(entity_id)
            if entity_entry and not entity_entry.hidden_by:
                # Get area name
                area_name = None
                if entity_entry.area_id:
                    area = area_registry.async_get_area(entity_entry.area_id)
                    if area:
                        area_name = area.name
                elif entity_entry.device_id:
                    device = device_registry.async_get(entity_entry.device_id)
                    if device and device.area_id:
                        area = area_registry.async_get_area(device.area_id)
                        if area:
                            area_name = area.name

                exposed_entities.append({
                    "entity_id": entity_id,
                    "name": state.attributes.get(ATTR_NAME, entity_id),
                    "state": state.state,
                    "area": area_name,
                    "attributes": dict(state.attributes),
                })

        return exposed_entities

    def _build_context_prompt(self, entities: list[dict[str, Any]]) -> str:
        """Build context prompt with entity information."""
        if not entities:
            return "No devices are currently available."

        # Group entities by area
        by_area: dict[str, list[dict[str, Any]]] = {}
        for entity in entities:
            area = entity.get("area") or "Unknown"
            if area not in by_area:
                by_area[area] = []
            by_area[area].append(entity)

        context_parts = ["Available devices and their current states:"]

        for area, area_entities in sorted(by_area.items()):
            context_parts.append(f"\n{area}:")
            for entity in area_entities:
                context_parts.append(
                    f"  - {entity['name']} ({entity['entity_id']}): {entity['state']}"
                )

        return "\n".join(context_parts)

    def _get_tools(self) -> list[dict[str, Any]]:
        """Get tool definitions for Claude."""
        return [
            {
                "name": "control_device",
                "description": "Control a Home Assistant device by calling a service. Use this to turn devices on/off, set brightness, change temperature, etc.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "entity_id": {
                            "type": "string",
                            "description": "The entity ID of the device to control (e.g., 'light.living_room')",
                        },
                        "service": {
                            "type": "string",
                            "description": "The service to call (e.g., 'turn_on', 'turn_off', 'toggle'). Format: 'domain.service' or just 'service' if domain matches entity.",
                        },
                        "service_data": {
                            "type": "object",
                            "description": "Optional service data/parameters (e.g., {'brightness': 255, 'color_name': 'red'})",
                        },
                    },
                    "required": ["entity_id", "service"],
                },
            },
            {
                "name": "get_state",
                "description": "Get the current state and attributes of a Home Assistant entity.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "entity_id": {
                            "type": "string",
                            "description": "The entity ID to query (e.g., 'sensor.temperature')",
                        },
                    },
                    "required": ["entity_id"],
                },
            },
        ]

    async def _execute_tool(
        self, tool_use: ToolUseBlock, context: conversation.ConversationContext | None
    ) -> dict[str, Any]:
        """Execute a tool call."""
        tool_name = tool_use.name
        tool_input = tool_use.input

        _LOGGER.debug("Executing tool: %s with input: %s", tool_name, tool_input)

        if tool_name == "control_device":
            return await self._control_device(tool_input, context)
        elif tool_name == "get_state":
            return await self._get_state(tool_input)
        else:
            return {"error": f"Unknown tool: {tool_name}"}

    async def _control_device(
        self, tool_input: dict[str, Any], context: conversation.ConversationContext | None
    ) -> dict[str, Any]:
        """Control a device."""
        entity_id = tool_input.get("entity_id")
        service = tool_input.get("service")
        service_data = tool_input.get("service_data", {})

        if not entity_id or not service:
            return {"error": "Missing entity_id or service"}

        # Parse service (handle both "domain.service" and "service" formats)
        if "." in service:
            domain, service_name = service.split(".", 1)
        else:
            domain = entity_id.split(".", 1)[0]
            service_name = service

        # Add entity_id to service data
        service_data["entity_id"] = entity_id

        try:
            # Call the service
            await self.hass.services.async_call(
                domain,
                service_name,
                service_data,
                blocking=True,
                context=context,
            )

            return {
                "success": True,
                "entity_id": entity_id,
                "service": f"{domain}.{service_name}",
                "message": f"Successfully called {domain}.{service_name} on {entity_id}",
            }
        except Exception as err:
            _LOGGER.error("Error calling service: %s", err)
            return {
                "success": False,
                "error": str(err),
            }

    async def _get_state(self, tool_input: dict[str, Any]) -> dict[str, Any]:
        """Get entity state."""
        entity_id = tool_input.get("entity_id")

        if not entity_id:
            return {"error": "Missing entity_id"}

        state = self.hass.states.get(entity_id)

        if not state:
            return {"error": f"Entity {entity_id} not found"}

        return {
            "entity_id": entity_id,
            "state": state.state,
            "attributes": dict(state.attributes),
        }
