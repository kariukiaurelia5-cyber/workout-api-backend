# Workout API Backend

## Project Description

This project is a Flask-based backend API for a workout tracking application used by personal trainers. The API allows users to create, view, and delete workouts and exercises, as well as associate exercises with workouts using a join table.

The application demonstrates the use of Flask, SQLAlchemy, and Marshmallow to build a structured, validated, and relational backend system.

---

## Features

* Create, view, and delete workouts
* Create, view, and delete exercises
* Add exercises to workouts with sets, reps, or duration
* Many-to-many relationship using a join table
* Data validation at:

  * Database level (constraints)
  * Model level (SQLAlchemy validations)
  * Schema level (Marshmallow validations)

---

## Technologies Used

* Python 3
* Flask
* Flask-SQLAlchemy
* Flask-Migrate
* Marshmallow
* SQLite

---

## Project Structure

```
workout-api-backend/
│
├── server/
│   ├── app.py
│   ├── models.py
│   ├── schemas.py
│   ├── seed.py
│   └── __init__.py
│
├── migrations/
├── README.md
└── requirements.txt
```

---

## Installation Instructions

1. Clone the repository:

```
git clone <your-repo-link>
cd workout-api-backend
```

2. Create and activate a virtual environment:

```
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:

```
pip install -r requirements.txt
```

---

## Database Setup

Run migrations:

```
export FLASK_APP=server.app
flask db init
flask db migrate -m "initial migration"
flask db upgrade
```

Seed the database:

```
python3 -m server.seed
```

---

## Running the Application

Start the server:

```
python3 -m server.app
```

The API will run on:

```
http://127.0.0.1:5555
```

---

## API Endpoints

### Workouts

* GET /workouts
  Retrieve all workouts

* GET /workouts/<id>
  Retrieve a single workout with its exercises

* POST /workouts
  Create a new workout

* DELETE /workouts/<id>
  Delete a workout

---

### Exercises

* GET /exercises
  Retrieve all exercises

* GET /exercises/<id>
  Retrieve a single exercise with associated workouts

* POST /exercises
  Create a new exercise

* DELETE /exercises/<id>
  Delete an exercise

---

### Workout Exercises (Join Table)

* POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises
  Add an exercise to a workout with reps, sets, or duration

---

## Validation

This project includes multiple layers of validation:

* Table Constraints:

  * Non-null fields
  * Foreign key constraints

* Model Validations:

  * Ensures valid values for fields like duration and sets

* Schema Validations:

  * Ensures incoming request data is valid before processing

---

## Author

AURELIA WAMBUI
