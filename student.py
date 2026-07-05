from database import conn, cursor


def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    department = input("Enter Department: ")
    marks = float(input("Enter Marks: "))

    sql = """
    INSERT INTO students(name, age, department, marks)
    VALUES(%s,%s,%s,%s)
    """

    values = (name, age, department, marks)

    cursor.execute(sql, values)
    conn.commit()

    print("Student Added Successfully!")


def view_students():
    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    if len(students) == 0:
        print("No Records Found")
    else:
        print("\n------ Student List ------")
        for student in students:
            print(student)


def search_student():
    sid = int(input("Enter Student ID: "))

    cursor.execute(
        "SELECT * FROM students WHERE id=%s",
        (sid,)
    )

    student = cursor.fetchone()

    if student:
        print("\nStudent Found")
        print(student)
    else:
        print("Student Not Found")


def update_student():
    sid = int(input("Enter Student ID: "))
    new_marks = float(input("Enter New Marks: "))

    cursor.execute(
        "UPDATE students SET marks=%s WHERE id=%s",
        (new_marks, sid)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Student Updated Successfully!")
    else:
        print("Student Not Found")


def delete_student():
    sid = int(input("Enter Student ID: "))

    cursor.execute(
        "DELETE FROM students WHERE id=%s",
        (sid,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Student Deleted Successfully!")
    else:
        print("Student Not Found")