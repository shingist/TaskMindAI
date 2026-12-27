
import os
import json

from dotenv import load_dotenv
from cerebras.cloud.sdk import Cerebras


# Load environment variables from .env
load_dotenv()


# Define the structure Cerebras must return
TASKMIND_SCHEMA = {
    "type": "object",
    "properties": {
        "summary": {
            "type": "string",
            "description": "A short summary of the notes."
        },
        "tasks": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string"
                    },
                    "owner": {
                        "anyOf": [
                            {"type": "string"},
                            {"type": "null"}
                        ]
                    },
                    "due_date": {
                        "anyOf": [
                            {"type": "string"},
                            {"type": "null"}
                        ]
                    },
                    "priority": {
                        "type": "string",
                        "enum": ["Low", "Medium", "High"]
                    }
                },
                "required": [
                    "title",
                    "owner",
                    "due_date",
                    "priority"
                ],
                "additionalProperties": False
            }
        }
    },
    "required": ["summary", "tasks"],
    "additionalProperties": False
}


def analyze_notes(note_content):

    # Get Cerebras API key
    api_key = os.getenv("CEREBRAS_API_KEY")

    if not api_key:
        raise ValueError(
            "Cerebras API key not found. Check your .env file."
        )

    if not note_content or not note_content.strip():
        raise ValueError("Please enter some notes.")

    # Initialize Cerebras client
    client = Cerebras(api_key=api_key)

    # Instructions for the AI
    prompt = """
You are TaskMindAI, an intelligent meeting notes assistant.

Your job is to analyse the user's notes and produce:

1. A short, clear summary.
2. A list of genuine action items.

IMPORTANT RULES:

- Only extract tasks that are explicitly mentioned or clearly requested.
- Do not invent tasks.
- Do not invent task owners.
- Do not invent deadlines.
- If an owner is not specified, return null.
- If a due date is not specified, return null.
- Priority must be Low, Medium, or High.
- Use Medium as the default priority when no priority is indicated.
- Keep task titles short and action-oriented.
- If there are no action items, return an empty tasks array.
- Follow the required JSON structure exactly.

USER NOTES:
""" + note_content

    # Send request to Cerebras
    completion = client.chat.completions.create(
        model="qwen-3.8-27b",
        messages=[
            {
                "role": "system",
                "content": "You are a professional meeting notes and task extraction assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "taskmind_schema",
                "strict": True,
                "schema": TASKMIND_SCHEMA
            }
        }
    )

    # Extract AI response
    response_text = completion.choices[0].message.content

    if not response_text:
        raise ValueError("Cerebras returned an empty response.")

    # Convert JSON response into Python dictionary
    result = json.loads(response_text)

    return result
