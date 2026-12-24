
from ai_service import analyze_notes

sample_notes = """
We had a project meeting today.

Sarah must finish the user interface design by 30 December 2026.
I need to prepare the project presentation.
The team also discussed improving the database.
"""

try:
    result = analyze_notes(sample_notes)

    print("\nTASKMIND AI SUMMARY")
    print("-------------------")
    print(result["summary"])

    print("\nEXTRACTED TASKS")
    print("-------------------")

    for task in result["tasks"]:
        print(f"Task: {task['title']}")
        print(f"Owner: {task['owner']}")
        print(f"Due date: {task['due_date']}")
        print(f"Priority: {task['priority']}")
        print("-------------------")

except Exception as error:
    print("Something went wrong:")
    print(error)
