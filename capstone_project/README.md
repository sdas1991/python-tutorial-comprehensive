# Capstone Project: Task Management REST API

## Overview
Build a complete REST API for task management using Python, demonstrating everything you've learned throughout this tutorial.

## Project Requirements

### Functional Requirements
1. **User Management**
   - Create user accounts
   - User authentication
   - User profiles

2. **Task Management**
   - Create, read, update, delete tasks
   - Assign tasks to users
   - Set task priorities and due dates
   - Mark tasks as complete

3. **Project Organization**
   - Group tasks into projects
   - Multiple users per project
   - Track project progress

### Technical Requirements
1. **RESTful API** - Clean HTTP endpoints
2. **Database Integration** - SQLite or PostgreSQL
3. **Input Validation** - Validate all user inputs
4. **Error Handling** - Proper HTTP status codes
5. **Testing** - Unit and integration tests
6. **Documentation** - API documentation
7. **Type Hints** - Full type annotations

## Technology Stack

- **Framework**: Flask or FastAPI
- **Database**: SQLAlchemy ORM
- **Testing**: pytest
- **Validation**: Pydantic
- **Documentation**: OpenAPI/Swagger

## Project Structure

```
capstone_project/
├── app/
│   ├── __init__.py
│   ├── models.py          # Database models
│   ├── routes.py          # API endpoints
│   ├── schemas.py         # Data validation schemas
│   ├── database.py        # Database configuration
│   └── utils.py           # Utility functions
├── tests/
│   ├── test_models.py
│   ├── test_routes.py
│   └── test_integration.py
├── migrations/            # Database migrations
├── config.py              # Configuration
├── main.py               # Application entry point
├── requirements.txt
└── README.md
```

## API Endpoints

### Users
```
POST   /api/users          - Create user
GET    /api/users/{id}     - Get user details
PUT    /api/users/{id}     - Update user
DELETE /api/users/{id}     - Delete user
```

### Tasks
```
POST   /api/tasks          - Create task
GET    /api/tasks          - List all tasks
GET    /api/tasks/{id}     - Get task details
PUT    /api/tasks/{id}     - Update task
DELETE /api/tasks/{id}     - Delete task
PATCH  /api/tasks/{id}/complete - Mark complete
```

### Projects
```
POST   /api/projects       - Create project
GET    /api/projects       - List projects
GET    /api/projects/{id}  - Get project details
PUT    /api/projects/{id}  - Update project
DELETE /api/projects/{id}  - Delete project
```

## Implementation Guide

### Step 1: Setup Project Structure

```bash
mkdir capstone_project
cd capstone_project
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install flask sqlalchemy pytest pydantic
```

### Step 2: Define Database Models

```python
# app/models.py
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    tasks = relationship("Task", back_populates="owner")

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    priority = Column(String)  # low, medium, high
    due_date = Column(DateTime)
    completed = Column(Boolean, default=False)
    owner_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="tasks")
```

### Step 3: Create Validation Schemas

```python
# app/schemas.py
from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    username: str
    email: EmailStr

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    created_at: datetime

    class Config:
        from_attributes = True

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: str = "medium"
    due_date: Optional[datetime] = None

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    priority: str
    due_date: Optional[datetime]
    completed: bool
    owner_id: int

    class Config:
        from_attributes = True
```

### Step 4: Implement API Routes

```python
# app/routes.py
from flask import Flask, request, jsonify
from app.models import User, Task
from app.schemas import UserCreate, TaskCreate
from app.database import get_db

app = Flask(__name__)

@app.route('/api/users', methods=['POST'])
def create_user():
    data = request.get_json()
    # Validate with Pydantic
    user_data = UserCreate(**data)

    # Create user in database
    db = next(get_db())
    user = User(username=user_data.username, email=user_data.email)
    db.add(user)
    db.commit()
    db.refresh(user)

    return jsonify({"id": user.id, "username": user.username}), 201

@app.route('/api/tasks', methods=['POST'])
def create_task():
    data = request.get_json()
    task_data = TaskCreate(**data)

    db = next(get_db())
    task = Task(**task_data.dict(), owner_id=data.get('owner_id'))
    db.add(task)
    db.commit()

    return jsonify({"id": task.id, "title": task.title}), 201

# Add more routes...
```

### Step 5: Write Tests

```python
# tests/test_routes.py
import pytest
from app.main import app
from app.database import Base, engine

@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)
    with app.test_client() as client:
        yield client
    Base.metadata.drop_all(bind=engine)

def test_create_user(client):
    response = client.post('/api/users', json={
        'username': 'testuser',
        'email': 'test@example.com'
    })
    assert response.status_code == 201
    assert response.json['username'] == 'testuser'

def test_create_task(client):
    # First create a user
    user_response = client.post('/api/users', json={
        'username': 'testuser',
        'email': 'test@example.com'
    })
    user_id = user_response.json['id']

    # Then create a task
    response = client.post('/api/tasks', json={
        'title': 'Test Task',
        'description': 'Test description',
        'owner_id': user_id
    })
    assert response.status_code == 201
    assert response.json['title'] == 'Test Task'
```

## Learning Objectives Applied

This project demonstrates:

1. **Module 01-02**: Python basics, data types
2. **Module 03**: Control flow in request handling
3. **Module 04**: Functions for request handlers
4. **Module 05**: Data structures for storing data
5. **Module 06**: OOP with models and schemas
6. **Module 07**: Organizing code into modules
7. **Module 08**: Exception handling for errors
8. **Module 09**: File I/O for configuration
9. **Module 10**: Comprehensions for data processing
10. **Module 15**: Testing with pytest
11. **Module 16**: Type hints throughout
12. **Module 17**: Using libraries (Flask, SQLAlchemy)

## Evaluation Criteria

Your project will be evaluated on:

1. **Functionality** - All requirements implemented
2. **Code Quality** - Clean, readable, Pythonic code
3. **Testing** - Comprehensive test coverage
4. **Documentation** - Clear API documentation
5. **Error Handling** - Proper error responses
6. **Type Safety** - Type hints used correctly
7. **Database Design** - Proper relationships and constraints

## Extensions (Optional Challenges)

Once you complete the basic project, try these:

1. **Authentication** - JWT tokens, protected endpoints
2. **Pagination** - Paginate list endpoints
3. **Filtering** - Filter tasks by status, priority, date
4. **Search** - Full-text search for tasks
5. **File Uploads** - Attach files to tasks
6. **Email Notifications** - Send emails for due tasks
7. **WebSockets** - Real-time updates
8. **Docker** - Containerize the application
9. **Deployment** - Deploy to cloud (Heroku, AWS, etc.)
10. **Frontend** - Build a React/Vue frontend

## Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://www.sqlalchemy.org/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [pytest Documentation](https://docs.pytest.org/)

## Submission

When complete, your project should include:

1. Complete source code
2. README with setup instructions
3. requirements.txt
4. Test suite with >80% coverage
5. API documentation
6. Example requests and responses

## Getting Help

If you get stuck:

1. Review relevant tutorial modules
2. Check official documentation
3. Search Stack Overflow
4. Review example projects
5. Ask in Python communities

---

**Good luck with your capstone project! This is where everything comes together.**

Remember: The best way to learn Python is by building real projects. Take your time, write clean code, and don't hesitate to refactor as you learn better approaches.
