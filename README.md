# Ticket Booking API

This project implements a simple Ticket Booking API that demonstrates
safe handling of concurrent bookings when multiple users attempt to book
the last available seat for an event.

## Tech Stack
- Python 3.11
- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker & Docker Compose
- Pytest

## Key Features
- Clean separation of concerns (API, services, database)
- Database-level concurrency control using transactions and row locking
- Safe handling of race conditions when booking tickets
- Fully dockerized setup
- Automated test that proves concurrency safety

## How Concurrency Is Handled
To prevent multiple users from booking the same seat simultaneously,
the booking logic uses a database transaction with:

- `SELECT ... FOR UPDATE` to lock the event row
- A check on `available_seats` inside the transaction
- Commit only if a seat is available
- Rollback and return HTTP 409 if sold out

This guarantees that only one booking succeeds when seats are limited.

## Running the Application

### Prerequisites
- Docker
- Docker Compose

### Start the app
```bash
docker compose up --build

The API will be available at:

http://localhost:8000

Running Tests
docker exec -it ticket-booking-api-api-1 pytest


The concurrency test spawns multiple threads attempting to book the same
event and verifies that only one booking succeeds.

Example API Endpoint
POST /book?event_id=1&user_id=user_123

Notes

Authentication and frontend are intentionally omitted as per the assignment.

The focus is on correctness, concurrency safety, and clean architecture.