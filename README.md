# 🤖 TaskMind AI – Intelligent Task Management Assistant

## Overview

TaskMind AI is an AI-powered note organisation and task management application developed using Python, Streamlit and SQLite.

It helps users transform unstructured meeting notes, discussions and project updates into organised, actionable tasks.

The application integrates three AI providers — **Google Gemini, Groq and Cerebras** — to analyse notes, generate summaries and extract action items.

Users can review and edit AI-generated results before approving and saving them to the database.

## Key Features

### 1. AI-Powered Note Analysis
- Analyse notes using Gemini, Groq or Cerebras.
- Generate concise summaries.
- Automatically extract actionable tasks.
- Identify responsible people and due dates when explicitly provided.
- Assign task priorities (Low, Medium or High).
- Review and edit AI-generated results before saving.

### 2. Note Management
- Save analysed notes and summaries.
- View recently saved notes.
- Delete notes with confirmation.
- Preserve associated tasks when deleting their original notes.

### 3. Task Management
- Create tasks manually.
- View and manage saved tasks.
- Edit task descriptions, owners, due dates and priorities.
- Delete tasks with confirmation.
- Update task statuses:
  - Pending
  - In Progress
  - Completed

### 4. Task Tracking
- Monitor total tasks.
- Track pending and completed tasks.
- Identify overdue activities.
- Filter tasks by status and priority.
- View task completion statistics.

### 5. Productivity Dashboard
- View an overview of productivity.
- Monitor important task statistics.
- Track overall task progress.
- Access recent notes and tasks.
- Navigate quickly between application features.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Interactive user interface |
| SQLite | Local database storage |
| Google Gemini | AI-powered note analysis |
| Groq | AI-powered note analysis |
| Cerebras | AI-powered note analysis |
| Google Gen AI SDK | Gemini integration |
| Groq SDK | Groq integration |
| Cerebras Cloud SDK | Cerebras integration |
| python-dotenv | Environment variable management |
| Git and GitHub | Version control and source code hosting |
| Visual Studio Code | Development environment |

## Project Structure

```text
TaskMindAI/
│
├── app.py
├── ai_provider.py
├── ai_service.py
├── groq_service.py
├── cerebras_service.py
│
├── database.py
├── task_manager.py
│
├── test_ai.py
├── test_ai_provider.py
├── test_groq.py
├── test_cerebras.py
├── test_task_manager.py
│
├── requirements.txt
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

*Note: The structure represents the main project files. Local environment files and the SQLite database are not intended to be committed to GitHub.*

## Installation and Setup

### Prerequisites

- Python installed.
- Git installed (optional, for cloning).
- API keys for the AI providers you intend to use.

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

Activate it using Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API Keys

Create your environment file:

```powershell
Copy-Item .env.example .env
```

Open `.env` and add the API keys for the providers you want to use:

```env
GEMINI_API_KEY=your_gemini_api_key
GROQ_API_KEY=your_groq_api_key
CEREBRAS_API_KEY=your_cerebras_api_key
```

You only need to configure the providers you intend to use.

**Security:** Never upload your actual `.env` file or API keys to GitHub.

### Step 5: Run the Application

```bash
streamlit run app.py
```

Streamlit will provide a local URL in your terminal. Open it in your browser to access TaskMind AI.

## Database Design

TaskMind AI uses SQLite for local data storage.

The application contains two main tables:

### Notes
- ID
- Original note content
- AI-generated summary
- Creation date

### Tasks
- ID
- Associated note ID
- Task description
- Responsible person
- Due date
- Priority
- Status
- Creation date

Tasks can be linked to their original notes. When a note is deleted, its associated tasks are preserved but disconnected from that note.

The database is created locally when the application runs.

## AI Integration

TaskMind AI uses a multi-provider architecture through `ai_provider.py`.

Each AI provider has its own service module:

- `ai_service.py` – Google Gemini
- `groq_service.py` – Groq
- `cerebras_service.py` – Cerebras

The application instructs the selected AI provider to:

1. Generate a concise summary.
2. Identify genuine action items.
3. Extract responsible people and deadlines when available.
4. Avoid inventing missing information.
5. Assign appropriate task priorities.
6. Return structured results for the application.

AI-generated information is not automatically saved. Users must review and approve the results first.

## Testing and Validation

The project includes tests for:

- AI provider integration.
- Multi-provider response consistency.
- Task management functionality.
- Overdue task detection.
- Priority and status labels.
- Task statistics.
- Manual application workflows.

Sample notes are provided in the `samples/` directory to test different scenarios, including explicitly assigned tasks, missing deadlines and different priorities.

## Responsible Use of AI

AI-generated summaries and tasks may occasionally contain inaccuracies.

TaskMind AI includes a human review and approval process before saving extracted tasks. This allows users to correct incomplete or inaccurate information.

The application also handles temporary AI service availability issues through error handling and provider selection.

## Future Improvements

Potential enhancements include:

- Online application deployment.
- User authentication and individual accounts.
- Task reminders and notifications.
- CSV and Excel exports.
- Advanced productivity analytics.
- Improved AI service reliability.
- Additional AI provider integrations.

## Developer

**Project:** TaskMind AI  
**Purpose:** AI-powered note organisation and task management  
**Programming Language:** Python  
**Framework:** Streamlit  
**Database:** SQLite  
**AI Providers:** Google Gemini, Groq and Cerebras  

This project demonstrates practical skills in Python development, database integration, AI-assisted application development, software testing, problem-solving and multi-provider API integration.
