# Employee Management API – Complete Step-by-Step Development Guide

Build a complete RESTful Employee Management API from scratch using Python, FastAPI, SQLAlchemy, and SQLite.

This tutorial explains every step, from creating a GitHub repository and setting up Python to implementing CRUD operations, database integration, API key authentication, and testing through Swagger UI.

A beginner should be able to recreate this application by following the instructions in sequence.

---

# Table of Contents

1. Project Overview
2. Application Architecture
3. Technology Stack
4. Prerequisites
5. Create GitHub Repository
6. Create Local Project
7. Create Python Virtual Environment
8. Install Dependencies
9. Create Project Folder Structure
10. Configure .gitignore
11. Create Database Connection
12. Create Employee Database Model
13. Create Pydantic Schemas
14. Create CRUD API Endpoints
15. Generate API Security Key
16. Create API Key Authentication
17. Protect Employee Endpoints
18. Run the Application
19. Test APIs Using Swagger
20. Verify Database Persistence
21. Push Project to GitHub
22. Troubleshooting

---

# 1. Project Overview

The Employee Management API allows users to manage employee information through REST API endpoints.

The application supports:

- Creating employees
- Retrieving all employees
- Retrieving an employee by ID
- Updating employee information
- Deleting employees
- Storing employee data in SQLite
- Validating API requests using Pydantic
- Securing employee endpoints using API key authentication

# 2. Application Architecture

The application follows a simple three-layer architecture.

```text
             API CLIENT
          Swagger / Postman
                  |
                  |
                  v
          FASTAPI APPLICATION
               main.py
                  |
          +-------+-------+
          |               |
          v               v
       schemas.py      security.py
          |               |
          |               |
          +-------+-------+
                  |
                  v
             DATABASE
             database.py
                  |
                  v
              models.py
                  |
                  v
             SQLite DB
            employees.db
```

### Request Flow

1. Client sends an HTTP request.
2. FastAPI receives the request.
3. API key authentication validates protected requests.
4. Pydantic validates incoming request data.
5. SQLAlchemy interacts with SQLite.
6. FastAPI returns a JSON response.

# 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API framework |
| Uvicorn | ASGI web server |
| SQLAlchemy | Object Relational Mapping |
| SQLite | Relational database |
| Pydantic | Request validation |
| python-dotenv | Environment configuration |
| Git | Version control |
| GitHub | Source code repository |

# 4. Prerequisites

Install the following software:

1. Python 3.10 or later
2. Visual Studio Code
3. Git for Windows
4. Python extension for VS Code

Verify the installations.

Open PowerShell:

```powershell
python --version
git --version
```

# 5. Create GitHub Repository

1. Open https://github.com
2. Sign in to your GitHub account.
3. Click New Repository.
4. Enter repository name:

```text
employee-management-api
```

5. Choose Public or Private visibility.
6. Create the repository.

Example repository:

```text
https://github.com/mahender-techh/employee-management-api
```

Keep the repository URL available for the Git setup later.

# 6. Create Local Project

Open Visual Studio Code.

Select:

File → Open Folder

Create or select the parent folder:

```text
D:\PythonProjects\employee-management
```

Open:

Terminal → New Terminal

Create the project folder:

```powershell
mkdir employee-management-api
cd employee-management-api
```

# 7. Create Python Virtual Environment

A virtual environment keeps project dependencies separate from other Python projects.

Run:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

After activation, your terminal should show:

```text
(.venv)
```

If PowerShell blocks script execution, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the environment again.

# 8. Install Dependencies

Install the required packages:

```powershell
pip install fastapi uvicorn sqlalchemy pydantic python-dotenv
```

Create requirements.txt:

```powershell
pip freeze > requirements.txt
```

This file records the installed package versions.

# 9. Create Project Folder Structure

Create the application folder:

```powershell
mkdir app
```

Create the Python files:

```powershell
New-Item app\__init__.py -ItemType File
New-Item app\main.py -ItemType File
New-Item app\database.py -ItemType File
New-Item app\models.py -ItemType File
New-Item app\schemas.py -ItemType File
New-Item app\security.py -ItemType File
```

Create root-level files:

```powershell
New-Item .gitignore -ItemType File
New-Item README.md -ItemType File
```

The final structure will be:

```text
employee-management-api/
|
|-- .venv/
|
|-- app/
|   |-- __init__.py
|   |-- main.py
|   |-- database.py
|   |-- models.py
|   |-- schemas.py
|   |-- security.py
|
|-- .env
|-- .gitignore
|-- employees.db
|-- requirements.txt
|-- README.md
```

Note: `.env` is created manually in Step 15. `employees.db` is created automatically when the application creates its database tables.

# 10. Configure .gitignore

Open `.gitignore`.

Add:

```gitignore
# Python virtual environment
.venv/
venv/

# Python cache
__pycache__/
*.py[cod]

# Environment secrets
.env
**/.env

# Database files
*.db

# IDE configuration
.vscode/
```

Why do we need .gitignore?

It prevents Git from committing:

- Virtual environment files
- Python cache files
- API keys and environment secrets
- Local database files

# 11. Create Database Connection – database.py

Open:

```text
app/database.py
```

Add the following code:

```python
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# Get project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# SQLite database location
DATABASE_URL = f"sqlite:///{BASE_DIR / 'employees.db'}"

# Create database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Create database session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for database models
Base = declarative_base()


# Database dependency
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()
```

### Understand the code

**create_engine()**

Creates the connection between Python and SQLite.

**SessionLocal**

Creates database sessions for executing queries and transactions.

**declarative_base()**

Creates the base class used by SQLAlchemy models.

**get_db()**

Provides a database session to an API request and closes it after the request completes.

# 12. Create Employee Model – models.py

Open:

```text
app/models.py
```

Add:

```python
from sqlalchemy import Column, Integer, String, Float

from app.database import Base


class Employee(Base):

    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    email = Column(String, unique=True, index=True, nullable=False)

    department = Column(String, nullable=False)

    salary = Column(Float, nullable=False)
```

### Understand the code

The Employee class represents the employees database table.

| Field | Database Type | Description |
|---|---|---|
| id | Integer | Primary key |
| name | String | Employee name |
| email | String | Unique employee email |
| department | String | Employee department |
| salary | Float | Employee salary |

SQLAlchemy maps this Python class to the SQLite employees table.

# 13. Create Pydantic Schemas – schemas.py

Open:

```text
app/schemas.py
```

Add:

```python
from pydantic import BaseModel, ConfigDict


# Request schema for creating employees
class EmployeeCreate(BaseModel):

    name: str
    email: str
    department: str
    salary: float


# Request schema for updating employees
class EmployeeUpdate(BaseModel):

    name: str
    email: str
    department: str
    salary: float


# Response schema
class EmployeeResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    department: str
    salary: float
```

### Understand the code

**EmployeeCreate**

Defines the fields required when creating an employee.

**EmployeeUpdate**

Defines the fields required when updating an employee.

**EmployeeResponse**

Defines the data returned to API clients.

`ConfigDict(from_attributes=True)` allows Pydantic to read values directly from SQLAlchemy model objects.

# 14. Create CRUD API Endpoints – main.py

Open:

```text
app/main.py
```

Add:

```python
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app import models, schemas


# Create database tables
Base.metadata.create_all(bind=engine)


# Initialize FastAPI application
app = FastAPI(
    title="Employee Management API",
    description="A simple employee management application",
    version="1.0.0"
)


# Home endpoint
@app.get("/")
def home():

    return {
        "message": "Employee Management API is running"
    }


# Health check endpoint
@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


# Create employee
@app.post(
    "/employees",
    response_model=schemas.EmployeeResponse
)
def create_employee(
    employee: schemas.EmployeeCreate,
    db: Session = Depends(get_db)
):

    db_employee = models.Employee(**employee.model_dump())

    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)

    return db_employee


# Get all employees
@app.get(
    "/employees",
    response_model=list[schemas.EmployeeResponse]
)
def get_employees(
    db: Session = Depends(get_db)
):

    employees = db.query(models.Employee).all()

    return employees


# Get employee by ID
@app.get(
    "/employees/{employee_id}",
    response_model=schemas.EmployeeResponse
)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = (
        db.query(models.Employee)
        .filter(models.Employee.id == employee_id)
        .first()
    )

    if employee is None:

        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


# Update employee
@app.put(
    "/employees/{employee_id}",
    response_model=schemas.EmployeeResponse
)
def update_employee(
    employee_id: int,
    employee: schemas.EmployeeUpdate,
    db: Session = Depends(get_db)
):

    db_employee = (
        db.query(models.Employee)
        .filter(models.Employee.id == employee_id)
        .first()
    )

    if db_employee is None:

        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    for field, value in employee.model_dump().items():

        setattr(db_employee, field, value)

    db.commit()
    db.refresh(db_employee)

    return db_employee


# Delete employee
@app.delete("/employees/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = (
        db.query(models.Employee)
        .filter(models.Employee.id == employee_id)
        .first()
    )

    if employee is None:

        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    db.delete(employee)
    db.commit()

    return {
        "message": "Employee deleted successfully"
    }
```

### Understand CRUD operations

| Operation | HTTP Method | SQLAlchemy operation |
|---|---|---|
| Create | POST | add(), commit() |
| Read all | GET | query().all() |
| Read one | GET | filter().first() |
| Update | PUT | setattr(), commit() |
| Delete | DELETE | delete(), commit() |

At this stage, the CRUD API is implemented. We will add security in the next steps.

# 15. Generate API Security Key

We will protect employee endpoints using API key authentication.

First, make sure python-dotenv is installed:

```powershell
pip install python-dotenv
```

Generate a cryptographically secure random key:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Copy the generated key privately.

Create a file named `.env` in the project root.

Project location:

```text
employee-management-api/.env
```

Add:

```env
EMPLOYEE_API_KEY=your-generated-secret-key
```

Replace the placeholder with the key generated in the terminal.

Important:

- Never share your API key.
- Never hardcode it in Python source files.
- Never commit `.env` to GitHub.
- Do not put a shared API secret in browser-based frontend code.

# 16. Create API Key Authentication – security.py

Open:

```text
app/security.py
```

Add:

```python
import os
from pathlib import Path

from dotenv import load_dotenv

from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader


# Find project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment configuration
load_dotenv(BASE_DIR / ".env")


# Read configured API key
API_KEY = os.getenv("EMPLOYEE_API_KEY")


# Configure API key request header
api_key_scheme = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


# Validate API key
def verify_api_key(
    api_key: str | None = Security(api_key_scheme)
):

    if not API_KEY or api_key != API_KEY:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key"
        )

    return api_key
```

### Understand the security implementation

**load_dotenv()**

Loads environment variables from the `.env` file.

**os.getenv()**

Reads the configured API key.

**APIKeyHeader**

Tells FastAPI to expect the API key in the `X-API-Key` HTTP header.

**verify_api_key()**

Compares the incoming API key with the configured key.

If the key is missing or incorrect, the application returns HTTP 401 Unauthorized.

# 17. Protect Employee Endpoints

Open:

```text
app/main.py
```

Add the security imports:

```python
from app.security import verify_api_key
```

The `Depends` import is already present in the existing FastAPI import.

Update every employee endpoint decorator to include:

```python
dependencies=[Depends(verify_api_key)]
```

Example:

```python
@app.get(
    "/employees",
    response_model=list[schemas.EmployeeResponse],
    dependencies=[Depends(verify_api_key)]
)
```

Apply the same dependency to all five employee endpoints:

1. POST `/employees`
2. GET `/employees`
3. GET `/employees/{employee_id}`
4. PUT `/employees/{employee_id}`
5. DELETE `/employees/{employee_id}`

Keep the following endpoints public:

- GET `/`
- GET `/health`

Save the file.

FastAPI will reload the application automatically if Uvicorn is running with `--reload`.

# 18. Run the Application

Open the VS Code terminal.

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Start the API:

```powershell
python -m uvicorn app.main:app --reload
```

Expected server address:

```text
http://127.0.0.1:8000
```

Open the API documentation:

http://127.0.0.1:8000/docs

# 19. Test APIs Using Swagger UI

Swagger UI allows you to test REST API endpoints without creating a frontend application.

Open:

http://127.0.0.1:8000/docs

### Test 1: Home endpoint

1. Expand GET `/`.
2. Click Try it out.
3. Click Execute.

Expected response:

```json
{
  "message": "Employee Management API is running"
}
```

### Test 2: Health check

Execute GET `/health`.

Expected response:

```json
{
  "status": "healthy"
}
```

### Test 3: Create employee

1. Expand POST `/employees`.
2. Click Try it out.
3. Enter the following JSON:

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "department": "IT",
  "salary": 60000
}
```

4. Click Execute.

Expected response:

```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "department": "IT",
  "salary": 60000
}
```

### Test 4: Retrieve all employees

Execute GET `/employees`.

The response should contain the employees stored in the database.

### Test 5: Retrieve employee by ID

Execute GET `/employees/1`.

The API should return the employee with ID 1, if present.

### Test 6: Update employee

Execute PUT `/employees/1`.

Example request:

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "department": "Finance",
  "salary": 75000
}
```

The API should return the updated employee record.

### Test 7: Delete employee

Execute DELETE `/employees/1`.

Expected response:

```json
{
  "message": "Employee deleted successfully"
}
```

# 20. Test API Key Authorization

All employee endpoints are protected by API key authentication.

### Test 1: Request without API key

1. Open Swagger UI.
2. Expand GET `/employees`.
3. Click Try it out.
4. Execute without authorizing.

Expected response:

```http
401 Unauthorized
```

Response body:

```json
{
  "detail": "Invalid or missing API key"
}
```

### Test 2: Authorize with API key

1. Click Authorize at the top of Swagger.
2. Locate APIKeyHeader.
3. Enter the value from `.env`.
4. Click Authorize.
5. Click Close.

Now execute GET `/employees`.

Expected response:

```http
200 OK
```

The employee records should be returned.

### Authorization test cases

| Test case | Expected result |
|---|---|
| Missing key | 401 Unauthorized |
| Incorrect key | 401 Unauthorized |
| Correct key | 200 OK |

# 21. Verify Database Persistence

SQLite stores data in:

```text
employees.db
```

Test persistence:

1. Create an employee.
2. Stop Uvicorn using Ctrl + C.
3. Start Uvicorn again.
4. Authorize in Swagger if needed.
5. Execute GET `/employees`.

The previously created records should still be available.

This confirms that the records are stored in the database and are not just held in application memory.

# 22. Push Project to GitHub

Initialize Git if it has not already been initialized:

```powershell
git init
```

Configure the GitHub remote if it does not already exist:

```powershell
git remote add origin https://github.com/mahender-techh/employee-management-api.git
```

If the remote already exists, do not add it again.

Check the remote:

```powershell
git remote -v
```

Check Git status:

```powershell
git status
```

Stage the application files:

```powershell
git add app/*.py
git add requirements.txt README.md .gitignore
```

Review staged changes:

```powershell
git diff --cached
```

Commit:

```powershell
git commit -m "Create employee management REST API"
```

Push:

```powershell
git push -u origin main
```

Verify that the files are visible in the GitHub repository.

Never commit:

- `.env`
- `.venv`
- `employees.db`
- Passwords or API keys

---

# 23. Final Project Structure

After completing all the steps, the project should look like this:

```text
employee-management-api/
|
|-- app/
|   |-- __init__.py
|   |-- main.py
|   |-- database.py
|   |-- models.py
|   |-- schemas.py
|   |-- security.py
|
|-- .env
|-- .gitignore
|-- employees.db
|-- requirements.txt
|-- README.md
```

The `.env`, `.venv`, and `employees.db` files are local files and should not be committed to GitHub.

# 24. Troubleshooting

| Problem | Suggested solution |
|---|---|
| Python not recognized | Install Python and configure PATH |
| Virtual environment activation fails | Check PowerShell execution policy |
| ModuleNotFoundError | Activate `.venv` and run `pip install -r requirements.txt` |
| Database not created | Check database.py and application startup |
| 401 Unauthorized | Check `.env` and Swagger authorization |
| 404 Employee not found | Verify the employee ID |
| Port 8000 already in use | Stop the other server or use another port |
| Git push rejected | Pull and reconcile remote changes before pushing |

# 25. Learning Outcomes

After completing this project, you will understand:

- Python backend project setup
- REST API development
- HTTP methods and status codes
- FastAPI routing and dependency injection
- SQLAlchemy ORM
- SQLite database connectivity
- Pydantic validation
- API key authentication
- Swagger API testing
- Environment configuration
- Git and GitHub workflows

# Author

**Mahender Yadav**

GitHub: https://github.com/mahender-techh

Project: [Employee Management API](https://github.com/mahender-techh/employee-management-api)

---

**Production security note:** This project demonstrates basic API key authentication for learning purposes. Before public production deployment, use HTTPS, secure secret management, proper user authentication and authorization, database migrations, and automated testing. A shared API key must not be embedded in a public browser application.
