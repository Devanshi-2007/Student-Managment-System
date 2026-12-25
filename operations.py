
from database import connect_db

def add_student():
    connection = connect_db()

    if connection is None:
        return

    cursor = connection.cursor()

    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    course = input("Enter course: ")
    email = input("Enter email: ")
    phone = input("Enter phone number: ")

    query = """
    INSERT INTO students (name, age, course, email, phone)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (name, age, course, email, phone)

    cursor.execute(query, values)
    connection.commit()

    print("Student added successfully!")

    cursor.close()
    connection.close()


def view_students():
    connection = connect_db()

    if connection is None:
        return

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    if not students:
        print("No students found!")
    else:
        print("\n--- Student Records ---")

        for student in students:
            print("----------------------")
            print("ID:", student[0])
            print("Name:", student[1])
            print("Age:", student[2])
            print("Course:", student[3])
            print("Email:", student[4])
            print("Phone:", student[5])

    cursor.close()
    connection.close()


def search_student():
    connection = connect_db()

    if connection is None:
        return

    cursor = connection.cursor()

    student_id = int(input("Enter Student ID to search: "))

    query = "SELECT * FROM students WHERE id = %s"

    cursor.execute(query, (student_id,))

    student = cursor.fetchone()

    if student:
        print("\n--- Student Found ---")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Age:", student[2])
        print("Course:", student[3])
        print("Email:", student[4])
        print("Phone:", student[5])
    else:
        print("Student not found!")

    cursor.close()
    connection.close()


def update_student():
    connection = connect_db()

    if connection is None:
        return

    cursor = connection.cursor()

    student_id = int(input("Enter Student ID to update: "))

    cursor.execute(
        "SELECT * FROM students WHERE id = %s",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("\nCurrent Student Details:")
        print("Name:", student[1])
        print("Age:", student[2])
        print("Course:", student[3])
        print("Email:", student[4])
        print("Phone:", student[5])

        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        course = input("Enter new course: ")
        email = input("Enter new email: ")
        phone = input("Enter new phone: ")

        query = """
        UPDATE students
        SET name = %s, age = %s, course = %s,
            email = %s, phone = %s
        WHERE id = %s
        """

        values = (name, age, course, email, phone, student_id)

        cursor.execute(query, values)
        connection.commit()

        print("Student details updated successfully!")

    else:
        print("Student not found!")

    cursor.close()
    connection.close()


def delete_student():
    connection = connect_db()

    if connection is None:
        return

    cursor = connection.cursor()

    student_id = int(input("Enter Student ID to delete: "))

    cursor.execute(
        "SELECT * FROM students WHERE id = %s",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("Student Name:", student[1])

        confirm = input("Are you sure you want to delete? (yes/no): ")

        if confirm.lower() == "yes":
            cursor.execute(
                "DELETE FROM students WHERE id = %s",
                (student_id,)
            )

            connection.commit()
            print("Student deleted successfully!")
        else:
            print("Deletion cancelled!")

    else:
        print("Student not found!")

    cursor.close()
    connection.close()