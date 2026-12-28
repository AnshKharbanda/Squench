TitanLift -- Models
This folder contains the SQLAlchemy models used by TitanLift. Each model
represents a database table.
How relationships work
- mapped_column(...) defines a column in the database.
- ForeignKey(...) stores a reference to a row in another table.
- relationship(...) lets SQLAlchemy navigate between related Python
  objects. It does not create a database column.
- back_populates connects the relationship on both models.
1. User --- users
Stores the user's account and profile information.

Typical fields: - user_id: Primary key; uniquely identifies each
user. - user_handle: Public/unique username. - user_name: User's
display name. - email: Login/contact email; should be unique. -
hashed_password: Password hash. Never store the original password. -
height, gender, country, date_of_birth: Profile details. -
profile_picture: Image URL or storage reference.

Why it exists: Other user-owned records need to know which user they
belong to. The User model is the parent for those records.
2. WeightLog --- weight_log
Stores a user's body-weight measurements over time.

Typical fields: - id: Primary key for this measurement. - user_id:
Foreign key to users.user_id; identifies whose measurement it is. -
weight_recorded: The recorded body weight. - date_uploaded: Date the
measurement was logged.

Why it exists: Keeps weight history instead of overwriting one
current-weight value. TitanLift can use the history to show trends and
compare weight changes over time.
3. NutritionLogs --- nutrition_logs
Stores food entries that the user has actually consumed.

Typical fields: - id: Primary key for the food log entry. - user_id:
Foreign key to users.user_id. - food_name: Name of the food
logged. - serving_size: Quantity consumed. - serving_type: Unit for
the quantity, such as g, kg, ml, or l. - meal_type: Meal
category, such as breakfast, lunch, dinner, or snacks. - calories,
protein, carbohydrates, fats: Nutritional values for the logged
quantity. - date_of_meal: Date the food was consumed.

Why it exists: Records the user's actual food intake so TitanLift
can calculate daily calories and macros and compare nutrition with
training progress.

Important: Keep the nutrient values on the log as a snapshot. If the
food catalogue's nutritional information changes later, an old food log
should retain the values recorded when it was created. A future
food_id can link the entry to the reusable food catalogue.
4. SleepRecovery --- sleep_recovery
Stores a user's daily sleep and recovery check-in.

Typical fields: - id: Primary key. - user_id: Foreign key to
users.user_id. - sleep_duration: Sleep duration, stored in hours. -
date_recorded: Date of the check-in. - check_ins: Optional short
recovery note. - muscle_soreness: Optional JSON mapping of muscles to
soreness levels.

Example muscle_soreness value:
{
  "chest": "moderate",
  "back": "mild",
  "quadriceps": "severe"
}
Why it exists: Lets TitanLift compare sleep and soreness with
workout performance and recovery over time.

Important: The planned unique constraint on
(user_id, date_recorded) allows at most one recovery record per user
per day. Validate the JSON keys and soreness values in the application.
5. WorkoutSession --- workout_session
Represents one workout performed by a user.

Typical fields: - workout_session_id: Primary key for the workout
session. - user_id: Foreign key to users.user_id; identifies who
performed it. - workout_name: Name of the workout, such as Push Day or
Pull Day. - date_recorded: Date the workout took place. - remarks:
Optional note about the session. - exercises: SQLAlchemy relationship
to the exercises performed in this session.

Why it exists: Groups all exercises performed during one workout.
One user can have many workout sessions.
6. SessionExercise --- session_exercise
Represents one exercise performed as part of a particular workout
session.

Typical fields: - exercise_id: Primary key for this exercise
occurrence. - workout_session_id: Foreign key to
workout_session.workout_session_id. - exercise_name: Name of the
exercise performed. - exercise_order: Position of the exercise within
that workout. - sets: SQLAlchemy relationship to the sets recorded for
this exercise. - workout_session: SQLAlchemy relationship back to the
parent workout session.

Why it exists: Separates an exercise from the individual sets
performed for it. For example, a Push Day session can contain Bench
Press, Incline Press, and Cable Fly, each with its own sets.

Important: exercise_order preserves the order in which exercises
were performed. The planned unique constraint on
(workout_session_id, exercise_order) prevents two exercises in the
same session from having the same position.

A future exercise-catalogue foreign key can connect this record to a
common exercise database. The name can also be retained as a historical
snapshot.
7. Sets --- sets
Stores one set performed for a SessionExercise.

Typical fields: - set_id: Primary key for the set. - exercise_id:
Foreign key to session_exercise.exercise_id; identifies which exercise
this set belongs to. - set_number: Position of the set within that
exercise. - reps: Number of repetitions completed. - weight_used:
External weight used for the set. - rpe: Optional rating of perceived
exertion. - remarks: Optional note about the set.

Why it exists: Stores the actual performance details for each set.
One session exercise can have multiple sets.

Important: Set numbering restarts for each exercise. For example,
Bench Press can have sets 1, 2, 3, and Incline Press can also have sets
1, 2, 3. The planned unique constraint on (exercise_id, set_number)
prevents duplicate set numbers for the same exercise occurrence.
Workout relationship at a glance
User
 └── WorkoutSession
      └── SessionExercise
           └── Sets
- One User can have many WorkoutSession records.
- One WorkoutSession can have many SessionExercise records.
- One SessionExercise can have many Sets records.
The foreign key is stored in the child table. For example,
sets.exercise_id points to session_exercise.exercise_id.
A few things to remember
- Use Python types in Mapped[...]: int, str, date, Decimal,
  etc. Use SQLAlchemy types such as Integer, String, Date, and
  Numeric inside mapped_column(...).
- Use date.today (without parentheses) as a callable default when
  the date should be generated for each new row.
- Use Decimal with Numeric columns for decimal values.
- A database does not guarantee row order. When displaying workout
  history, explicitly sort by date_recorded, exercise_order, and
  set_number as appropriate.
- Keep foreign-key table and column names in sync with the actual
  __tablename__ and primary-key names.