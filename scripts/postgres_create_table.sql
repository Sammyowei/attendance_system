CREATE DATABASE attendance_db;
\c attendance_db;

CREATE TABLE IF NOT EXISTS students (
    student_id VARCHAR(80) PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    matric_no VARCHAR(50) UNIQUE NOT NULL,
    student_class VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_students_class ON students(student_class);
CREATE INDEX IF NOT EXISTS idx_students_matric ON students(matric_no);

CREATE TABLE IF NOT EXISTS attendance (
    id BIGSERIAL PRIMARY KEY,
    student_id VARCHAR(80) NOT NULL REFERENCES students(student_id) ON DELETE CASCADE,
    date DATE NOT NULL,
    time TIME NOT NULL,
    course_code VARCHAR(50),
    status VARCHAR(20) DEFAULT 'Present',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_attendance_student ON attendance(student_id);
CREATE INDEX IF NOT EXISTS idx_attendance_date ON attendance(date);
CREATE INDEX IF NOT EXISTS idx_attendance_course ON attendance(course_code);
CREATE INDEX IF NOT EXISTS idx_attendance_student_date ON attendance(student_id, date);
