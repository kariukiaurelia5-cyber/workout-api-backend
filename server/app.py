from flask import Flask, request
from flask_migrate import Migrate
import os

from server.models import db, Exercise, Workout, WorkoutExercise
from server.schemas import ExerciseSchema, WorkoutSchema, WorkoutExerciseSchema

app = Flask(__name__)

# ---------------- DATABASE CONFIG (FIXED PATH) ----------------
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(BASE_DIR, 'app.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

# ---------------- SCHEMA INSTANCES ----------------
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

we_schema = WorkoutExerciseSchema()
we_many_schema = WorkoutExerciseSchema(many=True)

# ---------------- HOME ----------------
@app.route('/')
def home():
    return {"message": "Workout API running"}

# ---------------- WORKOUT ROUTES ----------------

@app.route('/workouts')
def get_workouts():
    workouts = Workout.query.all()
    return workouts_schema.dump(workouts)

@app.route('/workouts/<int:id>')
def get_workout(id):
    workout = Workout.query.get(id)

    if not workout:
        return {"error": "Workout not found"}, 404

    result = workout_schema.dump(workout)

    result["exercises"] = [
        {
            "exercise_name": we.exercise.name,
            "sets": we.sets,
            "reps": we.reps,
            "duration_seconds": we.duration_seconds
        }
        for we in workout.workout_exercises
    ]

    return result

@app.route('/workouts', methods=['POST'])
def create_workout():
    data = request.get_json()

    try:
        validated_data = workout_schema.load(data)
        workout = Workout(**validated_data)

        db.session.add(workout)
        db.session.commit()

        return workout_schema.dump(workout), 201

    except Exception as e:
        return {"error": str(e)}, 400

@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = Workout.query.get(id)

    if not workout:
        return {"error": "Workout not found"}, 404

    db.session.delete(workout)
    db.session.commit()

    return {"message": "Workout deleted"}

# ---------------- EXERCISE ROUTES ----------------

@app.route('/exercises')
def get_exercises():
    exercises = Exercise.query.all()
    return exercises_schema.dump(exercises)

@app.route('/exercises/<int:id>')
def get_exercise(id):
    exercise = Exercise.query.get(id)

    if not exercise:
        return {"error": "Exercise not found"}, 404

    result = exercise_schema.dump(exercise)

    result["workouts"] = [
        {
            "workout_id": we.workout.id,
            "date": str(we.workout.date)
        }
        for we in exercise.workout_exercises
    ]

    return result

@app.route('/exercises', methods=['POST'])
def create_exercise():
    data = request.get_json()

    try:
        validated_data = exercise_schema.load(data)
        exercise = Exercise(**validated_data)

        db.session.add(exercise)
        db.session.commit()

        return exercise_schema.dump(exercise), 201

    except Exception as e:
        return {"error": str(e)}, 400

@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    exercise = Exercise.query.get(id)

    if not exercise:
        return {"error": "Exercise not found"}, 404

    db.session.delete(exercise)
    db.session.commit()

    return {"message": "Exercise deleted"}

# ---------------- JOIN TABLE ROUTE ----------------

@app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
def add_exercise_to_workout(workout_id, exercise_id):

    data = request.get_json()

    workout = Workout.query.get(workout_id)
    exercise = Exercise.query.get(exercise_id)

    if not workout or not exercise:
        return {"error": "Workout or Exercise not found"}, 404

    we = WorkoutExercise(
        workout_id=workout_id,
        exercise_id=exercise_id,
        reps=data.get("reps"),
        sets=data.get("sets"),
        duration_seconds=data.get("duration_seconds")
    )

    db.session.add(we)
    db.session.commit()

    return we_schema.dump(we), 201

# ---------------- RUN APP ----------------
if __name__ == '__main__':
    app.run(port=5555, debug=True)