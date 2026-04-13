from server.app import app
from server.models import db, Exercise, Workout, WorkoutExercise
from datetime import date

with app.app_context():

    db.drop_all()
    db.create_all()

    e1 = Exercise(name="Push Ups", category="Strength", equipment_needed=False)
    e2 = Exercise(name="Running", category="Cardio", equipment_needed=False)

    w1 = Workout(date=date.today(), duration_minutes=30, notes="Morning workout")

    db.session.add_all([e1, e2, w1])
    db.session.commit()

    we1 = WorkoutExercise(workout_id=w1.id, exercise_id=e1.id, reps=10, sets=3)
    we2 = WorkoutExercise(workout_id=w1.id, exercise_id=e2.id, duration_seconds=600)

    db.session.add_all([we1, we2])
    db.session.commit()

    print("Seeded successfully!")