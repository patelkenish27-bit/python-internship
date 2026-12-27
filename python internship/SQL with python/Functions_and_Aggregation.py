import sqlite3

conn = sqlite3.connect("students_info.db")
c= conn.cursor()

c.execute("SELECT COUNT(*) FROM students")

result = c.fetchone()
print("Total Students:", result[0])
c.execute("SELECT AVG(marks) FROM students")
result = c.fetchone()
print("Average Marks:", result[0])

c.execute("SELECT MAX(marks), MIN(marks) FROM students")
result = c.fetchone()
print("Highest Marks:", result[0])
print("Lowest Marks:", result[1])

c.execute("""
SELECT department, AVG(marks)
FROM students
GROUP BY department
""")

for row in c.fetchall():
    print("Department:", row[0], "Average Marks:", row[1])

c.execute("""
SELECT department, AVG(marks)
FROM students
GROUP BY department
HAVING AVG(marks) > 70
""")

for row in c.fetchall():
    print("Department:", row[0], "Average Marks:", row[1])