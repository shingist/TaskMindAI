
from cerebras_service import analyze_notes
import json

sample_notes = """
Meeting Notes - Project Planning

Lindelani must complete the project documentation by 30 December 2026.

Sarah will review the application design.

The team needs to prepare a presentation for the next meeting.

The presentation is urgent.
"""

try:
    result = analyze_notes(sample_notes)

    print("\nTASKMIND AI - CEREBRAS RESULTS")
    print("=" * 40)

    print(json.dumps(result, indent=4))

except Exception as error:
    print("Cerebras test failed:", error)
