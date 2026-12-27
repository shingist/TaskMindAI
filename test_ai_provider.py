
from ai_provider import analyze_notes

sample_notes = """
Meeting Notes:

Lindelani must complete the project documentation by 30 December 2026.

Sarah will review the application design.

The team must prepare a presentation for the next meeting.
"""

providers = ["Gemini", "Groq", "Cerebras"]

for provider in providers:

    print("\nTesting:", provider)
    print("-" * 40)

    try:
        result = analyze_notes(
            sample_notes,
            provider=provider
        )

        print("Provider:", provider)
        print("Summary:", result["summary"])
        print("Tasks extracted:", len(result["tasks"]))
        print("Status: SUCCESS")

    except Exception as error:
        print("Status: FAILED")
        print("Error:", error)
