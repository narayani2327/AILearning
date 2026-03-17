import requests

# API URL (Ollama runs locally)
url = "http://localhost:11434/api/generate"

# Your prompt (you can change this)
prompt_text = "Explain Python in simple words"

# Data to send to Ollama
data = {
    "model": "llama3",   # Model name
    "prompt": prompt_text,
    "stream": False
}

# Send request
response = requests.post(url, json=data)

# Print output
result = response.json()
print("Response from Ollama:\n")
print(result["response"])