# Employee Management API

A RESTful Employee Management API built using **Python, FastAPI, SQLAlchemy, and SQLite**.

This project demonstrates backend API development, database persistence, CRUD operations, request validation, and API key-based authentication.

## Features

- Create an employee
- Retrieve all employees
- Retrieve an employee by ID
- Update employee details
- Delete an employee
- SQLite database persistence
- SQLAlchemy ORM integration
- Pydantic request and response validation
- API key authentication using `X-API-Key`
- Interactive API documentation using Swagger UI

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API framework |
| SQLAlchemy | ORM and database operations |
| SQLite | Database |
| Pydantic | Data validation and serialization |
| Uvicorn | ASGI server |
| python-dotenv | Environment variable management |

## Project Structure

```text
employee-management-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── security.py
│
├── .env                 # Local secrets - not committed
├── .gitignore
├── employees.db         # SQLite database - not committed
├── requirements.txt
└── README.md
```

## Prerequisites

Install the following before running the application:

- Python 3.10 or later
- pip
- Git

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mahender-techh/employee-management-api.git
```

### 2. Navigate to the project directory

```bash
cd employee-management-api
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root.

```env
EMPLOYEE_API_KEY=your-secret-api-key
```

Replace the placeholder with your own generated API key.

The `.env` file contains sensitive information and must not be committed to GitHub.

## Run the Application

Start the FastAPI server:

```bash
python -m uvicorn app.main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI provides interactive Swagger documentation.

Open:

```text
http://127.0.0.1:8000/docs
```

Use Swagger UI to explore and test the API endpoints.

## API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home |
| GET | `/health` | Health check |
| POST | `/employees` | Create employee |
| GET | `/employees` | Get all employees |
| GET | `/employees/{employee_id}` | Get employee by ID |
| PUT | `/employees/{employee_id}` | Update employee |
| DELETE | `/employees/{employee_id}` | Delete employee |

Employee endpoints require API key authentication.

## API Authentication

The API uses API key authentication through the HTTP request header:

```text
X-API-Key: your-secret-api-key
```

### Swagger Authorization

1. Open `/docs`.
2. Click the **Authorize** button.
3. Enter your API key.
4. Click **Authorize**.
5. Execute the protected employee endpoints.

Requests without a valid API key return:

```http
401 Unauthorized
```

## Example Employee Request

### Create Employee

**POST** `/employees`

Request body:

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "department": "IT",
  "salary": 60000
}
```

### Successful Response

```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "department": "IT",
  "salary": 60000
}
```

## Database

The application uses SQLite for data persistence.

Database file:

```text
employees.db
```

SQLAlchemy is used to interact with the database through the Employee model.

Employee records remain stored in the database after the application is stopped and restarted.

## HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | Successful request |
| 201 | Resource created, if configured |
| 401 | Missing or invalid API key |
| 404 | Employee not found |
| 422 | Request validation error |
| 500 | Internal server error |

## Security Notes

- API keys are stored in environment variables.
- `.env` is excluded from version control.
- Database files containing employee data are excluded from version control.
- Protected endpoints require the `X-API-Key` header.

**Important:** API key authentication is intended as a basic learning and internal access-control mechanism. For production applications, use HTTPS and consider proper user authentication, authorization, and secure secret management.

## Git Workflow

```bash
git add .
git commit -m "Update employee management API"
git push origin main
```

Ensure sensitive files such as `.env`, `.venv`, and `employees.db` are excluded before committing.

## Learning Objectives

This project demonstrates practical experience with:

- REST API development
- FastAPI routing and dependencies
- CRUD operations
- SQLAlchemy ORM
- SQLite database integration
- Pydantic validation
- API key authentication
- Swagger API testing
- Git and GitHub version control

## Author

**Mahender Yadav**

GitHub: [mahender-techh](https://github.com/mahender-techh)

Repository: [employee-management-api](https://github.com/mahender-techh/employee-management-api)

python -c "import secrets; print(secrets.token_urlsafe(32))"

This generates a cryptographically secure random key.

Example output (sample only):
N6V7q3QmZx8Lk2Pp9R...

