import requests


API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = ""

def translate_to_english(text):

    prompt = f"""
Translate the following Thai text into English.

Only return the translated English text.

Text:
{text}
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    if "choices" in result:
        return result["choices"][0]["message"]["content"]
    else:
        return f"Error: {result}"


# CLI Interface
print("🌐 AI Translator (Thai → English)")

while True:
    text = input("\nEnter Thai text (or 'exit'): ")

    if text.lower() == "exit":
        print("👋 Exiting...")
        break

    translation = translate_to_english(text)

    print("🇬🇧 English:", translation)