
import re
import json
import requests
from datetime import datetime

GROQ_API_KEY = "Your_API_Key"
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "llama3-8b-8192"  

def is_math_operation(text: str) -> bool:
    math_keywords = [
        "add", "plus", "sum", "total", "subtract", "minus", "difference",
        "multiply", "product", "times", "divide", "quotient", "+", "-", "*", "/"
    ]
    return any(keyword in text.lower() for keyword in math_keywords) or bool(re.search(r"\d+\s*[\+\-\*/]\s*\d+", text))

def is_greeting(text: str) -> bool:
    return text.lower() in ["hi", "hello", "hey", "good morning", "good evening", "good afternoon"]

def build_prompt(user_input: str) -> str:
    return (
        "You are a helpful assistant that always answers step-by-step.\n"
        "Avoid solving direct math calculations like addition or multiplication.\n"
        f"User question: {user_input}\n"
        "Respond clearly and logically with steps:"
    )

def clean_llm_response(text: str) -> str:
   
    text = re.sub(r"[*_`#>]+", "", text)
    text = re.sub(r"\n\s*[-•]\s*", "\n", text)  
    return text.strip()

def call_groq_llm(prompt: str) -> str:
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are a helpful assistant that explains everything step-by-step."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }

    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
        raw_output = data["choices"][0]["message"]["content"].strip()
        return clean_llm_response(raw_output)
    except Exception as e:
        return f"Error communicating with Groq LLM: {e}"


def chatbot():
    print("Smart Assistant — Type 'exit' to quit\n")

    interaction_log = []

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Bot: Goodbye! 👋")
            break

        log_entry = {
            "timestamp": str(datetime.now()),
            "user_input": user_input,
        }

        if is_greeting(user_input):
            response = f"{user_input.capitalize()}! How can I help you today?"
        elif is_math_operation(user_input):
            response = "I'm designed not to do math calculations. Please use a calculator tool for that."
        else:
            prompt = build_prompt(user_input)
            response = call_groq_llm(prompt)

        print("Bot:", response)
        print()
        log_entry["bot_response"] = response
        interaction_log.append(log_entry)

    if interaction_log:
        with open("interactions.json", "w") as f:
            json.dump(interaction_log, f, indent=4)
        print(" Interaction log saved to interactions.json")
    else:
        print(" No interactions recorded.")

if __name__ == "__main__":
    chatbot()
