CREATE TABLE IF NOT EXISTS schools (
    id VARCHAR(36) PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    cct VARCHAR(10)
);

CREATE TABLE IF NOT EXISTS students (
    id VARCHAR(36) PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    curp VARCHAR(18) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    school_id VARCHAR(36) NOT NULL,
    CONSTRAINT fk_students_school FOREIGN KEY (school_id) REFERENCES schools(id)
);

CREATE TABLE IF NOT EXISTS invoices (
    id VARCHAR(36) PRIMARY KEY,
    description VARCHAR(300) NOT NULL,
    amount FLOAT NOT NULL,
    issued_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(10) NOT NULL,
    student_id VARCHAR(36) NOT NULL,
    school_id VARCHAR(36) NOT NULL,
    CONSTRAINT fk_invoices_student FOREIGN KEY (student_id) REFERENCES students(id),
    CONSTRAINT fk_invoices_school FOREIGN KEY (school_id) REFERENCES schools(id)
);

CREATE INDEX idx_invoices_status ON invoices(status);
