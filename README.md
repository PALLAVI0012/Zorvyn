This project is designed with a strong focus on clean architecture, separation of concerns, and robust backend engineering practices.


# Finance Tracking Backend

A robust, scalable FastAPI-based backend system for tracking personal or business financial transactions, providing comprehensive analytics and role-based access control.

## Project Overview

This system enables users to manage financial transactions with full CRUD operations, advanced filtering, and real-time analytics. It supports income and expense tracking, categorized breakdowns, monthly summaries, and ensures data integrity through strict validation. Role-based access control restricts operations based on user permissions (viewer, analyst, admin), making it suitable for multi-user environments.

Key capabilities include transaction management, financial reporting, and secure API access without complex authentication overhead.

## Tech Stack

- **FastAPI**: High-performance web framework for building APIs with automatic OpenAPI documentation.
- **SQLite**: Lightweight, file-based database for simplicity and portability.
- **SQLAlchemy**: ORM for efficient database interactions and query optimization.
- **Pydantic**: Data validation and serialization for reliable input/output handling.

## Features

- **CRUD Operations**: Create, read, update, and delete transactions with full validation.
- **Advanced Filtering & Pagination**: Filter by type, category, date range; paginate results with configurable limits.
- **Financial Analytics**:
  - Overall summaries (total income, expenses, balance).
  - Category-wise breakdowns with income/expense separation.
  - Monthly trends with balance calculations.
- **Role-Based Access Control**: Three roles (viewer, analyst, admin) with header-based role passing for secure, granular permissions.
- **Input Validation & Error Handling**: Comprehensive validation (amount ranges, category checks, enum constraints) with clear error messages and proper HTTP status codes.

## Project Structure

The project follows a clean architecture pattern for maintainability and scalability:

- `app/models/`: SQLAlchemy ORM models defining database schemas (e.g., Transaction).
- `app/schemas/`: Pydantic models for API request/response validation and serialization.
- `app/routes/`: FastAPI route handlers for API endpoints, focusing on request/response logic.
- `app/services/`: Business logic layer containing reusable functions for data processing and analytics.
- `app/database/`: Database connection setup and session management.
- `app/auth.py`: Role-based access control utilities.
- `app/dependencies.py`: Shared dependency injection functions.

This separation ensures modularity, testability, and easy extension.

## How to Run

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Server**:
   ```bash
   uvicorn app.main:app --reload
   ```

3. **Access API Documentation**:
   - Open `http://127.0.0.1:8000/docs` for interactive Swagger UI.
   - Alternative: `http://127.0.0.1:8000/redoc` for ReDoc documentation.

The server runs on `http://127.0.0.1:8000` by default.

## API Endpoints

- `POST /api/transactions`: Create a new transaction (admin only).
- `GET /api/transactions`: Retrieve transactions with optional filters and pagination (all roles).
- `GET /api/transactions/{id}`: Get a specific transaction by ID (all roles).
- `PUT /api/transactions/{id}`: Update a transaction (admin only).
- `DELETE /api/transactions/{id}`: Delete a transaction (admin only).
- `GET /api/summary`: Get overall financial summary (analyst/admin).
- `GET /api/summary/category`: Get category-wise analytics (analyst/admin).
- `GET /api/summary/monthly`: Get monthly financial trends (analyst/admin).

## Example Requests/Responses

### Create Transaction (POST /api/transactions)
**Request Body**:
```json
{
  "amount": 1500.00,
  "type": "income",
  "category": "Salary",
  "date": "2023-10-01T00:00:00",
  "user_id": 1
}
```
**Response**:
```json
{
  "success": true,
  "data": {
    "id": 1,
    "amount": 1500.0,
    "type": "income",
    "category": "Salary",
    "date": "2023-10-01T00:00:00",
    "user_id": 1
  },
  "message": "Transaction created successfully"
}
```

### Get Summary (GET /api/summary)
**Response**:
```json
{
  "success": true,
  "data": {
    "total_income": 5000.0,
    "total_expenses": 2000.0,
    "balance": 3000.0
  }
}
```

## Assumptions

- Roles are passed via the `X-Role` header (e.g., `X-Role: admin`); defaults to `viewer` if omitted.
- Authentication is simplified (no JWT or sessions) for demonstration; extend as needed for production.
- SQLite is used for ease of setup; can be swapped for PostgreSQL/MySQL for scalability.
- Single-user context assumed; `user_id` in transactions supports multi-user extensions.

## Design Decisions

- **Clean Architecture**: Strict separation of concerns (routes for API, services for logic, models for data) promotes maintainability and testability.
- **Scalability Focus**: Efficient SQLAlchemy queries with aggregation avoid N+1 problems; pagination prevents large data loads.
- **Validation & Security**: Pydantic ensures data integrity; role-based checks prevent unauthorized access.
- **Error Handling**: Consistent HTTP codes and messages improve API usability.
- **Code Quality**: Type hints, logging, and modular design make the codebase recruiter-ready and production-grade.

## Edge Case Handling

- **Empty Database**: Analytics endpoints return 0 values instead of null/errors.
- **Validation Rules**: Amounts > 0 and ≤ 10M; categories non-empty/whitespace; types match enums; dates valid.
- **Error Handling**: 400 for invalid inputs, 403 for permissions, 404 for missing resources; pagination caps limits; date ranges validated.

This project demonstrates best practices in API design, database management, and secure development. Contributions and feedback are welcome!