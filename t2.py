
from flask import Flask
from flask_smorest import Api, Blueprint, abort
from flask.views import MethodView
from marshmallow import Schema, fields
import sqlite3

app = Flask(__name__)

# Swagger documentation configuration
app.config["API_TITLE"] = "Student Management API"
app.config["API_VERSION"] = "v1"
app.config["OPENAPI_VERSION"] = "3.0.3"
app.config["OPENAPI_URL_PREFIX"] = "/"
app.config["OPENAPI_SWAGGER_UI_PATH"] = "/swagger-ui"
app.config["OPENAPI_SWAGGER_UI_URL"] = (
    "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"
)

api = Api(app)

# Database connection
def get_connection():
    connection = sqlite3.connect("students.db")
    connection.row_factory = sqlite3.Row
    return connection


# Create database
def create_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            department TEXT NOT NULL,
            email TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# Input schema
class StudentSchema(Schema):
    name = fields.Str(required=True)
    age = fields.Int(required=True)
    department = fields.Str(required=True)
    email = fields.Email(required=True)


class StudentResponseSchema(StudentSchema):
    id = fields.Int(dump_only=True)


# API blueprint
student_blp = Blueprint(
    "students",
    "students",
    url_prefix="/students",
    description="Student management operations"
)


# Endpoint 1 and 3: GET all and POST student
@student_blp.route("")
class StudentList(MethodView):

    @student_blp.response(200, StudentResponseSchema(many=True))
    def get(self):
        """Get all students"""
        connection = get_connection()

        students = connection.execute(
            "SELECT * FROM students"
        ).fetchall()

        connection.close()

        return [dict(student) for student in students]

    @student_blp.arguments(StudentSchema)
    @student_blp.response(201, StudentResponseSchema)
    def post(self, data):
        """Add a new student"""
        connection = get_connection()

        cursor = connection.execute(
            """INSERT INTO students
            (name, age, department, email)
            VALUES (?, ?, ?, ?)""",
            (
                data["name"],
                data["age"],
                data["department"],
                data["email"]
            )
        )

        student_id = cursor.lastrowid
        connection.commit()

        student = connection.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        connection.close()

        return dict(student)


# Endpoint 2, 4 and 5
@student_blp.route("/<int:student_id>")
class StudentDetail(MethodView):

    @student_blp.response(200, StudentResponseSchema)
    def get(self, student_id):
        """Get student by ID"""
        connection = get_connection()

        student = connection.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        connection.close()

        if student is None:
            abort(404, message="Student not found")

        return dict(student)

    @student_blp.arguments(StudentSchema)
    @student_blp.response(200, StudentResponseSchema)
    def put(self, data, student_id):
        """Update student information"""
        connection = get_connection()

        cursor = connection.execute(
            """UPDATE students
            SET name = ?, age = ?, department = ?, email = ?
            WHERE id = ?""",
            (
                data["name"],
                data["age"],
                data["department"],
                data["email"],
                student_id
            )
        )

        connection.commit()

        if cursor.rowcount == 0:
            connection.close()
            abort(404, message="Student not found")

        student = connection.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        connection.close()

        return dict(student)

    @student_blp.response(200)
    def delete(self, student_id):
        """Delete student by ID"""
        connection = get_connection()

        cursor = connection.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

        connection.commit()
        connection.close()

        if cursor.rowcount == 0:
            abort(404, message="Student not found")

        return {"message": "Student deleted successfully"}


# Register blueprint
api.register_blueprint(student_blp)


# Home endpoint
@app.route("/")
def home():
    return {
        "message": "Welcome to Student Management API",
        "documentation": "/swagger-ui"
    }


# Run application
if __name__ == "__main__":
    create_database()

    print("Student Management API Started!")
    print("Swagger documentation: http://127.0.0.1:5000/swagger-ui")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )
