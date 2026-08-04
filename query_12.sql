SELECT s.name AS student_name, g.grade, g.date_received
FROM grades g
JOIN students s ON g.student_id = s.id
WHERE s.group_id = 1 AND g.subject_id = 1
  AND g.date_received = (
      SELECT MAX(g2.date_received)
      FROM grades g2
      JOIN students s2 ON g2.student_id = s2.id
      WHERE s2.group_id = 1 AND g2.subject_id = 1
  );