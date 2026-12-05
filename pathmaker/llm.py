from google import genai
from google.genai import types

from pathmaker import config

client = genai.Client(api_key=config.API_KEY)


def ask(text, system=None, schema=None):
    """One-shot question. With a schema, returns a validated Pydantic object."""
    request_configuration = types.GenerateContentConfig(system_instruction=system)
    if schema:
        request_configuration.response_mime_type = "application/json"
        request_configuration.response_schema = schema
    response = client.models.generate_content(model=config.MODEL, contents=text, config=request_configuration)
    return response.parsed if schema else response.text


def start_chat(system, tools, messages=None):
    """Multi-turn conversation. Old messages (if any) become the chat's memory."""
    history = [types.Content(role=message["role"], parts=[types.Part(text=message["text"])]) for message in messages or []]
    return client.chats.create(model=config.MODEL, config=types.GenerateContentConfig(system_instruction=system, tools=tools), history=history)