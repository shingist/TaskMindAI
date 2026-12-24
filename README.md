# TaskMind AI – Intelligent Task Management Assistant

## Overview

TaskMind AI is an AI-powered task management application built with Python and Streamlit. It helps users transform unstructured meeting notes, discussions, and project updates into organised, actionable tasks.

The application uses Google Gemini AI to analyse notes, generate summaries, and extract action items. Users can review and edit the AI-generated results before saving them to a local SQLite database.

TaskMind AI also provides a dashboard for monitoring tasks, tracking progress, managing priorities, and identifying overdue activities.

## Key Features

### 1. AI-Powered Note Analysis
- Analyse unstructured notes using Google Gemini AI.
- Generate concise summaries.
- Extract actionable tasks from notes.
- Identify responsible people and due dates when explicitly provided.
- Assign task priorities.
- Review and edit extracted information before saving.

### 2. Task Management
- Create tasks manually.
- View saved tasks.
- Edit task descriptions, owners, due dates, and priorities.
- Delete tasks with confirmation.
- Update task statuses:
  - Pending
  - In Progress
  - Completed

### 3. Task Tracking
- Monitor total tasks.
- Track pending and completed tasks.
- Identify overdue tasks.
- Filter tasks by status and priority.
- View task completion statistics.

### 4. Dashboard
- View an overview of task progress.
- Monitor important task statistics.
- Access recently saved notes and tasks.
- Navigate quickly to the main application features.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | User interface |
| Google Gemini AI | Note analysis and task extraction |
| Google Gen AI SDK | Communication with Gemini |
| SQLite | Local database storage |
| python-dotenv | Environment variable management |

## Project Structure

```text
TaskMindAI/
│
├── app.py
├── ai_service.py
├── database.py
├── task_manager.py
│
├── test_ai.py
├── test_task_manager.py
│
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
│
├── samples/
│   ├── sample_notes_1.txt
│   ├── sample_notes_2.txt
│   └── sample_notes_3.txt
│
└── .venv/
```

The SQLite database is created locally when the application runs. It is not included in the Git repository.

## Installation and Setup

Follow these instructions to run TaskMind AI locally.

### Prerequisites

- Python installed on your computer.
- Git installed (optional, for cloning the repository).
- A Google Gemini API key.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project directory:

```bash
cd TaskMindAI
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure the Gemini API Key

Create a copy of the example environment file:

```powershell
Copy-Item .env.example .env
```

Open `.env` and add your Gemini API key:

```env
GEMINI_API_KEY=your_actual_api_key
```

**Important:** Never upload your actual API key or `.env` file to GitHub.

### Step 5: Run the Application

```bash
streamlit run app.py
```

Streamlit will start the application and provide a local URL in your terminal.

Open that URL in your browser to use TaskMind AI.

## Database Design

TaskMind AI uses SQLite to store information locally.

The database contains two main tables:

**Notes**
- ID
- Original note content
- AI-generated summary
- Creation date

**Tasks**
- ID
- Associated note ID
- Task description
- Responsible person
- Due date
- Priority
- Status
- Creation date

A task can be linked to its original note, allowing users to trace tasks back to the information from which they were extracted.

## How AI Is Used

Google Gemini AI is used to analyse user-provided notes and convert relevant information into structured data.

The AI is instructed to:
- Produce a concise summary.
- Identify genuine action items.
- Extract responsible people and deadlines when available.
- Avoid inventing missing owners or deadlines.
- Assign an appropriate priority.
- Return structured results that the application can display and process.

AI-generated results are not automatically saved. Users can review and edit the extracted information before approving it.

## Testing and Validation

Testing is performed to verify that the application behaves as expected.

The project includes:
- AI integration testing.
- Task management logic testing.
- Overdue task detection testing.
- Priority and status label testing.
- Task statistics testing.
- Manual application workflow testing.

### Sample Note Testing

Three sample note files are included in the `samples` directory.

They are designed to test:
1. Clear tasks with explicitly assigned owners and deadlines.
2. Tasks with missing owners and deadlines.
3. Different priorities and discussions involving completed tasks.

**Current testing progress:** The first sample has been analysed successfully. All three extracted tasks were checked and correctly identified, including their descriptions, responsible people, due dates, and priorities. The remaining two sample tests are still pending.

## Responsible Use of AI

During development, AI was used as an integration component to support note analysis and task extraction.

The application includes a human review step before AI-generated tasks are saved. This helps users identify and correct inaccurate or incomplete results.

One challenge encountered during development was a temporary Gemini API `503 UNAVAILABLE` response. This indicated that the AI service was temporarily unavailable. The application workflow was tested separately where possible, and retrying the AI request was used as the practical response rather than treating the error as a problem with the user's notes.

## Future Improvements

Potential improvements include:

- Deploying the application online.
- Adding user authentication and individual accounts.
- Introducing task reminders and notifications.
- Supporting task export to CSV or Excel.
- Adding more advanced task analytics.
- Improving error handling and AI service reliability.
- Supporting additional AI providers.

## Developer

**Project:** TaskMind AI  
**Purpose:** AI-powered note organisation and task management  
**Developed using:** Python, Streamlit, SQLite, and Google Gemini AI.

This project was developed as a practical demonstration of Python development, database integration, AI-assisted application development, problem-solving, and software testing.