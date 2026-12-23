
import sqlite3
from database import create_table, connect_db


# Add a new student
def add_student():
    print("\n--- ADD STUDENT ---")

    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    try:
        age = int(input("Enter age: "))
        if age <= 0 or age > 120:
            print("Enter a valid age.")
            return

        course = input("Enter course: ").strip()
        email = input("Enter email: ").strip()

        obtained = float(input("Enter obtained marks: "))
        total = float(input("Enter total marks: "))

        if not course or not email:
            print("Course and email cannot be empty.")
            return

        if total <= 0 or obtained < 0 or obtained > total:
            print("Invalid marks. Please check your values.")
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO students
            (name, age, course, email, obtained_marks, total_marks)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, age, course, email, obtained, total))

        conn.commit()
        conn.close()

        print("Student added successfully!")

    except ValueError:
        print("Please enter valid numeric values.")

    except sqlite3.IntegrityError:
        print("This email is already registered.")

    except sqlite3.Error as error:
        print("Database error:", error)


# Display all students
def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    conn.close()

    print("\n--- STUDENT RECORDS ---")

    if not records:
        print("No student records found.")
        return

    for student in records:
        percentage = (
            student[5] / student[6]
        ) * 100

        print("\nStudent ID:", student[0])
        print("Name:", student[1])
        print("Age:", student[2])
        print("Course:", student[3])
        print("Email:", student[4])
        print("Percentage:", round(percentage, 2), "%")


# Search students
def search_student():
    print("\n--- SEARCH STUDENT ---")

    keyword = input("Enter student ID or name: ").strip()

    if not keyword:
        print("Search value cannot be empty.")
        return

    conn = connect_db()
    cursor = conn.cursor()

    if keyword.isdigit():
        cursor.execute(
            "SELECT * FROM students WHERE id = ?",
            (int(keyword),)
        )
    else:
        cursor.execute(
            "SELECT * FROM students WHERE name LIKE ?",
            ('%' + keyword + '%',)
        )

    records = cursor.fetchall()
    conn.close()

    if records:
        for student in records:
            percentage = student[5] / student[6] * 100
            print("\nID:", student[0])
            print("Name:", student[1])
            print("Course:", student[3])
            print("Email:", student[4])
            print("Percentage:", round(percentage, 2), "%")
    else:
        print("Student not found.")


# Update student details
def update_student():
    print("\n--- UPDATE STUDENT ---")

    try:
        student_id = int(input("Enter student ID: "))

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        )

        student = cursor.fetchone()

        if student is None:
            print("Student not found.")
            conn.close()
            return

        print("Leave a field blank to keep its old value.")

        name = input(f"Name [{student[1]}]: ").strip() or student[1]

        age_input = input(f"Age [{student[2]}]: ").strip()
        age = int(age_input) if age_input else student[2]

        course = input(f"Course [{student[3]}]: ").strip() or student[3]

        email = input(f"Email [{student[4]}]: ").strip() or student[4]

        obtained_input = input(
            f"Obtained marks [{student[5]}]: "
        ).strip()

        obtained = (
            float(obtained_input)
            if obtained_input else student[5]
        )

        total_input = input(
            f"Total marks [{student[6]}]: "
        ).strip()

        total = float(total_input) if total_input else student[6]

        if age <= 0 or age > 120:
            print("Invalid age.")
            conn.close()
            return

        if total <= 0 or obtained < 0 or obtained > total:
            print("Invalid marks.")
            conn.close()
            return

        cursor.execute("""
            UPDATE students
            SET name = ?, age = ?, course = ?, email = ?,
                obtained_marks = ?, total_marks = ?
            WHERE id = ?
        """, (
            name, age, course, email,
            obtained, total, student_id
        ))

        conn.commit()
        conn.close()

        print("Student updated successfully!")

    except ValueError:
        print("Invalid numeric input.")

    except sqlite3.IntegrityError:
        print("That email belongs to another student.")

    except sqlite3.Error as error:
        print("Database error:", error)


# Delete student
def delete_student():
    print("\n--- DELETE STUDENT ---")

    try:
        student_id = int(input("Enter student ID: "))

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT name FROM students WHERE id = ?",
            (student_id,)
        )

        student = cursor.fetchone()

        if student is None:
            print("Student not found.")
        else:
            confirm = input(
                f"Delete {student[0]}? (yes/no): "
            ).strip().lower()

            if confirm == "yes":
                cursor.execute(
                    "DELETE FROM students WHERE id = ?",
                    (student_id,)
                )
                conn.commit()
                print("Student deleted successfully!")
            else:
                print("Deletion cancelled.")

        conn.close()

    except ValueError:
        print("Enter a valid student ID.")

    except sqlite3.Error as error:
        print("Database error:", error)


# Main menu
def main():
    create_table()

    while True:
        print("\n================================")
        print(" STUDENT DATABASE MANAGEMENT")
        print("================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
