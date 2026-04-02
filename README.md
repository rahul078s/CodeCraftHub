# CodeCraftHub

`CodeCraftHub` is a beginner-friendly Flask project for learning the basics of REST APIs.

The idea is simple: developers can keep track of courses they want to learn, update their progress, and manage that data through HTTP requests like `GET`, `POST`, `PUT`, and `DELETE`.

This project does not use a database. Instead, it stores course data in a JSON file, which makes it easier to understand how API requests connect to real stored data.

## Project Overview

If you are learning REST APIs for the first time, this project helps you practice:

- creating API endpoints with Flask
- sending and receiving JSON data
- performing CRUD operations
- validating user input
- returning proper success and error responses
- reading from and writing to a JSON file

CRUD stands for:

- `Create`
- `Read`
- `Update`
- `Delete`

In this project, each course has:

- `id`
- `name`
- `description`
- `target_date`
- `status`
- `created_at`

Allowed `status` values are:

- `Not Started`
- `In Progress`
- `Completed`

## Features

- Flask-based REST API
- JSON file storage instead of a database
- Auto-generated course IDs
- Auto-generated `created_at` timestamp for new courses
- Input validation for required fields, date format, and status values
- Helpful JSON error responses
- Beginner-friendly project structure
- Manual testing support with copy-paste `curl.exe` commands

## Tech Stack

- Python
- Flask
- Flask-CORS
- JSON file storage

## Installation

Follow these steps one by one.

### 1. Open the project folder

In PowerShell:

```powershell
cd c:\Users\RAHUL\Desktop\codecrafthub
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, see the troubleshooting section below.

### 4. Install project dependencies

```powershell
pip install -r requirements.txt
```

### 5. Check installed packages

```powershell
pip list
```

You should see packages like `Flask` and `Flask-CORS`.

## How to Run the Application

Start the Flask app with:

```powershell
python app.py
```

You can also run:

```powershell
python main.py
```

Once the server starts, open this address in your browser or API tool:

```text
http://127.0.0.1:5000
```

Your API endpoints are available under:

```text
http://127.0.0.1:5000/api/courses
```

## How Data Is Stored

The project stores course data in:

[data/courses.json](c:/Users/RAHUL/Desktop/codecrafthub/data/courses.json)

The file uses this structure:

```json
{
  "courses": [
    {
      "id": 1,
      "name": "Python Basics",
      "description": "Learn Python fundamentals",
      "target_date": "2024-12-31",
      "status": "In Progress"
    }
  ]
}
```

This is useful for beginners because you can open the file and immediately see how the API changes your stored data.

## API Endpoints

Base URL:

```text
http://127.0.0.1:5000
```

### 1. Create a Course

Endpoint:

```text
POST /api/courses
```

Example request:

```powershell
curl.exe -X POST http://127.0.0.1:5000/api/courses `
  -H "Content-Type: application/json" `
  -d "{\"name\":\"REST API with Flask\",\"description\":\"Learn how to build CRUD APIs using Flask\",\"target_date\":\"2026-05-15\",\"status\":\"Not Started\"}"
```

Example successful response:

```json
{
  "id": 3,
  "name": "REST API with Flask",
  "description": "Learn how to build CRUD APIs using Flask",
  "target_date": "2026-05-15",
  "status": "Not Started",
  "created_at": "2026-04-03T10:30:00Z"
}
```

### 2. Get All Courses

Endpoint:

```text
GET /api/courses
```

Example request:

```powershell
curl.exe http://127.0.0.1:5000/api/courses
```

Example successful response:

```json
[
  {
    "id": 1,
    "name": "Python Basics",
    "description": "Learn Python fundamentals",
    "target_date": "2024-12-31",
    "status": "In Progress"
  },
  {
    "id": 2,
    "name": "Web Development with Flask",
    "description": "Build web applications using Flask",
    "target_date": "2025-01-31",
    "status": "Not Started"
  }
]
```

### 3. Get One Course

Endpoint:

```text
GET /api/courses/<id>
```

Example request:

```powershell
curl.exe http://127.0.0.1:5000/api/courses/1
```

Example successful response:

```json
{
  "id": 1,
  "name": "Python Basics",
  "description": "Learn Python fundamentals",
  "target_date": "2024-12-31",
  "status": "In Progress"
}
```

### 4. Update a Course

Endpoint:

```text
PUT /api/courses/<id>
```

Example request:

```powershell
curl.exe -X PUT http://127.0.0.1:5000/api/courses/1 `
  -H "Content-Type: application/json" `
  -d "{\"name\":\"Python Basics Updated\",\"description\":\"Learn Python and practice projects\",\"target_date\":\"2026-05-25\",\"status\":\"Completed\"}"
```

Example successful response:

```json
{
  "id": 1,
  "name": "Python Basics Updated",
  "description": "Learn Python and practice projects",
  "target_date": "2026-05-25",
  "status": "Completed"
}
```

### 5. Delete a Course

Endpoint:

```text
DELETE /api/courses/<id>
```

Example request:

```powershell
curl.exe -X DELETE http://127.0.0.1:5000/api/courses/1
```

Example successful response:

```json
{
  "message": "Course with id 1 deleted successfully."
}
```

## Common API Errors

Your API already handles common beginner mistakes and returns JSON errors.

### Missing field

```json
{
  "error": "Missing required field: 'target_date'"
}
```

### Invalid status

```json
{
  "error": "Invalid status value. Must be one of: 'Not Started', 'In Progress', 'Completed'."
}
```

### Invalid date format

```json
{
  "error": "Field 'target_date' must use YYYY-MM-DD format."
}
```

### Course not found

```json
{
  "error": "Course with id 999 not found."
}
```

## Testing Instructions

You already have a dedicated test guide here:

[TESTING.md](c:/Users/RAHUL/Desktop/codecrafthub/TESTING.md)

That file includes:

- copy-paste `curl.exe` commands
- success test cases for every endpoint
- error test cases
- example payloads
- expected responses

Recommended beginner test order:

1. Start the app with `python app.py`
2. Run `GET /api/courses`
3. Run `POST /api/courses`
4. Run `GET /api/courses/<id>`
5. Run `PUT /api/courses/<id>`
6. Run `DELETE /api/courses/<id>`
7. Try the error test cases

## Troubleshooting

### 1. `ModuleNotFoundError: No module named 'flask'`

Cause:

Your dependencies are not installed in the active Python environment.

Fix:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. PowerShell blocks virtual environment activation

Cause:

PowerShell execution policy may block scripts.

Fix:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. `curl` behaves strangely in PowerShell

Cause:

PowerShell sometimes treats `curl` as an alias instead of the real curl program.

Fix:

Use `curl.exe` in all commands:

```powershell
curl.exe http://127.0.0.1:5000/api/courses
```

### 4. `404 Not Found`

Cause:

The route is wrong, or the course ID does not exist.

Fix:

- check the URL carefully
- make sure the app is running
- confirm the course ID exists in [data/courses.json](c:/Users/RAHUL/Desktop/codecrafthub/data/courses.json)

### 5. `400 Bad Request`

Cause:

Your JSON body is missing fields or contains invalid values.

Fix:

Make sure your request includes:

- `name`
- `description`
- `target_date` in `YYYY-MM-DD`
- `status` as `Not Started`, `In Progress`, or `Completed`

### 6. `courses.json` is not updating

Cause:

The request may have failed validation, or the server may not be using the file you expect.

Fix:

- check the terminal for errors
- verify that [app.py](c:/Users/RAHUL/Desktop/codecrafthub/app.py) points to [data/courses.json](c:/Users/RAHUL/Desktop/codecrafthub/data/courses.json)
- make sure the request returned a success status like `200` or `201`

## Project Structure

```text
codecrafthub/
|-- app.py
|-- main.py
|-- requirements.txt
|-- README.md
|-- TESTING.md
|-- data/
|   |-- courses.json
|-- .venv/
```

What each file does:

- [app.py](c:/Users/RAHUL/Desktop/codecrafthub/app.py): main Flask API code and route logic
- [main.py](c:/Users/RAHUL/Desktop/codecrafthub/main.py): small entry file that starts the same app
- [requirements.txt](c:/Users/RAHUL/Desktop/codecrafthub/requirements.txt): Python packages needed for the project
- [README.md](c:/Users/RAHUL/Desktop/codecrafthub/README.md): project guide and setup instructions
- [TESTING.md](c:/Users/RAHUL/Desktop/codecrafthub/TESTING.md): manual API test cases
- [data/courses.json](c:/Users/RAHUL/Desktop/codecrafthub/data/courses.json): stored course data

## Learning Goals

This project is small on purpose.

It is a good practice project for understanding:

- how requests reach Flask routes
- how JSON data is validated
- how an API returns different HTTP status codes
- how CRUD operations work in a real project
- how file-based storage can be used before learning databases

## Next Ideas

After you feel comfortable with this version, you could try:

- adding `PATCH` support
- sorting courses by target date
- filtering courses by status
- adding a frontend with HTML, CSS, and JavaScript
- moving from JSON storage to SQLite later
