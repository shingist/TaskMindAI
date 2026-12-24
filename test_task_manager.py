
from task_manager import (
    is_task_overdue,
    get_priority_label,
    get_status_label,
    get_task_statistics
)


# --------------------------------
# TEST 1: OVERDUE DETECTION
# --------------------------------

print("\nTEST 1: Overdue Detection")

print(
    "Overdue task:",
    is_task_overdue("2020-01-01", "Pending")
)

print(
    "Completed task:",
    is_task_overdue("2020-01-01", "Completed")
)

print(
    "Task without due date:",
    is_task_overdue("", "Pending")
)


# --------------------------------
# TEST 2: PRIORITY LABELS
# --------------------------------

print("\nTEST 2: Priority Labels")

print(get_priority_label("High"))
print(get_priority_label("Medium"))
print(get_priority_label("Low"))


# --------------------------------
# TEST 3: STATUS LABELS
# --------------------------------

print("\nTEST 3: Status Labels")

print(get_status_label("Pending"))
print(get_status_label("In Progress"))
print(get_status_label("Completed"))


# --------------------------------
# TEST 4: TASK STATISTICS
# --------------------------------

print("\nTEST 4: Task Statistics")

sample_tasks = [
    {
        "status": "Pending",
        "priority": "High",
        "due_date": "2020-01-01"
    },
    {
        "status": "Completed",
        "priority": "Medium",
        "due_date": "2020-01-01"
    },
    {
        "status": "In Progress",
        "priority": "Low",
        "due_date": "2099-12-31"
    },
    {
        "status": "Pending",
        "priority": "Medium",
        "due_date": ""
    }
]

statistics = get_task_statistics(sample_tasks)

for key, value in statistics.items():
    print(f"{key}: {value}")
