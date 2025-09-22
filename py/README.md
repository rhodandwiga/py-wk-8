# Student Management System

## Question 1: Database Schema
The schema is provided in `schema.sql`.  
It includes Students, Courses, and Enrollments with proper constraints.

## Question 2: CRUD Application (FastAPI)
We implemented a FastAPI app to manage Students and Courses.

### Run Instructions
1. Create the database:
   ```bash
   mysql -u root -p < schema.sql
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the API server:
   ```bash
   uvicorn main:app --reload
   ```

4. Access the API docs:
   - Swagger UI: http://127.0.0.1:8000/docs
   - ReDoc: http://127.0.0.1:8000/redoc
