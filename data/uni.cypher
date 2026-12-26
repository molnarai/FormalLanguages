// Small running example for Neo4j. MERGE makes the script safe to run twice.
CREATE CONSTRAINT student_id IF NOT EXISTS FOR (s:Student) REQUIRE s.id IS UNIQUE;
CREATE CONSTRAINT course_id IF NOT EXISTS FOR (c:Course) REQUIRE c.id IS UNIQUE;
CREATE CONSTRAINT instructor_id IF NOT EXISTS FOR (i:Instructor) REQUIRE i.id IS UNIQUE;

LOAD CSV WITH HEADERS FROM 'file:///instructors.csv' AS row
MERGE (i:Instructor {id: toInteger(row.instructor_id)})
SET i.name = row.name, i.dept = row.dept;

LOAD CSV WITH HEADERS FROM 'file:///students.csv' AS row
MERGE (s:Student {id: toInteger(row.student_id)})
SET s.name = row.name, s.email = row.email, s.program = row.program,
    s.startYear = toInteger(row.start_year);

LOAD CSV WITH HEADERS FROM 'file:///courses.csv' AS row
MERGE (c:Course {id: row.course_id})
SET c.title = row.title, c.credits = toInteger(row.credits), c.dept = row.dept
WITH c, row WHERE row.instructor_id IS NOT NULL
MATCH (i:Instructor {id: toInteger(row.instructor_id)})
MERGE (i)-[:TEACHES]->(c);

LOAD CSV WITH HEADERS FROM 'file:///prerequisites.csv' AS row
MATCH (c:Course {id: row.course_id})
MATCH (p:Course {id: row.prereq_id})
MERGE (c)-[:REQUIRES]->(p);

LOAD CSV WITH HEADERS FROM 'file:///enrollments.csv' AS row
MATCH (s:Student {id: toInteger(row.student_id)})
MATCH (c:Course {id: row.course_id})
MERGE (s)-[e:ENROLLED_IN {term: row.term}]->(c)
SET e.grade = toFloat(row.grade);
