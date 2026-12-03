-- Cleanup: Remove student user and their data
-- Run on production PostgreSQL

BEGIN;

-- Delete audit_log entries for student
DELETE FROM audit_log WHERE user_id IN (
    SELECT id FROM users WHERE login = 'student'
);

-- Delete user_roles
DELETE FROM user_roles WHERE user_id IN (
    SELECT id FROM users WHERE login = 'student'
);

-- Delete user
DELETE FROM users WHERE login = 'student';

COMMIT;

SELECT login, full_name FROM users ORDER BY login;