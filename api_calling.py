
import os
import requests
import json

# 1. API endpoint
url = "https://api.groq.com/openai/v1/chat/completions"

# 2. Get API key from environment variable
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY environment variable is missing")

# 3. Request headers
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

# 4. Request payload
payload = {
    "model": "openai/gpt-oss-20b",
    "messages": [
        {
            "role": "system",
            "content": "You are a helpful Python teacher."
        },
        {
            "role": "user",
            "content": "Explain what is a Python function with an example."
        }
    ],
    "temperature": 0.7,
    "max_tokens": 500
}

# 5. Send POST request
response = requests.post(
    url,
    headers=headers,
    json=payload,
    timeout=60
)

# 6. Check response
if response.status_code == 200:
    result = response.json()

    print("AI RESPONSE:")
    print(result["choices"][0]["message"]["content"])

else:
    print("Error:", response.status_code)
    print(response.text)
