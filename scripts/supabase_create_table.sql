-- On Supabase (run in SQL editor)
CREATE TABLE IF NOT EXISTS public.students (
    student_id VARCHAR(80) PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    matric_no VARCHAR(50) UNIQUE NOT NULL,
    student_class VARCHAR(50),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_students_class ON public.students(student_class);
CREATE INDEX IF NOT EXISTS idx_students_matric ON public.students(matric_no);

CREATE TABLE IF NOT EXISTS public.attendance (
    id BIGSERIAL PRIMARY KEY,
    student_id VARCHAR(80) NOT NULL REFERENCES public.students(student_id) ON DELETE CASCADE,
    date DATE NOT NULL,
    time TIME NOT NULL,
    course_code VARCHAR(50),
    status VARCHAR(20) DEFAULT 'Present',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_attendance_student ON public.attendance(student_id);
CREATE INDEX IF NOT EXISTS idx_attendance_date ON public.attendance(date);
CREATE INDEX IF NOT EXISTS idx_attendance_course ON public.attendance(course_code);
CREATE INDEX IF NOT EXISTS idx_attendance_student_date ON public.attendance(student_id, date);
