-- Cleanup: Remove only unwanted users, KEEP alisova.a and resp_v6 (and their tests)
-- Run on production PostgreSQL

BEGIN;

-- Delete audit_log for unwanted users
DELETE FROM audit_log WHERE user_id IN (
    SELECT id FROM users WHERE login IN (
        'student', 'demo_0001', 'demo_0002',
        'resp_k7', 'resp_m4', 'resp_p9', 'resp_w2', 'resp_z8', 'resp_x1', 'resp_y3', 'resp_q5', 'resp_n0'
    )
);

-- Delete user_roles for unwanted users
DELETE FROM user_roles WHERE user_id IN (
    SELECT id FROM users WHERE login IN (
        'student', 'demo_0001', 'demo_0002',
        'resp_k7', 'resp_m4', 'resp_p9', 'resp_w2', 'resp_z8', 'resp_x1', 'resp_y3', 'resp_q5', 'resp_n0'
    )
);

-- Delete unwanted users (KEEP alisova.a and resp_v6!)
DELETE FROM users WHERE login IN (
    'student', 'demo_0001', 'demo_0002',
    'resp_k7', 'resp_m4', 'resp_p9', 'resp_w2', 'resp_z8', 'resp_x1', 'resp_y3', 'resp_q5', 'resp_n0'
);

-- Rename methodist
UPDATE users SET full_name = 'Методист' WHERE login = 'methodist';

COMMIT;

SELECT login, full_name FROM users ORDER BY login;