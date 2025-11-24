# Claude Conversation for Home Assistant

Transform your Home Assistant voice assistant with Claude AI! This custom integration replaces Gemini (or any other conversation agent) with Claude, Anthropic's advanced AI assistant, giving your smart home a powerful brain that can understand context, control devices, and provide intelligent responses.

## Features

- **Advanced AI Conversation**: Use Claude's state-of-the-art language models for natural conversations
- **Device Control**: Claude can control your smart home devices through natural language
- **Context Awareness**: Claude understands your home's layout, device states, and can make intelligent decisions
- **Multiple Models**: Support for all Claude models including Sonnet 4.5, Opus 4, and Haiku
- **Conversation History**: Maintains context across multiple interactions
- **Customizable**: Configure system prompts, temperature, and other parameters
- **Easy Setup**: Simple UI-based configuration through Home Assistant

## Installation

### Method 1: Manual Installation

1. Copy the `custom_components/claude_conversation` directory to your Home Assistant `config/custom_components/` directory:
   ```bash
   cd /config
   mkdir -p custom_components
   cp -r /path/to/Claude_HA2/custom_components/claude_conversation custom_components/
   ```

2. Restart Home Assistant

3. Go to **Settings** → **Devices & Services** → **Add Integration**

4. Search for "Claude Conversation" and click to add it

### Method 2: HACS (Future)

This integration will be available through HACS in the future.

## Configuration

### Initial Setup

1. Get your Anthropic API key from [console.anthropic.com](https://console.anthropic.com/)

2. In Home Assistant:
   - Go to **Settings** → **Devices & Services**
   - Click **Add Integration**
   - Search for "Claude Conversation"
   - Enter your configuration:
     - **API Key**: Your Anthropic API key
     - **Model**: Choose your preferred Claude model (default: Claude Sonnet 4.5)
     - **Temperature**: Control response randomness (0.0 = focused, 1.0 = creative)
     - **Max Tokens**: Maximum response length (256-8192)
     - **System Prompt**: Customize Claude's behavior and personality
     - **Attach Username**: Include the user's name in conversations

3. Click **Submit** to complete setup

### Setting as Default Conversation Agent

To use Claude as your voice assistant:

1. Go to **Settings** → **Voice Assistants**
2. Select your voice assistant (or create a new one)
3. Under **Conversation Agent**, select "Claude Conversation"
4. Save your changes

Now when you talk to your Home Assistant voice assistant, you'll be talking to Claude!

## Usage

### Voice Commands

Talk naturally to your Home Assistant! Claude understands context and can control your devices:

**Examples:**
- "Turn on the living room lights"
- "Set the bedroom temperature to 72 degrees"
- "What's the temperature in the kitchen?"
- "Turn off all the lights"
- "Make the bedroom lights blue"
- "Is the front door locked?"
- "Set the thermostat to cool mode"

### Text Conversations

You can also use Claude in Home Assistant's conversation interface:

1. Go to **Settings** → **Voice Assistants** → **Assist**
2. Type your message in the text box
3. Claude will respond and control devices as needed

### Advanced Features

**Context Awareness:**
Claude knows about all your exposed devices, their states, and locations. It can make intelligent decisions like:
- "Turn on the lights in the bedroom" (knows which lights are in the bedroom)
- "What's happening in my home?" (can summarize device states)
- "Make it cozy" (can adjust lights, temperature, etc.)

**Multi-Step Operations:**
Claude can perform complex multi-step tasks:
- "Get ready for bed" → Turns off lights, locks doors, adjusts temperature
- "I'm leaving" → Can check if doors are locked, turn off lights, adjust thermostat

## Configuration Options

| Option | Description | Default |
|--------|-------------|---------|
| **API Key** | Your Anthropic API key | Required |
| **Model** | Claude model to use | claude-sonnet-4-5-20250929 |
| **Temperature** | Response creativity (0.0-1.0) | 1.0 |
| **Max Tokens** | Maximum response length | 4096 |
| **System Prompt** | Customize Claude's behavior | Default prompt |
| **Attach Username** | Include user's name in context | true |

### Available Models

- `claude-sonnet-4-5-20250929` - Latest Sonnet (recommended)
- `claude-sonnet-4-20250514` - Sonnet 4
- `claude-opus-4-20250514` - Most capable model
- `claude-3-5-sonnet-20241022` - Claude 3.5 Sonnet (newer)
- `claude-3-5-sonnet-20240620` - Claude 3.5 Sonnet (older)
- `claude-3-opus-20240229` - Claude 3 Opus
- `claude-3-sonnet-20240229` - Claude 3 Sonnet
- `claude-3-haiku-20240307` - Fastest, most economical

### Customizing the System Prompt

You can customize how Claude behaves by editing the system prompt. Examples:

**Friendly Assistant:**
```
You are a friendly AI assistant helping manage a smart home. Be conversational,
warm, and proactive in suggesting ways to make the home more comfortable.
```

**Concise Assistant:**
```
You are a smart home controller. Be brief and direct. Confirm actions but don't
over-explain. Focus on efficiency.
```

**Tech-Savvy Assistant:**
```
You are an advanced smart home AI with deep technical knowledge. Use proper
terminology and provide detailed information when asked.
```

## Exposed Entities

By default, Claude can see and control entities that are:
- Not hidden
- Registered in the entity registry
- Available in your Home Assistant instance

To control which entities Claude can access:
1. Go to **Settings** → **Voice Assistants** → **Assist**
2. Click **Expose** tab
3. Toggle entities on/off

## Troubleshooting

### Claude isn't responding

1. Check your API key is valid
2. Verify you have credits in your Anthropic account
3. Check Home Assistant logs: **Settings** → **System** → **Logs**

### Claude can't control a device

1. Make sure the entity is exposed to conversation
2. Check the device is online and responding
3. Verify the entity ID exists

### API Errors

- **Authentication Error**: Check your API key
- **Rate Limit**: You've exceeded your API quota
- **Timeout**: Network connectivity issue

### Viewing Logs

Enable debug logging in `configuration.yaml`:
```yaml
logger:
  default: info
  logs:
    custom_components.claude_conversation: debug
```

## API Costs

Using Claude requires an Anthropic API account. Pricing varies by model:

- **Claude 3 Haiku**: Most economical
- **Claude 3 Sonnet**: Balanced performance and cost
- **Claude 3.5 Sonnet**: Enhanced capabilities
- **Claude 4 Sonnet**: Latest balanced model (recommended)
- **Claude 4 Opus**: Most capable, highest cost

For current pricing, visit [anthropic.com/pricing](https://www.anthropic.com/pricing)

**Tips to reduce costs:**
- Use Haiku for simple commands
- Use Sonnet for general use (best balance)
- Reduce max_tokens if you don't need long responses
- Monitor your usage in the Anthropic console

## Privacy & Security

- Your API key is stored securely in Home Assistant
- Conversations are sent to Anthropic's API (cloud service)
- Claude sees exposed entity states and names
- No conversation history is sent to Anthropic beyond the current session
- Review Anthropic's privacy policy: [anthropic.com/privacy](https://www.anthropic.com/privacy)

## Development

### Project Structure

```
custom_components/claude_conversation/
├── __init__.py           # Integration setup
├── manifest.json         # Integration metadata
├── const.py             # Constants and defaults
├── config_flow.py       # UI configuration flow
├── conversation.py      # Claude API integration
├── strings.json         # UI strings
└── translations/
    └── en.json          # English translations
```

### Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

### Testing

Test the integration:

1. Install in a test Home Assistant instance
2. Configure with your API key
3. Test voice commands and device control
4. Check logs for errors

## Support

- **Issues**: [GitHub Issues](https://github.com/smmarczak/Claude_HA2/issues)
- **Discussions**: [GitHub Discussions](https://github.com/smmarczak/Claude_HA2/discussions)
- **Home Assistant Community**: [Home Assistant Forums](https://community.home-assistant.io/)

## License

This project is provided as-is for use with Home Assistant.

## Credits

- Built with [Anthropic's Claude API](https://www.anthropic.com/)
- Designed for [Home Assistant](https://www.home-assistant.io/)
- Created by the Home Assistant community

## Changelog

### Version 1.0.0
- Initial release
- Support for all Claude models
- Device control via conversation
- UI-based configuration
- Conversation history
- Tool calling for device control
- Area-aware entity context

## Roadmap

Future enhancements planned:
- [ ] Custom tool definitions
- [ ] Automation suggestions
- [ ] Scene creation via conversation
- [ ] Multi-language support
- [ ] Conversation memory persistence
- [ ] Advanced context management
- [ ] Integration with Home Assistant automations
- [ ] Custom entity filtering

---

**Enjoy your new Claude-powered smart home!** 🏠🤖
