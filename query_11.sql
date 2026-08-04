SELECT ROUND(AVG(g.grade), 2) AS avg_grade
FROM grades g
JOIN subjects sub ON g.subject_id = sub.id
WHERE g.student_id = 2 AND sub.teacher_id = 2;