# Online-Course-Management-MCP
An Online Course Management System built with Python and FastAPI, integrated with Claude Desktop using MCP (Model Context Protocol) and FastMCP.
# Online Course Management MCP

An Online Course Management System developed using Python and FastAPI, integrated with Claude Desktop through Model Context Protocol (MCP).

This project explores how AI assistants can interact with external Python functions using MCP tools.

## Project Overview

The application provides course management functionalities through REST API endpoints and MCP tools.

Users can manage courses through FastAPI endpoints using Postman and interact with the same course management functions through Claude Desktop using MCP.

## Features

### Course Management
- Add new courses
- View all available courses
- Search courses using Course ID
- Update existing course fees
- Delete courses

### REST API
- GET - Retrieve course information
- POST - Add new courses
- PUT - Update course fees
- DELETE - Remove courses

### MCP Integration
- Created an MCP server using FastMCP.
- Exposed Python functions as MCP tools.
- Connected the MCP server with Claude Desktop.
- Enabled natural language interaction with course management functions.

## Technologies Used

- Python
- FastAPI
- Pydantic
- FastMCP
- Model Context Protocol (MCP)
- Claude Desktop
- Postman

## Project Structure

```text
Online-Course-Management-MCP/
│
├── course_management.py
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Padmasree96/Online-Course-Management-MCP.git
```

Navigate to the project directory:

```bash
cd Online-Course-Management-MCP
```

Install dependencies:

```bash
pip install fastapi uvicorn pydantic fastmcp
```

## Running the FastAPI Application

```bash
uvicorn course_management:app --reload
```

Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /courses | Add a course |
| GET | /courses | View all courses |
| GET | /courses/{course_id} | Search a course |
| PUT | /courses/{course_id} | Update course fee |
| DELETE | /courses/{course_id} | Delete a course |

## MCP Tools

The MCP server exposes the following course management operations:

1. Add Course
2. View All Courses
3. Search Course
4. Update Course Fee
5. Delete Course

## Claude Desktop Integration

1. Install Claude Desktop.
2. Configure the local MCP server in `claude_desktop_config.json`.
3. Provide the Python executable path and project file path.
4. Restart Claude Desktop.
5. Verify the MCP server connection and available tools.
6. Interact with the course management system using natural language.

## Example Interaction

**User:**

Add a Python Programming course with ID C101, duration 3 months and fee 5000.

**Claude:**

Course Python Programming added successfully.

## Input Validation

Pydantic models are used to validate course details, including:

- Course ID
- Course Name
- Duration
- Course Fee

Invalid inputs and duplicate course IDs are handled with appropriate error messages.

## Learning Outcomes

- Understanding REST API development using FastAPI.
- Working with Pydantic models and input validation.
- Implementing CRUD operations using Python functions and lists.
- Understanding MCP server development.
- Exposing Python functions as MCP tools.
- Integrating an MCP server with Claude Desktop.
- Understanding AI application and external tool communication.

## Note

This project currently uses an in-memory Python list for storing course information. Data is not persisted after restarting the application.

---

**Built as part of my continuous learning journey in Python, FastAPI and AI tool integration.**
