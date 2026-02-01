from google import genai
import os

def chat(api_key: str, model: str, messages: list) -> str:
    """Send messages to Gemini and get response."""
    return _gemini_chat(api_key, model, messages)

def _gemini_chat(api_key: str, model: str, messages: list) -> str:
    """Use Google Gemini API."""
    client = genai.Client(api_key=api_key)
    
    # Convert messages to single prompt
    parts = []
    for m in messages:
        role = m.get("role", "user").upper()
        content = m.get("content", "")
        parts.append(f"[{role}]\n{content}")
    
    prompt = "\n\n".join(parts)
    
    resp = client.models.generate_content(
        model=model,
        contents=prompt,
    )
    
    return resp.text
