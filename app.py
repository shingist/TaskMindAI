from ai_provider import analyze_notes
import streamlit as st

from task_manager import (
    is_task_overdue,
    get_priority_label,
    get_status_label,
    get_task_statistics
)

from database import (
    initialize_database,
    save_note,
    get_notes,
    save_task,
    get_tasks,
    update_task_status,
    update_task_details,
    delete_task,
    delete_note
)

# --------------------------------
# APPLICATION CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="TaskMind AI",
    page_icon="🤖",
    layout="wide"
)

# Make sure database tables exist
initialize_database()


# --------------------------------
# SIDEBAR NAVIGATION
# --------------------------------

st.sidebar.title("🤖 TaskMind AI")
st.sidebar.caption("Your intelligent personal organiser")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Add Notes", "Manage Tasks"],
    key="page"
)

def go_to_page(page_name):
    st.session_state["page"] = page_name


# --------------------------------
# DASHBOARD
# --------------------------------

if page == "Dashboard":

    # Dashboard styling
    st.markdown("""
        <style>
        .welcome-card {
            background: linear-gradient(120deg, #312e81, #6d28d9);
            padding: 30px;
            border-radius: 16px;
            color: white;
            margin-bottom: 20px;
        }

        .welcome-card h1 {
            color: white;
            margin-bottom: 8px;
        }

        .welcome-card p {
            color: #ede9fe;
            font-size: 16px;
            margin-bottom: 0;
        }

        .section-heading {
            font-size: 21px;
            font-weight: 700;
            margin-top: 12px;
            margin-bottom: 12px;
        }
        </style>
    """, unsafe_allow_html=True)

    # Retrieve information from the database
    notes = get_notes()
    tasks = get_tasks()

    # Calculate task statistics
    total_notes = len(notes)
    total_tasks = len(tasks)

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

    # Calculate completion percentage
    completion_rate = (
        completed / total_tasks
        if total_tasks > 0
        else 0
    )

    # Welcome section
    st.markdown("""
        <div class="welcome-card">
            <h1>Welcome to TaskMind AI 👋</h1>
            <p>
                Your intelligent productivity assistant.
                Organise your thoughts, extract action items,
                and stay on top of your responsibilities.
            </p>
        </div>
    """, unsafe_allow_html=True)

    # Dashboard metrics
    st.markdown(
        '<div class="section-heading">Your Productivity Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        with st.container(border=True):
            st.metric(
                label="📝 Total Notes",
                value=total_notes
            )

    with col2:
        with st.container(border=True):
            st.metric(
                label="📋 Total Tasks",
                value=total_tasks
            )

    with col3:
        with st.container(border=True):
            st.metric(
                label="⏳ Pending Tasks",
                value=pending
            )

    with col4:
        with st.container(border=True):
            st.metric(
                label="✅ Completed Tasks",
                value=completed
            )

    st.divider()

    # Quick actions
    st.markdown(
        '<div class="section-heading">Quick Actions</div>',
        unsafe_allow_html=True
    )

    action_col1, action_col2, action_col3 = st.columns(3)

    with action_col1:
        if st.button(
            "➕ Add New Notes",
            use_container_width=True,
            type="primary",
            on_click=go_to_page,
            args=("Add Notes",)
        ):
            pass

    with action_col2:
        if st.button(
            "📋 Manage Tasks",
            use_container_width=True,
            on_click=go_to_page,
            args=("Manage Tasks",)
        ):
            pass

    with action_col3:
        if st.button(
            "🔄 Refresh Dashboard",
            use_container_width=True
        ):
            st.rerun()

    st.divider()

    # Task progress and status overview
    st.markdown(
        '<div class="section-heading">Task Progress</div>',
        unsafe_allow_html=True
    )

    progress_col1, progress_col2 = st.columns([2, 1])

    with progress_col1:

        st.write(
            f"**Overall completion: {completion_rate * 100:.1f}%**"
        )

        st.progress(completion_rate)

        st.caption(
            f"{completed} out of {total_tasks} tasks completed."
        )

    with progress_col2:

        st.write(f"🟡 Pending: **{pending}**")
        st.write(f"🔵 In Progress: **{in_progress}**")
        st.write(f"🟢 Completed: **{completed}**")

    
    st.divider()

    # --------------------------------
    # RECENT ACTIVITY
    # --------------------------------

    st.markdown(
        '<div class="section-heading">Recent Activity</div>',
        unsafe_allow_html=True
    )

    recent_notes_col, recent_tasks_col = st.columns(2)

    # Recent notes
    with recent_notes_col:

        st.subheader("📝 Recent Notes")

        if notes:

            for note in notes[:5]:

                with st.container(border=True):

                    st.write(f"**Note #{note['id']}**")

                    note_preview = note["content"]

                    if len(note_preview) > 180:
                        note_preview = note_preview[:180] + "..."

                    st.write(note_preview)

                    st.caption(
                        f"Created: {note['created_at']}"
                    )

                    # Delete note confirmation
                    if st.session_state.get("confirm_delete_note_id") == note["id"]:

                        st.warning(
                            "Are you sure you want to permanently delete this note?"
                        )

                        confirm_col, cancel_col = st.columns(2)

                        with confirm_col:

                            if st.button(
                                "Yes, Delete",
                                key=f"confirm_delete_{note['id']}",
                                type="primary"
                            ):

                                delete_note(note["id"])

                                st.session_state.pop(
                                    "confirm_delete_note_id",
                                    None
                                )

                                st.success("Note deleted successfully!")
                                st.rerun()

                        with cancel_col:

                            if st.button(
                                "Cancel",
                                key=f"cancel_delete_{note['id']}"
                            ):

                                st.session_state.pop(
                                    "confirm_delete_note_id",
                                    None
                                )

                                st.rerun()

                    else:

                        if st.button(
                            "🗑️ Delete Note",
                            key=f"delete_note_{note['id']}"
                        ):

                            st.session_state["confirm_delete_note_id"] = note["id"]
                            st.rerun()

        else:

            st.info(
                "No notes yet. Start by adding your first set of notes."
            )

    # Recent tasks
    with recent_tasks_col:

        st.subheader("✅ Recent Tasks")

        if tasks:

            for task in tasks[:5]:

                with st.container(border=True):

                    st.write(f"**{task['title']}**")

                    st.caption(
                        f"Owner: {task['owner'] or 'Not specified'}"
                    )

                    st.write(
                        f"Priority: {task['priority']} | "
                        f"Status: {task['status']}"
                    )

                    st.caption(
                        f"Due date: {task['due_date'] or 'Not specified'}"
                    )

        else:

            st.info(
                "No tasks yet. Add notes and let TaskMind AI "
                "identify your action items."
            )



# --------------------------------
# ADD NOTES
# --------------------------------

elif page == "Add Notes":

    st.title("📝 Add Your Notes")

    st.write(
        "Enter meeting notes, study notes or project ideas. "
        "TaskMind AI will analyse them and extract action items."
    )

    # capture the user's notes
    with st.form("notes_form"):

        # Select AI provider
        selected_provider = st.selectbox(
            "Choose AI Provider",
            ["Cerebras", "Gemini", "Groq"],
            help="Select the AI provider to analyse your notes."
        )

        note_content = st.text_area(
            "Your notes",
            height=250,
            placeholder="Paste your notes here..."
        )

        analyse_clicked = st.form_submit_button(
            "🤖 Analyse Notes with AI",
            type="primary"
        )

    # Analyse notes using Gemini
    if analyse_clicked:

        # Clear previous analysis
        st.session_state.pop("pending_analysis", None)
        st.session_state.pop("pending_note_content", None)

        if note_content.strip():

            try:

                with st.spinner(
                    f"TaskMind AI is analysing your notes using {selected_provider}..."
                ):

                    result = analyze_notes(
                        note_content.strip(),
                        provider=selected_provider
                    )

                    st.session_state["pending_analysis"] = result

                    st.session_state["pending_note_content"] = (
                        note_content.strip()
                    )
                    st.session_state["pending_provider"] = selected_provider

            except Exception as error:

                st.error(f"AI analysis failed: {error}")

        else:

            st.warning("Please enter some notes first.")

    
# --------------------------------
# DISPLAY AND REVIEW AI RESULTS
# --------------------------------

if "pending_analysis" in st.session_state:

    result = st.session_state["pending_analysis"]

    original_notes = st.session_state["pending_note_content"]

    st.divider()

    st.subheader("📋 AI Analysis Results")

    st.caption(
    f"AI Provider: {st.session_state.get('pending_provider', 'Unknown')}"
)

    # Display AI-generated summary
    st.markdown("### 📝 Summary")

    edited_summary = st.text_area(
        "Review or edit the summary",
        value=result["summary"],
        height=100,
        key="edited_summary"
    )

    st.markdown("### ✅ Review Extracted Tasks")

    # Prepare editable task data once
    if "editable_tasks" not in st.session_state:

        st.session_state["editable_tasks"] = [
            {
                "title": task["title"],
                "owner": task["owner"] or "",
                "due_date": task["due_date"] or "",
                "priority": task["priority"]
            }
            for task in result["tasks"]
        ]

    editable_tasks = st.session_state["editable_tasks"]

    if editable_tasks:

        for index, task in enumerate(editable_tasks):

            with st.container(border=True):

                st.markdown(f"#### Task {index + 1}")

                task["title"] = st.text_input(
                    "Task description",
                    value=task["title"],
                    key=f"edit_title_{index}"
                )

                task["owner"] = st.text_input(
                    "Responsible person",
                    value=task["owner"],
                    placeholder="Not specified",
                    key=f"edit_owner_{index}"
                )

                task["due_date"] = st.text_input(
                    "Due date",
                    value=task["due_date"],
                    placeholder="e.g. 2027-01-15",
                    key=f"edit_date_{index}"
                )

                task["priority"] = st.selectbox(
                    "Priority",
                    ["Low", "Medium", "High"],
                    index=["Low", "Medium", "High"].index(
                        task["priority"]
                    ),
                    key=f"edit_priority_{index}"
                )

    else:

        st.info("No action items were identified in these notes.")

    st.divider()

    # Save reviewed information
    if st.button(
        "💾 Approve and Save",
        type="primary"
    ):

        # Validate task descriptions
        invalid_tasks = [
            index + 1
            for index, task in enumerate(editable_tasks)
            if not task["title"].strip()
        ]

        if invalid_tasks:

            st.error(
                f"Please provide a description for task(s): "
                f"{invalid_tasks}"
            )

        elif not edited_summary.strip():

            st.error("Please provide a summary before saving.")

        else:

            # Save the note and reviewed summary
            note_id = save_note(
                original_notes,
                edited_summary.strip()
            )

            # Save reviewed tasks
            for task in editable_tasks:

                save_task(
                    note_id=note_id,
                    title=task["title"].strip(),
                    owner=task["owner"].strip(),
                    due_date=task["due_date"].strip(),
                    priority=task["priority"]
                )

            # Clear temporary information
            st.session_state.pop("pending_analysis", None)
            st.session_state.pop("pending_note_content", None)
            st.session_state.pop("editable_tasks", None)
            st.session_state.pop("edited_summary", None)
            st.session_state.pop("pending_provider", None)

            st.success(
                "Your reviewed notes and tasks have been saved successfully!"
            )

            st.rerun()






# --------------------------------
# MANAGE TASKS
# --------------------------------

if page == "Manage Tasks":

    st.title("✅ Manage Your Tasks")

    st.write(
        "Organise your responsibilities, update tasks "
        "and monitor your deadlines."
    )

    notes = get_notes()

    # --------------------------------
    # CREATE A TASK
    # --------------------------------

    st.subheader("➕ Create a Task")

    with st.form("task_form"):

        task_title = st.text_input("Task description")
        owner = st.text_input("Task owner")

        due_date = st.text_input(
            "Due date",
            placeholder="YYYY-MM-DD"
        )

        priority = st.selectbox(
            "Priority",
            ["Low", "Medium", "High"]
        )

        note_options = [None] + [
            note["id"] for note in notes
        ]

        related_note = st.selectbox(
            "Related note",
            note_options,
            format_func=lambda x: (
                "No linked note" if x is None
                else f"Note #{x}"
            )
        )

        task_submitted = st.form_submit_button(
            "Add Task",
            type="primary"
        )

        if task_submitted:

            if not task_title.strip():

                st.warning("Please enter a task description.")

            else:

                save_task(
                    related_note,
                    task_title.strip(),
                    owner.strip(),
                    due_date.strip(),
                    priority
                )

                st.success("Task created successfully!")
                st.rerun()

    st.divider()

    # --------------------------------
    # TASK OVERVIEW
    # --------------------------------

    st.subheader("📊 Task Overview")

    tasks = get_tasks()
    statistics = get_task_statistics(tasks)

    stat1, stat2, stat3, stat4 = st.columns(4)

    stat1.metric("Total Tasks", statistics["total"])
    stat2.metric("Pending", statistics["pending"])
    stat3.metric("Completed", statistics["completed"])
    stat4.metric("Overdue", statistics["overdue"])

    st.divider()

    # --------------------------------
    # TASK FILTERS
    # --------------------------------

    st.subheader("🔍 Find Your Tasks")

    filter_col1, filter_col2 = st.columns(2)

    with filter_col1:

        status_filter = st.selectbox(
            "Filter by status",
            ["All", "Pending", "In Progress", "Completed"]
        )

    with filter_col2:

        priority_filter = st.selectbox(
            "Filter by priority",
            ["All", "High", "Medium", "Low"]
        )

    filtered_tasks = tasks

    if status_filter != "All":

        filtered_tasks = [
            task for task in filtered_tasks
            if task["status"] == status_filter
        ]

    if priority_filter != "All":

        filtered_tasks = [
            task for task in filtered_tasks
            if task["priority"] == priority_filter
        ]

    st.caption(
        f"Showing {len(filtered_tasks)} of {len(tasks)} tasks."
    )

    st.divider()

    # --------------------------------
    # DISPLAY AND MANAGE TASKS
    # --------------------------------

    st.subheader("📋 Your Task List")

    if filtered_tasks:

        for task in filtered_tasks:

            overdue = is_task_overdue(
                task["due_date"],
                task["status"]
            )

            with st.container(border=True):

                st.markdown(f"### {task['title']}")

                if overdue:
                    st.error(
                        "⚠️ OVERDUE — This task needs attention."
                    )

                info_col1, info_col2 = st.columns(2)

                with info_col1:

                    st.write(
                        f"**Owner:** "
                        f"{task['owner'] or 'Not specified'}"
                    )

                    st.write(
                        f"**Priority:** "
                        f"{get_priority_label(task['priority'])}"
                    )

                with info_col2:

                    st.write(
                        f"**Due date:** "
                        f"{task['due_date'] or 'Not specified'}"
                    )

                    st.write(
                        f"**Status:** "
                        f"{get_status_label(task['status'])}"
                    )

                # --------------------------------
                # UPDATE TASK STATUS
                # --------------------------------

                new_status = st.selectbox(
                    "Task status",
                    ["Pending", "In Progress", "Completed"],
                    index=[
                        "Pending",
                        "In Progress",
                        "Completed"
                    ].index(task["status"]),
                    key=f"status_{task['id']}"
                )

                if st.button(
                    "Update Status",
                    key=f"update_{task['id']}"
                ):

                    update_task_status(
                        task["id"],
                        new_status
                    )

                    st.success("Task status updated!")
                    st.rerun()

                # --------------------------------
                # EDIT TASK DETAILS
                # --------------------------------

                with st.expander("✏️ Edit Task Details"):

                    with st.form(
                        f"edit_form_{task['id']}"
                    ):

                        edited_title = st.text_input(
                            "Task description",
                            value=task["title"]
                        )

                        edited_owner = st.text_input(
                            "Task owner",
                            value=task["owner"] or ""
                        )

                        edited_due_date = st.text_input(
                            "Due date",
                            value=task["due_date"] or "",
                            placeholder="YYYY-MM-DD"
                        )

                        edited_priority = st.selectbox(
                            "Priority",
                            ["Low", "Medium", "High"],
                            index=[
                                "Low", "Medium", "High"
                            ].index(task["priority"])
                        )

                        save_changes = st.form_submit_button(
                            "💾 Save Changes",
                            type="primary"
                        )

                        if save_changes:

                            if not edited_title.strip():

                                st.error(
                                    "Task description cannot be empty."
                                )

                            else:

                                update_task_details(
                                    task["id"],
                                    edited_title.strip(),
                                    edited_owner.strip(),
                                    edited_due_date.strip(),
                                    edited_priority
                                )

                                st.success(
                                    "Task details updated successfully!"
                                )

                                st.rerun()

                # --------------------------------
                # DELETE TASK
                # --------------------------------

                with st.expander("🗑️ Delete Task"):

                    st.warning(
                        "Deleting a task is permanent. "
                        "This action cannot be undone."
                    )

                    with st.form(
                        f"delete_form_{task['id']}"
                    ):

                        confirm_delete = st.checkbox(
                            "I confirm that I want to delete this task."
                        )

                        delete_submitted = st.form_submit_button(
                            "Delete Task",
                            type="primary"
                        )

                        if delete_submitted:

                            if confirm_delete:

                                delete_task(task["id"])

                                st.success(
                                    "Task deleted successfully!"
                                )

                                st.rerun()

                            else:

                                st.warning(
                                    "Please confirm deletion first."
                                )

    else:

        if not tasks:

            st.info(
                "You don't have any tasks yet. "
                "Create your first task above."
            )

        else:

            st.info(
                "No tasks match your selected filters. "
                "Try changing your filters."
            )

