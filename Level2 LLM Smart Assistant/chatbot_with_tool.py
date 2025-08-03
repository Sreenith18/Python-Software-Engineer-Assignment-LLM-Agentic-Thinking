import re
import json
import requests
from datetime import datetime
from calculator_tool import calculate

# Groq API configuration
GROQ_API_KEY = "Yours_API_Key"  # Replace with your real key
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "llama3-8b-8192"

# ---------------- Helper Functions -------------------

def is_math_expression(text: str) -> bool:
    return bool(re.search(r"\d+\s*[\+\-\*/]\s*\d+", text.lower()) or
                re.search(r"(add|plus|sum|subtract|minus|difference|multiply|times|product|divide|divided)", text.lower()))

def extract_math_expression(text: str) -> str:
    text = text.lower().strip()
    conversions = [
        (r'sum\s+of\s+(\d+)\s+and\s+(\d+)', r'\1 + \2'),
        (r'add\s+(\d+)\s+and\s+(\d+)', r'\1 + \2'),
        (r'add\s+(\d+)\s+to\s+(\d+)', r'\2 + \1'),
        (r'subtract\s+(\d+)\s+from\s+(\d+)', r'\2 - \1'),
        (r'(\d+)\s+minus\s+(\d+)', r'\1 - \2'),
        (r'(\d+)\s+plus\s+(\d+)', r'\1 + \2'),
        (r'multiply\s+(\d+)\s+and\s+(\d+)', r'\1 * \2'),
        (r'(\d+)\s+times\s+(\d+)', r'\1 * \2'),
        (r'divide\s+(\d+)\s+by\s+(\d+)', r'\1 / \2'),
        (r'(\d+)\s+divided\s+by\s+(\d+)', r'\1 / \2')
    ]

    for pattern, repl in conversions:
        match = re.search(pattern, text)
        if match:
            return re.sub(pattern, repl, text)

    # Final fallback: keep only valid math characters
    cleaned = re.sub(r"[^\d\+\-\*/\.]", " ", text)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned

def is_multi_query(text: str) -> bool:
    return " and " in text.lower() and is_fact_question(text) and is_math_expression(text)

def is_fact_question(text: str) -> bool:
    fact_keywords = [
        "what is the capital", "who is", "when did", "name of",
        "largest", "smallest", "first", "last", "current", "president of", "prime minister of",
        "capital of", "name the capital of", "state capital of", "head of"
    ]
    text = text.lower()
    return any(phrase in text for phrase in fact_keywords)

def is_greeting(text: str) -> bool:
    return text.lower() in ["hi", "hello", "hey", "good morning", "good evening", "good afternoon"]

def clean_response(text: str) -> str:
    return re.sub(r"[*_`#•>\-]+", "", text).strip()

def build_prompt(user_input: str) -> str:
    return (
        "You are a helpful assistant that always answers step-by-step.\n"
        "Avoid solving direct math calculations.\n"
        f"User question: {user_input}\n"
        "Respond clearly and logically with steps:"
    )

def call_groq_llm(prompt: str, step_by_step: bool = True) -> str:
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant that answers concisely."
            if not step_by_step else
            "You are a helpful assistant that explains everything step-by-step."
        },
        {"role": "user", "content": prompt}
    ]

    payload = {
        "model": MODEL,
        "messages": messages,
        "temperature": 0.7
    }

    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=payload)
        response.raise_for_status()
        content = response.json()["choices"][0]["message"]["content"]
        return clean_response(content)
    except Exception as e:
        return f"Error communicating with Groq: {e}"

# ---------------- Main Chatbot Loop -------------------

def chatbot():
    print("Chatbot with LLM + Calculator Tool\nType 'exit' to quit\n")
    log = []

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print("Bot: Goodbye!")
            break

        entry = {
            "timestamp": str(datetime.now()),
            "user_input": user_input
        }

        if is_greeting(user_input):
            response = "Hello! How can I help you today?"
            entry["tool_used"] = "greeting"

        elif is_multi_query(user_input):
            response = "I'm currently not able to handle multiple questions in a single input. Please ask one at a time."
            entry["tool_used"] = "none"

        elif is_math_expression(user_input):
            expression = extract_math_expression(user_input)
            try:
                result = calculate(expression)
                response = f"The calculator tool is being used.\nThe result is: {result}"
            except Exception as e:
                response = f"The calculator tool is being used.\nError in calculation: {str(e)}"
            entry["tool_used"] = "calculator"
            entry["expression"] = expression

        elif is_fact_question(user_input):
            prompt = user_input
            response = call_groq_llm(prompt, step_by_step=False)
            entry["tool_used"] = "LLM (direct)"

        else:
            prompt = build_prompt(user_input)
            response = call_groq_llm(prompt, step_by_step=True)
            entry["tool_used"] = "LLM (step-by-step)"

        print("Bot:", response)
        print()

        entry["bot_response"] = response
        log.append(entry)

    with open("interactions_level2.json", "w") as f:
        json.dump(log, f, indent=4)
        print("Interaction log saved to interactions_level2.json")

if __name__ == "__main__":
    chatbot()
