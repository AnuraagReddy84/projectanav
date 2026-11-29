# School Management System: Python–MySQL Connectivity
**CBSE Class XII Computer Science Project**

## Aim
To write a Python program that connects to MySQL and:
- creates a database and tables (DDL)
- inserts, updates and deletes records (DML)
- displays records with SELECT, WHERE, ORDER BY, JOIN and GROUP BY

## Software Required
- Python 3.x
- MySQL Server 8.x
- The `mysql-connector-python` module:
  ```
  pip install mysql-connector-python
  ```

## How to Run
1. Start MySQL Server.
2. Open `school_management.py` and set `PASSWORD` to your MySQL root password.
3. Run: `python school_management.py`
4. Choose these options from the menu, in this order, the first time:
   **1** (Create Database) → **2** (Create Tables) → **4** (Insert Sample Data)
5. Try the other options: show, search, update, delete.

## Database Design (database: `school`)

**CLASS_INFO**
| Column | Type | Constraint |
|---|---|---|
| class_id | INT | PRIMARY KEY |
| class_name | VARCHAR(10) | NOT NULL |
| section | CHAR(1) | NOT NULL |
| class_teacher | VARCHAR(30) | |

**STUDENT**
| Column | Type | Constraint |
|---|---|---|
| roll_no | INT | PRIMARY KEY |
| name | VARCHAR(30) | NOT NULL |
| gender | CHAR(1) | |
| dob | DATE | |
| class_id | INT | FOREIGN KEY → class_info |
| city | VARCHAR(20) | |

**MARKS**
| Column | Type | Constraint |
|---|---|---|
| mark_id | INT | PRIMARY KEY, AUTO_INCREMENT |
| roll_no | INT | FOREIGN KEY → student (ON DELETE CASCADE) |
| subject | VARCHAR(20) | NOT NULL |
| marks | INT | CHECK 0–100 |

## SQL Commands Used
| Menu | SQL |
|---|---|
| 1 | `CREATE DATABASE IF NOT EXISTS school` , `SHOW DATABASES` |
| 2 | `CREATE TABLE ...` , `SHOW TABLES` |
| 3 | `DESC table_name` |
| 4–6 | `INSERT INTO ... VALUES (...)` (`executemany` for many rows) |
| 7 | `SELECT * FROM student ORDER BY roll_no` |
| 8 | `SELECT * FROM student WHERE roll_no = %s` |
| 9 | Equi-join of STUDENT, CLASS_INFO, MARKS |
| 10 | `JOIN` + `GROUP BY` with `COUNT`, `AVG`, `MAX` |
| 11–13 | `UPDATE ... SET ... WHERE ...` |
| 14–15 | `DELETE FROM ... WHERE ...` |
| 16 | `DROP DATABASE school` |

## Python–MySQL Concepts Shown
- `mysql.connector.connect()` and `is_connected()`
- `cursor()`, `execute()`, `executemany()`
- `fetchall()`, `fetchone()`, `rowcount`
- `commit()` after INSERT/UPDATE/DELETE, `rollback()` on error
- Parameterised queries with `%s` placeholders, which are safer than string formatting
- `close()` to close the connection
- Exception handling with `mysql.connector.Error`
