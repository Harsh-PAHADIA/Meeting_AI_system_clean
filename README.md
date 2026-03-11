# AI Meeting Intelligence System

The AI Meeting Intelligence System is a specialized backend application designed to process meeting audio and transcripts. It leverages advanced Large Language Models (LLMs) via the GitHub Models API to automatically generate meeting summaries and extract actionable tasks. The system also includes local transcription capabilities using OpenAI's Whisper model.

## Features

### Automated Transcription
- Converts meeting audio files into text format.
- Utilizes the Whisper model for high-accuracy local speech-to-text processing.

### Intelligent Analysis
- Generates concise meeting summaries including the main topic and key points.
- Automatically identifies and extracts action items and tasks.
- Assigns tasks to responsible individuals mentioned in the transcript.

### Direct Text Analysis
- Provides a dedicated endpoint for analyzing existing transcripts without requiring audio upload.
- Supports rapid processing for text-based meeting logs.

### Database Integration
- Stores meeting metadata, transcripts, and extracted tasks in a SQLite database for easy retrieval and persistence.

## Technology Stack

- **Core Framework**: FastAPI
- **AI Models**: GitHub Models (GPT-4o), OpenAI Whisper
- **API Integration**: Azure AI Inference SDK
- **Database**: SQLAlchemy, SQLite
- **Configuration Management**: Pydantic Settings
- **Task Management**: Python BackgroundTasks

## Project Structure

```
meeting_ai_system/
├── backend/
│   ├── api/
│   │   └── meeting_routes.py    # API endpoint definitions
│   ├── database/
│   │   └── db.py               # Database connection and session management
│   ├── models/
│   │   └── meeting_model.py    # SQLAlchemy models and Pydantic schemas
│   ├── services/
│   │   ├── summary_service.py  # LLM logic for summary generation
│   │   ├── task_extractor.py   # LLM logic for task extraction
│   │   └── whisper_service.py  # Local transcription service
│   ├── utils/
│   │   └── file_handler.py     # File upload and management utilities
│   ├── main.py                 # Application entry point
│   ├── .env                    # Environment variables (GitHub Token, etc.)
│   └── test_github_ai.py       # Integration testing script
├── .venv/                      # Python virtual environment
├── requirements.txt            # Project dependencies
└── README.md                   # Project documentation
```

## Setup and Installation

### Prerequisites
- Python 3.12 or higher.
- A valid GitHub Personal Access Token (PAT) with access to GitHub Models.

### Installation Steps

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd meeting_ai_system
   ```

2. **Create a virtual environment**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   Create a `.env` file in the root directory (or in the `backend/` directory if running from there) with the following content:
   ```env
   GITHUB_TOKEN=your_github_pat_here
   GITHUB_ENDPOINT=https://models.github.ai/inference
   GITHUB_MODEL=gpt-4o
   ```

## Running the Application

To start the FastAPI server:
```bash
source .venv/bin/activate
python3 backend/main.py
```
The server will be available at `http://0.0.0.0:8000`.

## API Endpoints

### Direct Analysis

- **Endpoint**: `POST /analyze-meeting`
- **Description**: Analyzes a provided transcript text directly.
- **Request Body**:
  ```json
  {
    "transcript": "Meeting content here..."
  }
  ```
- **Response**:
  ```json
  {
    "topic": "Main Topic",
    "key_points": ["Point 1", "Point 2"],
    "tasks": [
      {
        "task": "Description",
        "assigned_to": "Person"
      }
    ]
  }
  ```

### Audio Upload

- **Endpoint**: `POST /upload_meeting`
- **Description**: Uploads an audio file for transcription and analysis.
- **Form Data**: `file` (UploadFile)
- **Response**: Returns a `meeting_id` and status. Processing happens in the background.

### Retrieval

- **GET /meeting/{id}/summary**: Retrieves the summary for a specific meeting.
- **GET /meeting/{id}/tasks**: Retrieves the list of tasks for a specific meeting.
- **GET /meeting/{id}/transcript**: Retrieves the transcript for a specific meeting.

## Documentation
Interactive API documentation is available at `http://0.0.0.0:8000/docs` once the server is running.
# meeting_ai_system
# meeting_ai_system
