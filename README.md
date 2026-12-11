# Student Database Management and Analysis using SQL

## Overview
This project demonstrates how SQL can be used to create and manage a relational student database and retrieve useful academic information.

## Technologies
- MySQL 8.0+
- SQL

## Database design
The database contains three related tables:

1. **students** — student details, department and year of study.
2. **courses** — course names and credit values.
3. **enrollments** — student-course relationships and marks.

Primary keys identify records, while foreign keys connect the tables.

## SQL concepts demonstrated
- CREATE DATABASE and CREATE TABLE
- Primary keys and foreign keys
- INSERT and SELECT
- WHERE and ORDER BY
- INNER JOIN and LEFT JOIN
- GROUP BY and aggregate functions (COUNT, AVG, MAX)
- Subqueries
- UPDATE

## How to run
1. Install MySQL 8.0 or a compatible MySQL environment.
2. Open MySQL Workbench or the MySQL command-line client.
3. Open `student_database.sql`.
4. Execute the complete script.
5. Run the example queries and inspect the results.

## Example questions answered
- Which students belong to the Mechatronics department?
- What marks did students receive in each course?
- What is the average mark for each course?
- Who scored above 85?
- Which students are not enrolled in any course?
- Which students scored above the overall average?

## Note
The records are sample data created for demonstration and learning purposes.
