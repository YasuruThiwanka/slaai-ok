# AI Career Pathway & Intern Management System

This is a prototype web application for a university competition, designed to help students find career paths and internships.

## Project Structure

- `frontend/`: Contains the HTML, CSS, and JavaScript for the user interface.
- `backend/`: Contains the Python FastAPI server that provides the API.
- `database/`: Contains the PostgreSQL database schema.
- `ml/`: Contains placeholder scripts for the machine learning components.

## How to Run the Project

### Prerequisites

- Python 3.7+
- `pip` for installing packages

### 1. Setup the Backend

First, install the required Python packages:

```bash
pip install -r requirements.txt
```

### 2. Run the Backend Server

Navigate to the project root and run the FastAPI application:

```bash
python backend/app.py
```

The server will start on `http://127.0.0.1:8000`. You should see a message indicating that the Uvicorn server is running.

### 3. Use the Frontend

Open the following HTML files in your web browser to use the application:

- `frontend/index.html`: The main landing and login page.
- `frontend/student.html`: The student dashboard.
- `frontend/recruiter.html`: The recruiter dashboard.
- `frontend/coordinator.html`: The coordinator dashboard.

To test the main feature, open `student.html`, choose any file (e.g., a simple `.txt` file) for the CV upload, and click "Upload". The career path and internship match recommendations from the mock backend will be displayed.
