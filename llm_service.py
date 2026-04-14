import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = ""

def recommend_movies(mood, genre, preference):

    prompt = f"""
You are a movie recommendation AI.

User Preferences:
Mood: {mood}
Genre: {genre}
Preference: {preference}

Suggest:
- 5 movies
- Short description of each
- Why it matches the user

Keep it simple and engaging.
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    if "choices" in result:
        return result["choices"][0]["message"]["content"]
    else:
        return f"Error: {result}"