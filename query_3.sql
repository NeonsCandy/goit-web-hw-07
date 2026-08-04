SELECT gr.name AS group_name, ROUND(AVG(g.grade), 2) AS avg_grade
FROM groups gr
JOIN students s ON gr.id = s.group_id
JOIN grades g ON s.id = g.student_id
WHERE g.subject_id = 1
GROUP BY gr.name;