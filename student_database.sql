-- Student Database Management and Analysis
-- SQL Dialect: MySQL 8.0+

CREATE DATABASE IF NOT EXISTS student_management;
USE student_management;

DROP TABLE IF EXISTS enrollments;
DROP TABLE IF EXISTS courses;
DROP TABLE IF EXISTS students;

CREATE TABLE students (
    student_id INT PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    department VARCHAR(50) NOT NULL,
    year_of_study INT NOT NULL,
    email VARCHAR(120) UNIQUE
);

CREATE TABLE courses (
    course_id INT PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL,
    credits INT NOT NULL
);

CREATE TABLE enrollments (
    enrollment_id INT PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    marks DECIMAL(5,2),
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
);

INSERT INTO students VALUES
(1, 'Arun Kumar', 'Mechatronics', 3, 'arun@example.com'),
(2, 'Priya S', 'Computer Science', 3, 'priya@example.com'),
(3, 'Karthik R', 'Mechanical', 4, 'karthik@example.com'),
(4, 'Divya M', 'Mechatronics', 4, 'divya@example.com'),
(5, 'Rahul P', 'Electrical', 2, 'rahul@example.com');

INSERT INTO courses VALUES
(101, 'Database Management Systems', 4),
(102, 'Python Programming', 3),
(103, 'Industrial Automation', 4),
(104, 'Data Structures', 3);

INSERT INTO enrollments VALUES
(1, 1, 101, 85),
(2, 1, 103, 90),
(3, 2, 101, 88),
(4, 2, 104, 79),
(5, 3, 103, 82),
(6, 4, 101, 92),
(7, 4, 102, 87),
(8, 5, 102, 76);

-- 1. Display all students
SELECT * FROM students;

-- 2. Find students from the Mechatronics department
SELECT student_id, student_name, year_of_study
FROM students
WHERE department = 'Mechatronics';

-- 3. Display student names with their course names and marks
SELECT s.student_name, c.course_name, e.marks
FROM enrollments e
JOIN students s ON e.student_id = s.student_id
JOIN courses c ON e.course_id = c.course_id
ORDER BY s.student_name;

-- 4. Calculate the average marks for each course
SELECT c.course_name, ROUND(AVG(e.marks), 2) AS average_marks
FROM courses c
JOIN enrollments e ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name;

-- 5. Find students scoring above 85
SELECT s.student_name, c.course_name, e.marks
FROM enrollments e
JOIN students s ON e.student_id = s.student_id
JOIN courses c ON e.course_id = c.course_id
WHERE e.marks > 85;

-- 6. Count students in each department
SELECT department, COUNT(*) AS student_count
FROM students
GROUP BY department;

-- 7. Find the highest mark in each course
SELECT c.course_name, MAX(e.marks) AS highest_mark
FROM courses c
JOIN enrollments e ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name;

-- 8. Find students who are not enrolled in any course
SELECT s.student_id, s.student_name
FROM students s
LEFT JOIN enrollments e ON s.student_id = e.student_id
WHERE e.enrollment_id IS NULL;

-- 9. Find students whose marks are above the overall average
SELECT s.student_name, c.course_name, e.marks
FROM enrollments e
JOIN students s ON e.student_id = s.student_id
JOIN courses c ON e.course_id = c.course_id
WHERE e.marks > (SELECT AVG(marks) FROM enrollments);

-- 10. Update a student's department (example)
-- UPDATE students
-- SET department = 'Mechatronics'
-- WHERE student_id = 5;
