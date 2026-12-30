
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

# Create database connection
engine = create_engine("sqlite:///college.db", echo=False)

Base = declarative_base()


# TABLE 1 - Departments
class Department(Base):

    __tablename__ = "departments"

    department_id = Column(Integer, primary_key=True)
    department_name = Column(String(100), nullable=False)

    students = relationship("Student", back_populates="department")


# TABLE 2 - Students
class Student(Base):

    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer)

    department_id = Column(
        Integer,
        ForeignKey("departments.department_id")
    )

    department = relationship(
        "Department",
        back_populates="students"
    )

    courses = relationship("Course", back_populates="student")


# TABLE 3 - Courses
class Course(Base):

    __tablename__ = "courses"

    course_id = Column(Integer, primary_key=True)
    course_name = Column(String(100), nullable=False)

    student_id = Column(
        Integer,
        ForeignKey("students.student_id")
    )

    student = relationship("Student", back_populates="courses")


# Create all three tables
Base.metadata.create_all(engine)

# Create database session
Session = sessionmaker(bind=engine)
session = Session()


# Insert sample data only if database is empty
if session.query(Department).count() == 0:

    d1 = Department(department_name="AI and Data Science")
    d2 = Department(department_name="Computer Science")

    session.add_all([d1, d2])
    session.commit()

    s1 = Student(name="Arun", age=21, department=d1)
    s2 = Student(name="Priya", age=20, department=d1)
    s3 = Student(name="Kavin", age=22, department=d2)

    session.add_all([s1, s2, s3])
    session.commit()

    c1 = Course(course_name="Python", student=s1)
    c2 = Course(course_name="Machine Learning", student=s2)
    c3 = Course(course_name="Data Science", student=s3)

    session.add_all([c1, c2, c3])
    session.commit()


print("\nCOLLEGE DATABASE MANAGEMENT SYSTEM")
print("----------------------------------")


# Display all students
print("\n1. ALL STUDENTS")

students = session.query(Student).all()

for student in students:
    print(student.student_id, student.name, student.age)


# JOIN 1 - Students and Departments
print("\n2. STUDENT AND DEPARTMENT JOIN")

result = session.query(
    Student.name,
    Department.department_name
).join(
    Department,
    Student.department_id == Department.department_id
).all()

for row in result:
    print("Student:", row.name,
          "| Department:", row.department_name)


# JOIN 2 - Students and Courses
print("\n3. STUDENT AND COURSE JOIN")

result = session.query(
    Student.name,
    Course.course_name
).join(
    Course,
    Student.student_id == Course.student_id
).all()

for row in result:
    print("Student:", row.name,
          "| Course:", row.course_name)


# JOIN 3 - All three tables
print("\n4. THREE TABLE JOIN")

result = session.query(
    Student.name,
    Department.department_name,
    Course.course_name
).join(
    Department,
    Student.department_id == Department.department_id
).join(
    Course,
    Student.student_id == Course.student_id
).all()

for row in result:
    print(
        "Name:", row.name,
        "| Department:", row.department_name,
        "| Course:", row.course_name
    )


print("\nDatabase and JOIN operations completed successfully!")

session.close()
