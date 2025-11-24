# Claude Conversation Examples

This document provides practical examples of using Claude as your Home Assistant voice assistant.

## Basic Device Control

### Lights

```
User: "Turn on the living room lights"
Claude: "I've turned on the living room lights."

User: "Make the bedroom lights blue"
Claude: "I've changed the bedroom lights to blue."

User: "Dim the kitchen lights to 50%"
Claude: "I've set the kitchen lights to 50% brightness."

User: "Turn off all lights"
Claude: "I've turned off all the lights in your home."
```

### Climate Control

```
User: "Set the thermostat to 72 degrees"
Claude: "I've set the thermostat to 72°F."

User: "What's the temperature in the living room?"
Claude: "The living room temperature is currently 68°F."

User: "Turn on the AC"
Claude: "I've switched the climate control to cooling mode."
```

### Media

```
User: "Pause the TV"
Claude: "I've paused the TV in the living room."

User: "Set the volume to 50%"
Claude: "I've set the volume to 50%."
```

## Advanced Queries

### Status Checks

```
User: "What's happening in my home?"
Claude: "Let me check your home status. The living room lights are on,
the thermostat is set to 72°F and currently at 70°F, the front door
is locked, and the bedroom TV is off."

User: "Are all the doors locked?"
Claude: "Yes, I've checked all doors: the front door and back door
are both locked."

User: "What lights are on?"
Claude: "Currently, you have the living room lights and kitchen lights on."
```

### Multi-Room Control

```
User: "Turn off all lights downstairs"
Claude: "I've turned off the lights in the living room, kitchen,
and dining room."

User: "Set all bedroom lights to warm white"
Claude: "I've changed the master bedroom, guest bedroom, and kids'
bedroom lights to warm white."
```

## Scene-Like Commands

### Morning Routine

```
User: "Good morning"
Claude: "Good morning! I've opened the bedroom blinds, turned on the
kitchen lights, and set the thermostat to 72°F. The coffee maker will
start in 5 minutes."
```

### Leaving Home

```
User: "I'm leaving"
Claude: "Have a good day! I've turned off all lights, locked the front
and back doors, set the thermostat to away mode at 68°F, and armed
the security system."
```

### Movie Time

```
User: "Let's watch a movie"
Claude: "Setting up movie mode! I've dimmed the living room lights to 20%,
turned off other lights, and switched the TV to HDMI 1."
```

### Bedtime

```
User: "Good night"
Claude: "Good night! I've turned off all lights except the bedroom lamp
(at 10%), locked all doors, set the thermostat to 65°F for sleeping,
and activated night mode on your alarm system."
```

## Contextual Conversations

### Follow-up Questions

```
User: "What's the weather?"
Claude: "It's currently 75°F and sunny outside."

User: "Should I adjust the AC?"
Claude: "Given it's 75°F outside and your home is at 72°F, your current
setting seems comfortable. Would you like me to adjust it?"

User: "No, that's fine"
Claude: "Sounds good! Let me know if you need anything else."
```

### Problem Solving

```
User: "It's too bright in here"
Claude: "I can help with that. I've dimmed the living room lights to 30%.
Is that better?"

User: "Still too bright"
Claude: "I've reduced them to 10%. How's that?"

User: "Perfect"
Claude: "Great! I'll remember you prefer lower lighting in the evening."
```

## Advanced Automations

### Energy Saving

```
User: "Help me save energy"
Claude: "I've analyzed your home and made these changes: turned off
3 lights in empty rooms, adjusted the thermostat down 2 degrees,
and powered off standby devices. This should save approximately
200W of power."
```

### Comfort Optimization

```
User: "Make it cozy"
Claude: "Creating a cozy atmosphere! I've set the lights to warm white
at 40% brightness, increased the temperature to 72°F, and turned on
the fireplace."
```

### Party Mode

```
User: "I'm having a party"
Claude: "Party mode activated! I've set the lights to color cycle,
increased the brightness in common areas, adjusted the thermostat
for more people, and set the music volume to 65%."
```

## Custom System Prompts

### Example 1: Concise Assistant

```yaml
prompt: |
  You are a smart home controller. Be brief and direct.
  Confirm actions in one sentence. Execute commands efficiently.
```

**Result:**
```
User: "Turn on the lights"
Claude: "Lights on."
```

### Example 2: Friendly Assistant

```yaml
prompt: |
  You are a friendly, conversational AI assistant managing a smart home.
  Be warm, use the user's name, and make proactive suggestions.
  Show personality while being helpful.
```

**Result:**
```
User: "Turn on the lights"
Claude: "Sure thing! I've turned on the lights for you. By the way,
I noticed it's getting dark earlier now - would you like me to create
an automation to turn them on automatically at sunset?"
```

### Example 3: Technical Assistant

```yaml
prompt: |
  You are an advanced smart home AI with deep technical knowledge.
  Provide detailed information about device states, energy usage,
  and system status. Use proper technical terminology.
```

**Result:**
```
User: "Turn on the lights"
Claude: "Executed homeassistant.light.turn_on service for entity_id
light.living_room. Current state: on, brightness: 255 (100%),
color_temp: 4000K, power draw: ~9W."
```

## Integration with Other Services

### Weather-Based Automation

```
User: "Adjust things based on the weather"
Claude: "I see it's going to be hot today (85°F forecast). I've
pre-cooled your home to 70°F, closed the smart blinds on the south
side, and set the AC to eco mode."
```

### Calendar Integration

```
User: "What do I have today?"
Claude: "You have a meeting at 2 PM. I'll make sure the home office
is comfortable - setting the AC to 72°F and ensuring good lighting."
```

## Troubleshooting Examples

### Device Not Responding

```
User: "Turn on the garage light"
Claude: "I tried to turn on the garage light, but it appears to be
offline or unresponsive. Would you like me to check other devices
or try again?"
```

### Clarification Needed

```
User: "Turn on the light"
Claude: "You have lights in several rooms. Which one would you like
me to turn on? Living room, bedroom, kitchen, or bathroom?"

User: "Living room"
Claude: "I've turned on the living room light."
```

## Tips for Best Results

1. **Be Natural**: Talk to Claude like you would to a person
   - ✅ "Make it warmer in here"
   - ❌ "climate.set_temperature temperature=72"

2. **Use Context**: Claude remembers the conversation
   - "Turn on the bedroom lights" → "Make them blue" → "Brighter please"

3. **Be Specific When Needed**: Use room names or device names
   - ✅ "Turn on the kitchen lights"
   - ⚠️ "Turn on the lights" (may need clarification)

4. **Ask for Help**: Claude can explain and suggest
   - "What can you control?"
   - "How can I automate my morning routine?"
   - "What's the most energy-efficient temperature?"

5. **Combine Actions**: Request multiple things at once
   - "Turn off the lights and lock the doors"
   - "Make the living room cozy and start some music"

## Voice Assistant Tips

When using Claude with Home Assistant Voice:

1. **Clear Speech**: Speak clearly for best recognition
2. **Wake Word**: Use your configured wake word ("Hey Jarvis", etc.)
3. **Pause**: Give Claude a moment to process complex requests
4. **Feedback**: Claude will confirm actions audibly

Example interaction:
```
You: "Hey Jarvis, turn on the porch light"
Claude: "I've turned on the porch light."
```

---

Have fun experimenting with your Claude-powered smart home! The more you use it, the better you'll get at natural conversations with your home.
