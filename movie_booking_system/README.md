# Movie Ticket Booking System API

A Django REST Framework-based API for booking movie tickets. This system includes authentication, movie/show management, seat booking, and API documentation.

## Development Approach

This project was developed using the following approach:

1. **Requirements Analysis**: Identified key features needed for a movie booking system including user authentication, movie/show management, and seat booking functionality.

2. **Technology Stack Selection**:
   - Backend: Django and Django REST Framework for rapid API development
   - Database: SQLite for development (can be migrated to PostgreSQL for production)
   - Authentication: JWT (JSON Web Tokens) for secure, stateless authentication
   - Documentation: Swagger/OpenAPI for interactive API documentation

3. **Architecture Design**:
   - Followed Django's MVT (Model-View-Template) architecture
   - Implemented RESTful API design principles
   - Used serializers for data validation and transformation
   - Applied viewsets and routers for consistent API endpoints

4. **Development Process**:
   - Created models for core entities (User, Movie, Show, Seat, Booking)
   - Implemented authentication and permission systems
   - Developed booking logic with concurrency handling
   - Added validation for business rules (seat availability, booking limits)
   - Integrated comprehensive API documentation

5. **Testing Strategy**:
   - Unit tests for models and business logic
   - Integration tests for API endpoints
   - Manual testing using Swagger UI

6. **Deployment Considerations**:
   - Environment-specific settings
   - Security best practices implementation
   - Performance optimization techniques

## Features

- User authentication with JWT tokens
- Movie and show management
- Seat booking with validation
- Booking cancellation
- Swagger API documentation
- Retry logic for concurrent booking attempts
- Security best practices

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/faizan11/movie-booking-system.git
   cd movie-booking-system
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. Create a superuser (admin):
   ```bash
   python manage.py createsuperuser
   ```

5. Run the development server:
   ```bash
   python manage.py runserver
   ```

6. Access the API at http://127.0.0.1:8000/api/

## API Documentation

Swagger documentation is available at: http://127.0.0.1:8000/swagger/

### Using Swagger UI

Swagger UI provides an interactive interface to explore and test the API. Here's how to use it:

1. Access Swagger UI: Navigate to http://127.0.0.1:8000/swagger/ in your browser

2. Explore Available Endpoints: All API endpoints are listed with their HTTP methods (GET, POST, PUT, etc.)

3. Authentication:
   - Click on the `/api/login/` endpoint
   - Click the "Try it out" button
   - Enter your username and password in the request body
   - Click "Execute"
   - Copy the `access` token from the response
   - Click the "Authorize" button at the top of the page
   - Enter the token in the format: `Bearer <your_token>`
   - Click "Authorize"

4. Testing Endpoints:
   - Click on any endpoint you want to test
   - Click the "Try it out" button
   - Fill in any required parameters
   - Click "Execute"
   - View the response below

5. Understanding Responses:
   - Response Code: Indicates success (2xx) or failure (4xx, 5xx)
   - Response Body: Contains the returned data
   - Response Headers: Contains metadata about the response

### Authentication

The API uses JWT (JSON Web Token) authentication. To authenticate:

1. Register a new user:
   ```
   POST /api/signup/
   {
     "username": "your_username",
     "email": "your_email@example.com",
     "password": "your_password"
   }
   ```

2. Login to get JWT token:
   ```
   POST /api/login/
   {
     "username": "your_username",
     "password": "your_password"
   }
   ```

3. Use the token in subsequent requests:
   ```
   Authorization: Bearer <your_token>
   ```

### API Endpoints

#### Authentication
- `POST /api/signup/` - Register a new user
- `POST /api/login/` - Login and get JWT token
- `POST /api/token/refresh/` - Refresh JWT token

#### Movies and Shows
- `GET /api/movies/` - List all movies
- `GET /api/movies/{movie_id}/shows/` - List all shows for a specific movie

#### Bookings
- `POST /api/shows/{show_id}/book/` - Book a seat (requires authentication)
  ```json
  {
    "seat_number": 5
  }
  ```
- `PUT /api/bookings/{booking_id}/cancel/` - Cancel a booking (requires authentication)
- `GET /api/my-bookings/` - List all bookings for the logged-in user (requires authentication)

## Business Rules

- A seat cannot be booked twice (prevents double booking)
- Bookings cannot exceed the show's capacity (prevents overbooking)
- Cancelling a booking frees up the seat
- Users can only cancel their own bookings
- Seat numbers must be valid (within the range of available seats)

## Testing

Run the tests with:

```bash
python manage.py test
```

## Requirements

The project uses the following main packages:

- Django
- Django REST Framework
- djangorestframework-simplejwt
- drf-yasg (for Swagger documentation)

See `requirements.txt` for the complete list of dependencies.

## Example Data

The system comes with example data for demonstration purposes:

### Movies
- Avengers: Endgame (180 minutes)
- The Dark Knight (152 minutes)

### Shows
- Avengers: Endgame on Screen 1 (future date)
- The Dark Knight on Screen 2 (future date)

### User Accounts
- Admin: `admin` / `admin123` (for admin interface)
- Test User: `testuser` / `password123` (for API testing)

## Common Operations with Swagger UI

### 1. View All Movies
- Navigate to the `/api/movies/` endpoint
- Click "Try it out" and then "Execute"
- You'll see the list of available movies

### 2. View Shows for a Movie
- Navigate to the `/api/movies/{movie_id}/shows/` endpoint
- Click "Try it out"
- Enter a movie ID (e.g., `1` for Avengers: Endgame)
- Click "Execute"
- You'll see all shows for that movie

### 3. Book a Seat (Authenticated)
- First authenticate as described in the "Using Swagger UI" section
- Navigate to the `/api/shows/{show_id}/book/` endpoint
- Click "Try it out"
- Enter a show ID (e.g., `1`)
- Enter a seat number in the request body: `{"seat_number": 3}`
- Click "Execute"
- You'll receive a booking confirmation

### 4. View Your Bookings
- Navigate to the `/api/my-bookings/` endpoint (requires authentication)
- Click "Try it out" and then "Execute"
- You'll see all your bookings

## Comprehensive User Guide

### How to Check Movie and Show Listings

1. **View All Available Movies**
   - Navigate to the `/api/movies/` endpoint in Swagger UI
   - Click "Try it out" and then "Execute"
   - You'll see a list of all movies with their IDs, titles, and durations
   - No authentication is required for this endpoint
   - Alternatively, you can use a browser or API client to access `http://127.0.0.1:8000/api/movies/`

2. **View Shows for a Specific Movie**
   - Navigate to the `/api/movies/{movie_id}/shows/` endpoint in Swagger UI
   - Click "Try it out"
   - Enter the movie ID you're interested in (e.g., `1` for Avengers: Endgame)
   - Click "Execute"
   - You'll see all scheduled shows for that movie, including:
     - Show ID
     - Screen name
     - Date and time
     - Total seats
     - Available seats (calculated in real-time)
   - No authentication is required for this endpoint
   - Alternatively, you can use a browser or API client to access `http://127.0.0.1:8000/api/movies/1/shows/`

### How to Check Seat Availability

1. **View Available Seats for a Show**
   - First, find the show you're interested in using the steps above
   - In the show details, check the `available_seats` field
   - This number represents how many seats are still available for booking
   - The system calculates this in real-time by subtracting booked seats from total seats

2. **Check if a Specific Seat is Available**
   - The API doesn't provide a direct endpoint to check a specific seat
   - However, when you attempt to book a seat, the system will validate if it's available
   - If you try to book an already taken seat, you'll receive an error message: "This seat is already booked."
   - Seat numbers range from 1 to the total number of seats for the show

### How to Book Tickets

1. **Authentication (Required for Booking)**
   - Before booking, you must authenticate:
     - Navigate to the `/api/login/` endpoint
     - Click "Try it out"
     - Enter your username and password in the request body:
       ```json
       {
         "username": "testuser",
         "password": "password123"
       }
       ```
     - Click "Execute"
     - Copy the `access` token from the response
     - Click the "Authorize" button at the top of the Swagger UI
     - Enter the token in the format: `Bearer <your_token>`
     - Click "Authorize"

2. **Book a Seat**
   - Navigate to the `/api/shows/{show_id}/book/` endpoint
   - Click "Try it out"
   - Enter the show ID for the show you want to book
   - In the request body, specify the seat number you want to book:
     ```json
     {
       "seat_number": 5
     }
     ```
   - Click "Execute"
   - If successful, you'll receive a booking confirmation with details including:
     - Booking ID
     - Show details
     - Seat number
     - Booking status ("booked")
     - Creation timestamp
   - If the seat is already taken, you'll receive an error message

3. **Booking Validation**
   - The system automatically validates your booking request:
     - Checks if the seat number is valid (between 1 and total seats)
     - Verifies the seat isn't already booked
     - Uses transaction management to handle concurrent booking attempts
     - Implements retry logic (up to 3 attempts) for race conditions

### How to View and Manage Booked Tickets

1. **View Your Bookings**
   - Navigate to the `/api/my-bookings/` endpoint (requires authentication)
   - Click "Try it out" and then "Execute"
   - You'll see all your bookings, including:
     - Booking ID
     - Show details (movie title, screen, date/time)
     - Seat number
     - Status ("booked" or "cancelled")
     - Booking timestamp
   - Bookings are sorted with the most recent first

2. **Cancel a Booking**
   - Navigate to the `/api/bookings/{booking_id}/cancel/` endpoint
   - Click "Try it out"
   - Enter the booking ID you want to cancel
   - Click "Execute"
   - If successful, the booking status will change to "cancelled"
   - The seat will become available for others to book
   - You can only cancel your own bookings
   - You cannot cancel a booking that's already cancelled

## Troubleshooting Swagger UI

### Authentication Issues
- Problem: "Unauthorized" error when accessing protected endpoints
- Solution: Ensure you've properly authorized with your JWT token using the Authorize button

### Token Expiration
- Problem: Previously working requests now return "Token has expired"
- Solution: Use the `/api/token/refresh/` endpoint with your refresh token to get a new access token

### Invalid Input
- Problem: "Bad Request" errors when submitting data
- Solution: Check the error message for details and ensure your input matches the required format

### Swagger UI Not Loading
- Problem: Swagger UI page doesn't load properly
- Solution: Ensure the Django server is running and refresh the page