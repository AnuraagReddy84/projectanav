"""
=====================================================================
        SCHOOL MANAGEMENT SYSTEM  -  Python + MySQL Connectivity
        CBSE Class XII  -  Computer Science Project
=====================================================================
This program shows how Python connects to MySQL and runs SQL commands:

  DDL : CREATE DATABASE, CREATE TABLE
  DML : INSERT, UPDATE, DELETE
  DQL : SELECT (with WHERE, ORDER BY, JOIN, GROUP BY)

Tables used (in database SCHOOL):
  1. CLASS_INFO  (class_id, class_name, section, class_teacher)
  2. STUDENT     (roll_no, name, gender, dob, class_id, city)
  3. MARKS       (mark_id, roll_no, subject, marks)

Module needed :  pip install mysql-connector-python
=====================================================================
"""

import mysql.connector as sqltor

# ------------------------------------------------------------------
# Change these values to match YOUR MySQL installation
# ------------------------------------------------------------------
HOST = "localhost"
USER = "root"
PASSWORD = "anuraag0804"          # <-- put your MySQL password here
DB_NAME = "school"


# ==================================================================
# 1. CONNECTION FUNCTIONS
# ==================================================================
def connect_server():
    """Connect to the MySQL server (without selecting a database)."""
    con = sqltor.connect(host=HOST, user=USER, passwd=PASSWORD)
    if con.is_connected():
        print("Connected to MySQL server successfully.")
    return con


def connect_db():
    """Connect to MySQL and select the SCHOOL database."""
    con = sqltor.connect(host=HOST, user=USER, passwd=PASSWORD,
                         database=DB_NAME)
    return con


# ==================================================================
# 2. CREATE DATABASE AND TABLES  (DDL commands)
# ==================================================================
def create_database():
    con = connect_server()
    cur = con.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS " + DB_NAME)
    print("Database '" + DB_NAME + "' created (or already exists).")
    cur.execute("SHOW DATABASES")
    print("Databases on this server:")
    for row in cur.fetchall():
        print("   ", row[0])
    con.close()


def create_tables():
    con = connect_db()
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS class_info (
            class_id      INT PRIMARY KEY,
            class_name    VARCHAR(10) NOT NULL,
            section       CHAR(1)     NOT NULL,
            class_teacher VARCHAR(30)
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS student (
            roll_no   INT PRIMARY KEY,
            name      VARCHAR(30) NOT NULL,
            gender    CHAR(1),
            dob       DATE,
            class_id  INT,
            city      VARCHAR(20),
            FOREIGN KEY (class_id) REFERENCES class_info(class_id)
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS marks (
            mark_id  INT PRIMARY KEY AUTO_INCREMENT,
            roll_no  INT,
            subject  VARCHAR(20) NOT NULL,
            marks    INT CHECK (marks BETWEEN 0 AND 100),
            FOREIGN KEY (roll_no) REFERENCES student(roll_no)
                ON DELETE CASCADE
        )
    """)

    con.commit()
    print("Tables CLASS_INFO, STUDENT and MARKS created.")

    cur.execute("SHOW TABLES")
    print("Tables in database:")
    for row in cur.fetchall():
        print("   ", row[0])
    con.close()


def describe_table():
    tname = input("Enter table name (class_info / student / marks): ").strip()
    if tname not in ("class_info", "student", "marks"):
        print("Invalid table name.")
        return
    con = connect_db()
    cur = con.cursor()
    cur.execute("DESC " + tname)
    print("\n%-15s %-15s %-6s %-5s" % ("Field", "Type", "Null", "Key"))
    print("-" * 45)
    for row in cur.fetchall():
        print("%-15s %-15s %-6s %-5s" % (row[0], row[1], row[2], row[3]))
    con.close()


# ==================================================================
# 3. INSERT SAMPLE DATA  (INSERT using executemany)
# ==================================================================
def insert_sample_data():
    con = connect_db()
    cur = con.cursor()

    classes = [
        (1, "XII", "A", "Mrs. Sharma"),
        (2, "XII", "B", "Mr. Verma"),
        (3, "XI",  "A", "Ms. Iyer"),
    ]
    students = [
        (101, "Aarav Mehta",  "M", "2008-04-12", 1, "Delhi"),
        (102, "Diya Kapoor",  "F", "2008-07-25", 1, "Noida"),
        (103, "Rohan Gupta",  "M", "2008-01-30", 2, "Delhi"),
        (104, "Ananya Singh", "F", "2008-11-05", 2, "Gurugram"),
        (105, "Kabir Khan",   "M", "2009-03-18", 3, "Faridabad"),
    ]
    marks = [
        (101, "Physics", 88), (101, "Chemistry", 76), (101, "Computer Science", 95),
        (102, "Physics", 91), (102, "Chemistry", 85), (102, "Computer Science", 89),
        (103, "Physics", 67), (103, "Chemistry", 72), (103, "Computer Science", 80),
        (104, "Physics", 79), (104, "Chemistry", 94), (104, "Computer Science", 92),
        (105, "Physics", 58), (105, "Chemistry", 64), (105, "Computer Science", 70),
    ]

    try:
        cur.executemany("INSERT INTO class_info VALUES (%s, %s, %s, %s)", classes)
        cur.executemany("INSERT INTO student VALUES (%s, %s, %s, %s, %s, %s)",
                        students)
        cur.executemany("INSERT INTO marks (roll_no, subject, marks) "
                        "VALUES (%s, %s, %s)", marks)
        con.commit()
        print("Sample data inserted successfully.")
    except sqltor.Error as e:
        con.rollback()
        print("Could not insert sample data (maybe already inserted).")
        print("Error:", e)
    con.close()


# ==================================================================
# 4. INSERT A NEW RECORD  (user input + parameterised query)
# ==================================================================
def add_student():
    con = connect_db()
    cur = con.cursor()
    try:
        roll = int(input("Roll No       : "))
        name = input("Name          : ")
        gender = input("Gender (M/F)  : ").upper()
        dob = input("DOB (YYYY-MM-DD): ")
        cid = int(input("Class ID (1/2/3): "))
        city = input("City          : ")

        query = "INSERT INTO student VALUES (%s, %s, %s, %s, %s, %s)"
        cur.execute(query, (roll, name, gender, dob, cid, city))
        con.commit()
        print(cur.rowcount, "record inserted.")
    except ValueError:
        print("Roll No and Class ID must be numbers.")
    except sqltor.Error as e:
        print("Error:", e)
    con.close()


def add_marks():
    con = connect_db()
    cur = con.cursor()
    try:
        roll = int(input("Roll No : "))
        subject = input("Subject : ")
        m = int(input("Marks   : "))
        cur.execute("INSERT INTO marks (roll_no, subject, marks) "
                    "VALUES (%s, %s, %s)", (roll, subject, m))
        con.commit()
        print(cur.rowcount, "record inserted.")
    except ValueError:
        print("Roll No and Marks must be numbers.")
    except sqltor.Error as e:
        print("Error:", e)
    con.close()


# ==================================================================
# 5. DISPLAY / SEARCH RECORDS  (SELECT)
# ==================================================================
def show_students():
    con = connect_db()
    cur = con.cursor()
    cur.execute("SELECT * FROM student ORDER BY roll_no")
    data = cur.fetchall()
    print("\n%-8s %-15s %-6s %-12s %-8s %-10s"
          % ("RollNo", "Name", "Gender", "DOB", "ClassID", "City"))
    print("-" * 65)
    for r in data:
        print("%-8s %-15s %-6s %-12s %-8s %-10s"
              % (r[0], r[1], r[2], r[3], r[4], r[5]))
    print("Total records:", cur.rowcount)
    con.close()


def search_student():
    con = connect_db()
    cur = con.cursor()
    try:
        roll = int(input("Enter Roll No to search: "))
    except ValueError:
        print("Please enter a number.")
        con.close()
        return
    cur.execute("SELECT * FROM student WHERE roll_no = %s", (roll,)) 
    row = cur.fetchone()
    if row is None:
        print("No student found with Roll No", roll)
    else:
        print("Roll No :", row[0])
        print("Name    :", row[1])
        print("Gender  :", row[2])
        print("DOB     :", row[3])
        print("ClassID :", row[4])
        print("City    :", row[5])
    con.close()


def report_card():
    """JOIN of STUDENT, CLASS_INFO and MARKS for one student."""
    con = connect_db()
    cur = con.cursor()
    try:
        roll = int(input("Enter Roll No: "))
    except ValueError:
        print("Please enter a number.")
        con.close()
        return
    cur.execute("""
        SELECT s.name, c.class_name, c.section, m.subject, m.marks
        FROM student s, class_info c, marks m
        WHERE s.class_id = c.class_id
          AND s.roll_no  = m.roll_no
          AND s.roll_no  = %s
    """, (roll,))
    rows = cur.fetchall()
    if not rows:
        print("No marks found for Roll No", roll)
    else:
        print("\nREPORT CARD")
        print("Name :", rows[0][0], "   Class :", rows[0][1] + "-" + rows[0][2])
        print("-" * 32)
        total = 0
        for r in rows:
            print("%-20s %5d" % (r[3], r[4]))
            total += r[4]
        print("-" * 32)
        print("%-20s %5d" % ("Total", total))
        print("%-20s %5.2f" % ("Percentage", total / len(rows)))
    con.close()


def class_wise_summary():
    """GROUP BY with aggregate functions."""
    con = connect_db()
    cur = con.cursor()
    cur.execute("""
        SELECT c.class_name, c.section, COUNT(DISTINCT s.roll_no),
               ROUND(AVG(m.marks), 2), MAX(m.marks)
        FROM class_info c
        JOIN student s ON c.class_id = s.class_id
        JOIN marks   m ON s.roll_no  = m.roll_no
        GROUP BY c.class_id, c.class_name, c.section
        ORDER BY c.class_id
    """)
    print("\n%-8s %-8s %-10s %-10s %-8s"
          % ("Class", "Section", "Students", "AvgMarks", "Highest"))
    print("-" * 48)
    for r in cur.fetchall():
        print("%-8s %-8s %-10s %-10s %-8s" % r)
    con.close()


# ==================================================================
# 6. UPDATE RECORDS
# ==================================================================
def update_city():
    con = connect_db()
    cur = con.cursor()
    try:
        roll = int(input("Enter Roll No: "))
        cur.execute("SELECT * FROM student WHERE roll_no = %s", (roll,))
        if cur.fetchone() is None:
            print("No student found with Roll No", roll)
        else:
            city = input("Enter new city: ")
            cur.execute("UPDATE student SET city = %s WHERE roll_no = %s",
                        (city, roll))
            con.commit()
            print("Record updated.")
    except ValueError:
        print("Please enter a number for Roll No.")
    con.close()


def update_marks():
    con = connect_db()
    cur = con.cursor()
    try:
        roll = int(input("Enter Roll No : "))
        subject = input("Enter Subject : ")
        cur.execute("SELECT marks FROM marks WHERE roll_no = %s "
                    "AND subject = %s", (roll, subject))
        row = cur.fetchone()
        if row is None:
            print("No matching record found.")
        else:
            print("Current marks:", row[0])
            m = int(input("Enter new marks: "))
            cur.execute("UPDATE marks SET marks = %s "
                        "WHERE roll_no = %s AND subject = %s",
                        (m, roll, subject))
            con.commit()
            print("Record updated.")
    except ValueError:
        print("Roll No and Marks must be numbers.")
    except sqltor.Error as e:
        print("Error:", e)
    con.close()


def give_grace_marks():
    """UPDATE many rows at once with a condition."""
    con = connect_db()
    cur = con.cursor()
    cur.execute("UPDATE marks SET marks = marks + 5 WHERE marks < 65")
    con.commit()
    print("Grace of 5 marks given.", cur.rowcount, "record(s) updated.")
    con.close()


# ==================================================================
# 7. DELETE RECORDS
# ==================================================================
def delete_student():
    con = connect_db()
    cur = con.cursor()
    try:
        roll = int(input("Enter Roll No to delete: "))
    except ValueError:
        print("Please enter a number.")
        con.close()
        return
    sure = input("Are you sure? (y/n): ").lower()
    if sure == "y":
        # Marks are removed automatically because of ON DELETE CASCADE
        cur.execute("DELETE FROM student WHERE roll_no = %s", (roll,))
        con.commit()
        if cur.rowcount == 0:
            print("No student found with Roll No", roll)
        else:
            print(cur.rowcount, "student deleted (with their marks).")
    else:
        print("Delete cancelled.")
    con.close()


def delete_marks_of_subject():
    con = connect_db()
    cur = con.cursor()
    subject = input("Enter subject whose marks are to be deleted: ")
    cur.execute("DELETE FROM marks WHERE subject = %s", (subject,))
    con.commit()
    print(cur.rowcount, "record(s) deleted.")
    con.close()


# ==================================================================
# 8. DROP DATABASE  (to start again)
# ==================================================================
def drop_database():
    sure = input("This will delete the whole database. Continue? (y/n): ")
    if sure.lower() == "y":
        con = connect_server()
        cur = con.cursor()
        cur.execute("DROP DATABASE IF EXISTS " + DB_NAME)
        print("Database dropped.")
        con.close()


# ==================================================================
# 9. MAIN MENU
# ==================================================================
def main():
    while True:
        print("\n" + "=" * 45)
        print("        SCHOOL MANAGEMENT SYSTEM")
        print("=" * 45)
        print(" 1. Create Database")
        print(" 2. Create Tables")
        print(" 3. Describe a Table")
        print(" 4. Insert Sample Data")
        print(" 5. Add New Student")
        print(" 6. Add Marks")
        print(" 7. Show All Students")
        print(" 8. Search Student by Roll No")
        print(" 9. Report Card of a Student")
        print("10. Class-wise Summary")
        print("11. Update City of a Student")
        print("12. Update Marks of a Student")
        print("13. Give Grace Marks (marks < 65)")
        print("14. Delete a Student")
        print("15. Delete Marks of a Subject")
        print("16. Drop Database")
        print(" 0. Exit")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                create_database()
            elif choice == "2":
                create_tables()
            elif choice == "3":
                describe_table()
            elif choice == "4":
                insert_sample_data()
            elif choice == "5":
                add_student()
            elif choice == "6":
                add_marks()
            elif choice == "7":
                show_students()
            elif choice == "8":
                search_student()
            elif choice == "9":
                report_card()
            elif choice == "10":
                class_wise_summary()
            elif choice == "11":
                update_city()
            elif choice == "12":
                update_marks()
            elif choice == "13":
                give_grace_marks()
            elif choice == "14":
                delete_student()
            elif choice == "15":
                delete_marks_of_subject()
            elif choice == "16":
                drop_database()
            elif choice == "0":
                print("Thank you! Exiting...")
                break
            else:
                print("Invalid choice, try again.")
        except sqltor.Error as e:
            print("MySQL Error:", e)
            print("Tip: run options 1, 2 and 4 first.")


if __name__ == "__main__":
    main()
