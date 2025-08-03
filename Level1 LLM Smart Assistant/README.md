
# Level 1 — Smart Assistant (LLM-Only with Prompt Engineering)

## Overview

This project implements a command-line chatbot that demonstrates prompt engineering using a real LLM hosted on Groq Cloud.  
It answers conceptual questions step-by-step and politely refuses to solve arithmetic queries.

This solution fulfills the Level 1 requirements of the Python Software Engineer Assignment, including:
- Integration with an actual LLM API (Groq via OpenAI-compatible endpoint)
- Clear step-by-step response formatting through prompt engineering
- Detection and refusal of math-related input
- Logging of user interactions
- Output formatting cleanup for improved readability

## Features

- Groq Cloud API integration
- Prompt engineering to force step-by-step explanations
- Math query detection and polite refusal
- Greeting detection (e.g., "hi", "hello")
- Cleanup of markdown-style output (e.g., removal of `*`, `_`, `-`)
- Interaction logging to a JSON file

## Files Included

| File              | Description                                         |
|-------------------|-----------------------------------------------------|
| `chatbot.py`      | Main Python chatbot implementation                  |
| `interactions.json` | Automatically generated log of user interactions |
| `README.md`       | Project documentation and usage instructions        |

## Setup and Execution

### 1. Install dependencies

```bash
pip install requests
```

### 2. Set up your Groq API key

1. Visit [https://console.groq.com](https://console.groq.com)
2. Generate an API key
3. Replace the `GROQ_API_KEY` variable in `chatbot.py` with your actual key

### 3. Run the chatbot

```bash
python chatbot.py
```

## Sample Interaction

```
You: hello
Bot: Hello! How can I help you today?

You: Why is the sky blue?
Bot:
Step 1: Sunlight contains all visible colors.
Step 2: Blue light scatters more in the atmosphere due to its short wavelength.
Step 3: This scattered blue light is what we observe.

You: What is 15 + 23?
Bot: I'm designed not to do math calculations. Please use a calculator tool for that.

You: exit
Bot: Goodbye!
```

## Sample Log Output (`interactions.json`)

```json
[
  {
    "timestamp": "2025-08-02 21:05:00",
    "user_input": "Why is the sky blue?",
    "bot_response": "Step 1: Sunlight contains all visible colors. ..."
  },
  {
    "timestamp": "2025-08-02 21:05:10",
    "user_input": "What is 15 + 23?",
    "bot_response": "I'm designed not to do math calculations. Please use a calculator tool for that."
  }
]
```

## Submission Criteria Covered

| Requirement                      | Status |
|----------------------------------|--------|
| Actual LLM API integration       | Implemented via Groq API (OpenAI-compatible) |
| Prompt engineering               | Structured step-by-step answers enforced     |
| Math detection and refusal       | Implemented using regex and keyword checks   |
| Greeting support                 | Included                                     |
| Output formatting cleanup        | Implemented using regex                      |
| Interaction logging              | Saved to `interactions.json`                |

## Notes

- This implementation can be extended to Level 2 by integrating a calculator tool for math operations.
- It is recommended to store the API key in a `.env` file for production or version-controlled environments.
