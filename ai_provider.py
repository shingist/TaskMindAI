
from ai_service import analyze_notes as analyze_with_gemini
from groq_service import analyze_notes as analyze_with_groq
from cerebras_service import analyze_notes as analyze_with_cerebras


def analyze_notes(note_content, provider="Gemini"):

    if not note_content or not note_content.strip():
        raise ValueError("Please enter some notes.")

    provider = provider.strip().lower()

    if provider == "gemini":
        return analyze_with_gemini(note_content)

    elif provider == "groq":
        return analyze_with_groq(note_content)

    elif provider == "cerebras":
        return analyze_with_cerebras(note_content)

    else:
        raise ValueError(f"Unsupported AI provider: {provider}")
