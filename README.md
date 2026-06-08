# Bus Tracking Backend

A production-style backend for a school bus tracking system built with FastAPI, PostgreSQL, SQLAlchemy Async, JWT Authentication, custom middleware, and WebSockets.

The goal of this project was not only to implement CRUD APIs, but also to build a backend architecture that resembles a real-world system where buses, students, parents, routes, drivers, and trips are connected together and can eventually support live tracking.

---

## Overview

This application manages:

* Schools
* Branches
* Drivers
* Vehicles
* Routes
* Route Stops
* Students
* Parents
* Student-Parent Mapping
* Trips
* Tracking Logs

In addition to standard REST APIs, the project includes:

* JWT-based authentication
* Async database operations
* Custom middleware stack
* Request tracing with Request IDs
* Structured logging
* Rate limiting
* Security headers
* WebSocket authentication
* Real-time trip communication channels

---

## Tech Stack

### Backend

* FastAPI
* Python
* SQLAlchemy Async ORM
* PostgreSQL
* Alembic

### Authentication & Security

* JWT Authentication
* Password Hashing
* Security Headers Middleware
* Trusted Host Validation
* HTTPS Redirect (Production)

### Real-Time Communication

* WebSockets
* Trip-based Connection Manager

### Additional Components

* SlowAPI (Rate Limiting)
* Pydantic Settings
* Structured Logging
* CORS Support
* GZip Compression

---

## Project Structure

```text
app/
│
├── core/
│   ├── config.py
│   ├── database.py
│   ├── jwt.py
│   ├── security.py
│   ├── rate_limiter.py
│   └── middlewares/
│
├── modules/
│   ├── auth/
│   ├── users/
│   ├── schools/
│   ├── branches/
│   ├── drivers/
│   ├── parents/
│   ├── students/
│   ├── student_parents/
│   ├── vehicles/
│   ├── routes/
│   ├── route_stops/
│   ├── trips/
│   └── tracking_logs/
│
├── websockets/
│   ├── auth.py
│   ├── manager.py
│   └── router.py
│
├── shared/
│   ├── base_repository.py
│   └── mixins.py
│
└── main.py
```

---

## Architecture

The project follows a layered architecture:

```text
Router
   ↓
Service
   ↓
Repository
   ↓
Database
```

### Router Layer

Responsible for:

* Request validation
* Route definitions
* Dependency injection
* Response handling

### Service Layer

Contains business logic and application rules.

### Repository Layer

Handles database access and ORM interactions.

### Database Layer

Uses SQLAlchemy Async with PostgreSQL.

This separation keeps the codebase easier to maintain and scale as new modules are introduced.

---

## Authentication

The system uses JWT-based authentication.

### Access Token

Used for:

* Protected APIs
* User authorization
* WebSocket authentication

### Authentication Flow

```text
Login
   ↓
JWT Token Generated
   ↓
Client Stores Token
   ↓
Token Sent In Requests
   ↓
Protected Endpoints Authorized
```

---

## Middleware Stack

One of the main focuses of this project was understanding how middleware works in FastAPI.

### Request ID Middleware

Generates a unique identifier for every request.

Benefits:

* Easier debugging
* Request tracing
* Log correlation

---

### Logging Middleware

Captures request and response information.

Useful for:

* Monitoring
* Troubleshooting
* Performance analysis

---

### Security Headers Middleware

Adds common security-related HTTP headers.

Examples include protection against:

* Clickjacking
* MIME sniffing
* Certain browser-based attacks

---

### Exception Middleware

Provides centralized exception handling and consistent API error responses.

---

## Built-in FastAPI / Starlette Middleware

### CORS Middleware

Handles:

* Browser origin validation
* Preflight requests
* Allowed headers
* Allowed methods

---

### GZip Middleware

Compresses large responses to reduce payload size.

---

### Trusted Host Middleware

Restricts requests to approved hostnames.

---

### HTTPS Redirect Middleware

Enabled in production environments to force secure communication.

---

## Rate Limiting

The application uses SlowAPI to protect endpoints from excessive traffic.

Benefits:

* API abuse prevention
* Resource protection
* Better stability under load

---

## Database Design

The backend models the relationships typically found in a school transportation system.

### Core Entities

* School
* Branch
* Driver
* Vehicle
* Route
* Route Stop
* Student
* Parent
* Trip
* Tracking Log

### Relationship Examples

```text
School
  └── Branches

Route
  └── Route Stops

Student
  └── Parents

Vehicle
  └── Trips

Driver
  └── Trips

Trip
  └── Tracking Logs
```

---

## Real-Time Communication (WebSockets)

The project includes WebSocket support for trip-based communication.

### Features

* JWT-authenticated WebSocket connections
* Trip-specific rooms
* Connection manager
* Broadcasting messages to all users within a trip

### Connection Flow

```text
Client Connects
        ↓
JWT Validation
        ↓
Join Trip Room
        ↓
Receive Live Updates
```

### WebSocket Endpoint

```text
/ws/trips/{trip_id}
```

Example:

```text
/ws/trips/123
```

---

## Tracking Logs

Tracking logs act as the foundation for future GPS tracking functionality.

These logs can later support:

* Live bus movement
* ETA calculations
* Parent tracking
* Stop arrival detection
* Geofencing
* Route analytics

---

## Environment Variables

Create a `.env` file in the project root.

Example:

```env
DATABASE_URL=postgresql+asyncpg://user:password@localhost/dbname

JWT_SECRET_KEY=your_secret_key

JWT_ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=15

REFRESH_TOKEN_EXPIRE_DAYS=7

OTP_EXPIRE_MINUTES=5

ENVIRONMENT=development

ALLOWED_HOSTS=localhost,127.0.0.1
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd bus-tracking-backend
```

### Create Virtual Environment

```bash
python -m venv env
```

### Activate Virtual Environment

Windows:

```bash
env\Scripts\activate
```

Linux / Mac:

```bash
source env/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Database Migration

### Create Migration

```bash
alembic revision --autogenerate -m "migration_name"
```

### Apply Migration

```bash
alembic upgrade head
```

---

## Run Application

```bash
uvicorn app.main:app --reload
```

Application:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

ReDoc Documentation:

```text
http://127.0.0.1:8000/redoc
```

---

## Learning Objectives Behind This Project

This project was primarily built to gain hands-on experience with:

* FastAPI architecture
* Async SQLAlchemy
* Repository-Service pattern
* JWT authentication
* Middleware internals
* Request lifecycle
* Rate limiting
* WebSocket authentication
* Connection management
* Real-time communication systems
* Alembic migrations
* Production-ready API design

---

## Future Enhancements

Planned improvements include:

* Redis integration
* Background jobs
* WebSocket scaling
* Refresh token rotation
* Token revocation
* Live GPS ingestion
* ETA engine
* Geofence alerts
* Parent notification system
* Monitoring and observability
* Docker deployment
* CI/CD pipelines

---

## Challenges Faced

During development, one of the biggest challenges was designing a scalable
WebSocket connection manager capable of handling multiple users connected
to the same trip simultaneously.

Another challenge was maintaining a clean separation between routers,
services, and repositories while keeping async database operations easy
to manage.

## Lessons Learned

This project helped me gain a deeper understanding of:

- FastAPI request lifecycle
- ASGI middleware execution order
- JWT authentication flows
- Async SQLAlchemy patterns
- WebSocket connection management
- Repository-Service architecture

  
## Author

Built as a learning-focused backend project to explore production-grade FastAPI concepts, middleware design, authentication, and real-time communication patterns.
