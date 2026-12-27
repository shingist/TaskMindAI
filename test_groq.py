
from groq_service import analyze_notes

sample_notes = """
Team meeting notes:

Lindelani must prepare the project report by 30 December 2026.
Sarah will review the user interface next week.
The team discussed improving the dashboard.
John must fix the login issue urgently.
"""

try:
    result = analyze_notes(sample_notes)

    print("\nTASKMIND AI - GROQ TEST")
    print("========================")

    print("\nSUMMARY:")
    print(result["summary"])

    print("\nEXTRACTED TASKS:")

    for index, task in enumerate(result["tasks"], start=1):
        print(f"\nTask {index}")
        print("Title:", task["title"])
        print("Owner:", task["owner"])
        print("Due date:", task["due_date"])
        print("Priority:", task["priority"])

except Exception as error:
    print("AI analysis failed:", error)
