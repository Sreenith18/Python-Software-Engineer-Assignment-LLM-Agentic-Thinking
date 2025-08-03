# Level 2 — LLM + Calculator Tool Integration

## Overview
This project builds upon the Level 1 LLM chatbot by integrating a calculator tool to handle basic arithmetic queries. The assistant intelligently decides whether to call the calculator tool or rely on the LLM based on the user's input. If a math-related query is detected, the calculator tool is used to return accurate results, while non-math queries are handled by the LLM.

## Features
- **LLM Integration**: Uses the Groq LLM (LLaMA3-8B) to answer factual and conversational queries.
- **Calculator Tool Integration**: Arithmetic expressions like addition and multiplication are parsed and computed by a custom calculator module.
- **Tool Triggering Logic**: The chatbot distinguishes between factual, mathematical, and multi-step queries to invoke the appropriate module.
- **Logging**: All interactions are saved to `interactions_level2.json`.

## Setup

### Prerequisites
- Python 3.7+
- `requests` library

### Files Included
- `chatbot_with_tool.py`: Main chatbot interface
- `calculator_tool.py`: Simple calculator for arithmetic expressions
- `interactions_level2.json`: Automatically generated log of all user-bot interactions

### Environment Variables
Replace `GROQ_API_KEY` in `chatbot_with_tool.py` with your valid Groq API key.

## How It Works

1. User inputs are categorized using pattern matching (math, fact, greeting, multi-query).
2. If a math pattern is found, the expression is parsed and evaluated using the calculator tool.
3. If it's a factual question, the LLM responds directly.
4. If both types appear in one message, the system gracefully responds that multi-step queries aren't supported (as multi-step is part of Level 3).

## Example Interactions

```
You: What is 12 times 7?
Bot: The calculator tool is being used.
The result is: 84

You: Capital of France?
Bot: The capital of France is Paris.

You: Multiply 9 and 8, and also tell me the capital of Japan.
Bot: I'm currently not able to handle multiple questions in a single input. Please ask one at a time.
```

## Limitations
- Multi-step or compound queries are not supported in this level.
- Arithmetic parsing supports only basic phrases and symbols.

## Logging
At the end of each session, all interactions are logged into `interactions_level2.json` for review and analysis.

