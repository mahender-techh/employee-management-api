
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app import models, schemas
from app.security import verify_api_key


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Employee Management API",
    description="A simple employee management application",
    version="1.0.0",
)


@app.get("/")
def home():
    return {"message": "Employee Management API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/employees", response_model=schemas.EmployeeResponse, dependencies=[Depends(verify_api_key)])
def create_employee(
    employee: schemas.EmployeeCreate,
    db: Session = Depends(get_db),
):
    # Create employee object
    db_employee = models.Employee(
        name=employee.name,
        email=employee.email,
        department=employee.department,
        salary=employee.salary,
    )

    # Save employee to database
    db.add(db_employee)
    db.commit()

    # Get generated employee ID
    db.refresh(db_employee)

    return {
        "id": db_employee.id,
        "name": db_employee.name,
        "email": db_employee.email,
        "department": db_employee.department,
        "salary": db_employee.salary,
    }


@app.get("/employees",response_model=list[schemas.EmployeeResponse], dependencies=[Depends(verify_api_key)])
def get_employees(db: Session = Depends(get_db)):
    employees = db.query(models.Employee).all()

    return employees



@app.get("/employees/{employee_id}", response_model=schemas.EmployeeResponse, dependencies=[Depends(verify_api_key)]    )
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db),
):
    employee = (
        db.query(models.Employee)
        .filter(models.Employee.id == employee_id)
        .first()
    )

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found",
        )

    return employee


@app.put("/employees/{employee_id}",response_model=schemas.EmployeeResponse,dependencies=[Depends(verify_api_key)])
def update_employee(
    employee_id: int,
    employee: schemas.EmployeeUpdate,
    db: Session = Depends(get_db),
):
    db_employee = (
        db.query(models.Employee)
        .filter(models.Employee.id == employee_id)
        .first()
    )

    if db_employee is None:
        return {"message": "Employee not found"}

    db_employee.name = employee.name
    db_employee.email = employee.email
    db_employee.department = employee.department
    db_employee.salary = employee.salary

    db.commit()
    db.refresh(db_employee)

    return db_employee



@app.delete("/employees/{employee_id}",dependencies=[Depends(verify_api_key)])
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db),
):
    employee = (
        db.query(models.Employee)
        .filter(models.Employee.id == employee_id)
        .first()
    )

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found",
        )

    db.delete(employee)
    db.commit()

    return {"message": "Employee deleted successfully"}

