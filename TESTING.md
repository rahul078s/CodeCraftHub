# CodeCraftHub API Testing Guide

This file gives you simple copy-paste test cases for the `CodeCraftHub` Flask API.

## Start the App

Run the API first:

```powershell
python app.py
```

The API runs at:

```text
http://127.0.0.1:5000
```

## Important Note for PowerShell

Use `curl.exe` instead of `curl`.

That avoids PowerShell alias issues and makes the commands easier to follow.

## Current API Endpoints

- `POST /api/courses`
- `GET /api/courses`
- `GET /api/courses/<id>`
- `PUT /api/courses/<id>`
- `DELETE /api/courses/<id>`

## Example JSON Payloads

### POST Payload

```json
{
  "name": "REST API with Flask",
  "description": "Learn how to build CRUD APIs using Flask",
  "target_date": "2026-05-15",
  "status": "Not Started"
}
```

### PUT Payload

```json
{
  "name": "REST API with Flask - Updated",
  "description": "Build and test CRUD APIs with Flask",
  "target_date": "2026-05-20",
  "status": "In Progress"
}
```

## Success Test Cases

### 1. Get All Courses

```powershell
curl.exe http://127.0.0.1:5000/api/courses
```

Expected:

- Status: `200 OK`
- Response: a JSON array of courses

Example:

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

### 2. Create a New Course

```powershell
curl.exe -X POST http://127.0.0.1:5000/api/courses `
  -H "Content-Type: application/json" `
  -d "{\"name\":\"REST API with Flask\",\"description\":\"Learn how to build CRUD APIs using Flask\",\"target_date\":\"2026-05-15\",\"status\":\"Not Started\"}"
```

Expected:

- Status: `201 Created`
- Response: the newly created course

Example:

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

Note:

- If your file currently contains course IDs `1` and `2`, the new course will usually get `id: 3`.
- Save this ID because you will use it in the next tests.

### 3. Get One Course by ID

If your new course ID is `3`, run:

```powershell
curl.exe http://127.0.0.1:5000/api/courses/3
```

Expected:

- Status: `200 OK`
- Response: one course object

Example:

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

### 4. Update a Course

```powershell
curl.exe -X PUT http://127.0.0.1:5000/api/courses/3 `
  -H "Content-Type: application/json" `
  -d "{\"name\":\"REST API with Flask - Updated\",\"description\":\"Build and test CRUD APIs with Flask\",\"target_date\":\"2026-05-20\",\"status\":\"In Progress\"}"
```

Expected:

- Status: `200 OK`
- Response: the updated course object

Example:

```json
{
  "id": 3,
  "name": "REST API with Flask - Updated",
  "description": "Build and test CRUD APIs with Flask",
  "target_date": "2026-05-20",
  "status": "In Progress",
  "created_at": "2026-04-03T10:30:00Z"
}
```

### 5. Delete a Course

```powershell
curl.exe -X DELETE http://127.0.0.1:5000/api/courses/3
```

Expected:

- Status: `200 OK`
- Response:

```json
{
  "message": "Course with id 3 deleted successfully."
}
```

## Error Test Cases

### 1. Missing Required Field

This request leaves out `target_date`.

```powershell
curl.exe -X POST http://127.0.0.1:5000/api/courses `
  -H "Content-Type: application/json" `
  -d "{\"name\":\"Docker Basics\",\"description\":\"Learn containers\",\"status\":\"Not Started\"}"
```

Expected:

- Status: `400 Bad Request`
- Response:

```json
{
  "error": "Missing required field: 'target_date'"
}
```

### 2. Empty Required Field

```powershell
curl.exe -X POST http://127.0.0.1:5000/api/courses `
  -H "Content-Type: application/json" `
  -d "{\"name\":\"\",\"description\":\"Learn Docker\",\"target_date\":\"2026-06-01\",\"status\":\"Not Started\"}"
```

Expected:

- Status: `400 Bad Request`
- Response:

```json
{
  "error": "Field 'name' is required and cannot be empty."
}
```

### 3. Invalid Status Value

```powershell
curl.exe -X POST http://127.0.0.1:5000/api/courses `
  -H "Content-Type: application/json" `
  -d "{\"name\":\"Kubernetes\",\"description\":\"Learn orchestration\",\"target_date\":\"2026-06-10\",\"status\":\"Started\"}"
```

Expected:

- Status: `400 Bad Request`
- Response:

```json
{
  "error": "Invalid status value. Must be one of: 'Not Started', 'In Progress', 'Completed'."
}
```

### 4. Invalid Date Format

```powershell
curl.exe -X POST http://127.0.0.1:5000/api/courses `
  -H "Content-Type: application/json" `
  -d "{\"name\":\"FastAPI\",\"description\":\"Modern Python APIs\",\"target_date\":\"06-10-2026\",\"status\":\"Not Started\"}"
```

Expected:

- Status: `400 Bad Request`
- Response:

```json
{
  "error": "Field 'target_date' must use YYYY-MM-DD format."
}
```

### 5. Invalid JSON Body

```powershell
curl.exe -X POST http://127.0.0.1:5000/api/courses `
  -H "Content-Type: application/json" `
  -d "not-json"
```

Expected:

- Status: `400 Bad Request`
- Response:

```json
{
  "error": "Request body must be valid JSON."
}
```

### 6. Course Not Found on GET

```powershell
curl.exe http://127.0.0.1:5000/api/courses/999
```

Expected:

- Status: `404 Not Found`
- Response:

```json
{
  "error": "Course with id 999 not found."
}
```

### 7. Course Not Found on PUT

```powershell
curl.exe -X PUT http://127.0.0.1:5000/api/courses/999 `
  -H "Content-Type: application/json" `
  -d "{\"name\":\"Missing Course\",\"description\":\"This ID does not exist\",\"target_date\":\"2026-06-15\",\"status\":\"In Progress\"}"
```

Expected:

- Status: `404 Not Found`
- Response:

```json
{
  "error": "Course with id 999 not found."
}
```

### 8. Course Not Found on DELETE

```powershell
curl.exe -X DELETE http://127.0.0.1:5000/api/courses/999
```

Expected:

- Status: `404 Not Found`
- Response:

```json
{
  "error": "Course with id 999 not found."
}
```

### 9. Wrong Route

```powershell
curl.exe http://127.0.0.1:5000/api/unknown
```

Expected:

- Status: `404 Not Found`
- Response:

```json
{
  "error": "Route not found."
}
```

### 10. Wrong HTTP Method

```powershell
curl.exe -X PATCH http://127.0.0.1:5000/api/courses/1
```

Expected:

- Status: `405 Method Not Allowed`
- Response:

```json
{
  "error": "Method not allowed for this endpoint."
}
```

## Recommended Test Order

Follow this order if you are testing manually for the first time:

1. `GET /api/courses`
2. `POST /api/courses`
3. `GET /api/courses/3`
4. `PUT /api/courses/3`
5. `DELETE /api/courses/3`
6. Run the error test cases

## Beginner Tip

Some older records in `data/courses.json` may not have `created_at` if they were added manually instead of through the API.

That is normal for your current project setup.
