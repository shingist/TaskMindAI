
from datetime import date, datetime


# --------------------------------
# TASK DATE MANAGEMENT
# --------------------------------

def is_task_overdue(due_date, status):
    """
    Checks whether a task is overdue.

    A task is overdue when:
    - It has a due date.
    - Its due date is before today.
    - Its status is not Completed.
    """

    if not due_date or status == "Completed":
        return False

    try:
        task_date = date.fromisoformat(due_date)
        return task_date < date.today()

    except ValueError:
        return False


# --------------------------------
# TASK PRIORITY MANAGEMENT
# --------------------------------

def get_priority_label(priority):

    priority_labels = {
        "High": "🔴 High Priority",
        "Medium": "🟡 Medium Priority",
        "Low": "🟢 Low Priority"
    }

    return priority_labels.get(
        priority,
        "⚪ Unspecified Priority"
    )


# --------------------------------
# TASK STATUS MANAGEMENT
# --------------------------------

def get_status_label(status):

    status_labels = {
        "Pending": "⏳ Pending",
        "In Progress": "🔵 In Progress",
        "Completed": "✅ Completed"
    }

    return status_labels.get(
        status,
        "⚪ Unknown Status"
    )


# --------------------------------
# TASK SUMMARY
# --------------------------------

def get_task_statistics(tasks):

    today = date.today()

    total = len(tasks)

    completed = sum(
        1 for task in tasks
        if task["status"] == "Completed"
    )

    pending = sum(
        1 for task in tasks
        if task["status"] == "Pending"
    )

    in_progress = sum(
        1 for task in tasks
        if task["status"] == "In Progress"
    )

    overdue = sum(
        1 for task in tasks
        if is_task_overdue(
            task["due_date"],
            task["status"]
        )
    )

    return {
        "total": total,
        "completed": completed,
        "pending": pending,
        "in_progress": in_progress,
        "overdue": overdue,
        "completion_rate": (
            completed / total if total > 0 else 0
        )
    }
