# Attendance Tracker API

A comprehensive attendance tracking system built with FastAPI, MySQL, and Docker.

## Features

- **Student Registration**: Students can register with name, email, and password
- **Student Login**: Secure login with JWT authentication and automatic attendance tracking
- **Admin Dashboard**: Admin-only endpoints to view all students and attendance records
- **Login Count Tracking**: Automatically tracks how many times each student logs in
- **Database Migrations**: Alembic-based database schema management
- **Docker Support**: Complete containerization with Docker Compose

## Architecture

- **Backend**: FastAPI with Python
- **Database**: MySQL 8.0
- **Authentication**: JWT (JSON Web Tokens)
- **ORM**: SQLAlchemy
- **Migrations**: Alembic
- **Containerization**: Docker & Docker Compose

## API Endpoints

### Authentication (Public)
- `POST /auth/register` - Register a new student
- `POST /auth/login` - Student login (creates attendance record)

### Admin (Admin-only, requires JWT)
- `GET /admin/students` - Get all registered students
- `GET /admin/attendance` - Get all attendance records

### System
- `GET /` - API information
- `GET /health` - Health check endpoint

## Quick Start

### Using Docker Compose (Recommended)

1. Clone the repository:
```bash
git clone <repository-url>
cd attendance-tracker
```

2. Start the services:
```bash
docker-compose up -d
```

3. Run database migrations:
```bash
docker-compose exec app alembic upgrade head
```

4. Access the API:
- API: http://localhost:8000
- Documentation: http://localhost:8000/docs
- Alternative docs: http://localhost:8000/redoc

### Manual Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your database credentials
```

3. Run database migrations:
```bash
alembic upgrade head
```

4. Start the application:
```bash
uvicorn app.main:app --reload
```

## Database Schema

### Students Table
- `id` (Primary Key)
- `name` - Student name
- `email` - Unique email address
- `hashed_password` - Bcrypt hashed password
- `is_admin` - Boolean flag (first user becomes admin)
- `login_count` - Number of times student has logged in
- `created_at` - Registration timestamp
- `updated_at` - Last update timestamp

### Attendance Table
- `id` (Primary Key)
- `student_id` (Foreign Key to students)
- `login_time` - Timestamp of login

## Admin Access

The **first student** who registers in the system automatically becomes an admin. All subsequent registrations are regular students.

## Usage Examples

### Register a Student
```bash
curl -X POST "http://localhost:8000/auth/register" \
-H "Content-Type: application/json" \
-d '{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepassword"
}'
```

### Login
```bash
curl -X POST "http://localhost:8000/auth/login" \
-H "Content-Type: application/json" \
-d '{
  "email": "john@example.com",
  "password": "securepassword"
}'
```

### Get All Students (Admin only)
```bash
curl -X GET "http://localhost:8000/admin/students" \
-H "Authorization: Bearer <your-jwt-token>"
```

### Get Attendance Records (Admin only)
```bash
curl -X GET "http://localhost:8000/admin/attendance" \
-H "Authorization: Bearer <your-jwt-token>"
```

## Development

### Creating New Migrations
```bash
alembic revision --autogenerate -m "Description of changes"
```

### Applying Migrations
```bash
alembic upgrade head
```

### Rolling Back Migrations
```bash
alembic downgrade -1
```

## Security Notes

- Change the `SECRET_KEY` in production
- Use HTTPS in production
- Configure CORS origins properly
- Use environment variables for sensitive data
- Regularly update dependencies

## License

This project is licensed under the MIT License.
