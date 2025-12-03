import requests
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    raise ValueError("ANTHROPIC_API_KEY not found in .env")

url = "https://api.anthropic.com/v1/messages"
headers = {
    "Content-Type": "application/json",
    "x-api-key": api_key,
    "anthropic-version": "2023-06-01"
}
data = {
    "messages": [
        {
            "role": "user",
            "content": "You are a test assistant. Testing. Just say hi and hello world and nothing else."
        }
    ],
    "model": "claude-3-haiku-20240307",
    "max_tokens": 1024,
    "temperature": 0
}

response = requests.post(url, headers=headers, json=data)
print(f"Status Code: {response.status_code}")
print(f"Response: {response.json()}")