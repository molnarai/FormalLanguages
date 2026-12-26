-- Small running example for PostgreSQL. Drops and recreates schema "uni".
DROP SCHEMA IF EXISTS uni CASCADE;
CREATE SCHEMA uni;
SET search_path = uni, public;

CREATE TABLE instructor (
    instructor_id integer PRIMARY KEY,
    name          text NOT NULL,
    dept          text NOT NULL
);
CREATE TABLE student (
    student_id integer PRIMARY KEY,
    name       text NOT NULL,
    email      text UNIQUE,
    program    text NOT NULL,
    start_year integer NOT NULL CHECK (start_year >= 2000)
);
CREATE TABLE course (
    course_id     text PRIMARY KEY,
    title         text NOT NULL,
    credits       integer NOT NULL CHECK (credits BETWEEN 1 AND 6),
    dept          text NOT NULL,
    instructor_id integer REFERENCES instructor
);
CREATE TABLE prerequisite (
    course_id text REFERENCES course ON DELETE CASCADE,
    prereq_id text REFERENCES course ON DELETE CASCADE,
    PRIMARY KEY (course_id, prereq_id),
    CHECK (course_id <> prereq_id)
);
CREATE TABLE enrollment (
    student_id integer REFERENCES student ON DELETE CASCADE,
    course_id  text    REFERENCES course,
    term       text NOT NULL,
    grade      numeric(2,1) CHECK (grade BETWEEN 0 AND 4),
    PRIMARY KEY (student_id, course_id, term)
);

COPY instructor   FROM '/data/instructors.csv'   WITH (FORMAT csv, HEADER);
COPY student      FROM '/data/students.csv'      WITH (FORMAT csv, HEADER);
COPY course       FROM '/data/courses.csv'       WITH (FORMAT csv, HEADER);
COPY prerequisite FROM '/data/prerequisites.csv' WITH (FORMAT csv, HEADER);
COPY enrollment   FROM '/data/enrollments.csv'   WITH (FORMAT csv, HEADER);
ANALYZE;
