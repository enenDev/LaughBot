import requests

# Function to query the Ollama model locally
# This function sends a POST request to the Ollama API with the given prompt and model name
def query_ollama(prompt, model="phi3"):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json()["response"]
