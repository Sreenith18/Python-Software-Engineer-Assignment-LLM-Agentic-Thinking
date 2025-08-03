
# Level 3 — Full Agentic AI Assistant with Multi-Step Reasoning

## Overview

This project implements a full agentic chatbot that can:
- Understand and execute multi-step instructions
- Use external tools (Calculator & Translator)
- Provide factual responses using an LLM (Groq API)
- Maintain a log of all interactions

## Project Structure

```
Level3 LLM Smart Assistant/
├── full_agent.py               # Main chatbot logic with agentic behavior
├── calculator_tool.py          # Arithmetic calculator tool
├── translator_tool.py          # Translation tool (English → German)
├── interactions_level3.json    # Saved interaction logs
└── README.md                   # Project documentation (this file)
```

## Requirements

- Python 3.7+
- Internet connection
- Groq API key (for both LLM and translation tasks)

### Python Libraries

Install dependencies:

```bash
pip install requests
```

## Configuration

Replace the placeholder API key in both `full_agent.py` and `translator_tool.py`:

```python
GROQ_API_KEY = "your_groq_api_key_here"
```

## Features

### Multi-Step Task Handling

Handles queries like:
- “Translate ‘Good Morning’ into German and then multiply 5 and 6.”
- “Add 10 and 20, then translate ‘Have a nice day’ into German.”
- “Tell me the capital of Italy, then multiply 12 and 12.”
- “Add 2 and 2 and multiply 3 and 3.”

### Calculator Tool

Handles natural language math like:
- “Add 5 and 10”
- “Multiply 6 and 7”
- “5 * 5”

Supports chained steps using `and`, `then`, or `.`

### Translation Tool (English → German)

Accepts:
- “Translate 'Good night' into German”
- “Good morning in German”

Uses Groq LLM to get accurate translations.

### LLM Reasoning

Handles general knowledge and factual questions like:
- “What is the capital of Japan?”
- “Who is the president of India?”

## Sample Conversations

```
You: Translate 'Good Morning' into German and then multiply 5 and 6.
Bot:
Translation result: Guten Morgen
The calculator tool is being used.
The result is: 30

You: Add 2 and 2 and multiply 3 and 3.
Bot:
The calculator tool is being used.
The result of '2 + 2' is: 4
The result of '3 * 3' is: 9

You: Tell me the capital of Italy, then multiply 12 and 12.
Bot:
The capital of Italy is Rome (Italian: Roma).
The calculator tool is being used.
The result is: 144
```

## Logging

Every user interaction is saved into `interactions_level3.json` for traceability and evaluation.

```json
[
  {
    "timestamp": "2025-08-02 14:30:11",
    "user_input": "Add 5 and 5",
    "steps": [
      {
        "step": "Add 5 and 5",
        "response": "The calculator tool is being used.\nThe result is: 10"
      }
    ],
    "bot_response": "The calculator tool is being used.\nThe result is: 10"
  }
]
```

## Testing Scenarios (Mandatory Use Cases)

| User Input | Expected Behavior |
|------------|-------------------|
| Translate "Good Morning" into German and multiply 5 and 6 | Both translation and math completed |
| Add 10 and 20, then translate "Have a nice day" into German | Both tasks executed in order |
| Tell me the capital of Italy, then multiply 12 and 12 | Factual + math task completed |
| Add 2 and 2 and multiply 3 and 3 | Both math operations done correctly |

## Known Limitations

- Doesn’t yet support long memory or context between conversations.
- Handles two-step commands, but not deeply nested reasoning chains.
- Only translates English to German.

## Support

For any issues, share your exact input and attach your `interactions_level3.json` if available. Confirm that your Groq API key is working.
