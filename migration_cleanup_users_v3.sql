-- Cleanup: Remove alisova.a and resp_v6 users and their data
-- Run on production PostgreSQL

BEGIN;

-- Delete audit_log entries for these users
DELETE FROM audit_log WHERE user_id IN (
    SELECT id FROM users WHERE login IN ('alisova.a', 'resp_v6')
);

-- Delete scale_dependencies for their test versions
DELETE FROM scale_dependencies WHERE component_scale_id IN (
    SELECT id FROM scales WHERE version_id IN (
        SELECT id FROM test_versions WHERE created_by IN (
            SELECT id FROM users WHERE login IN ('alisova.a', 'resp_v6')
        )
    )
);

-- Delete scales for their test versions
DELETE FROM scales WHERE version_id IN (
    SELECT id FROM test_versions WHERE created_by IN (
        SELECT id FROM users WHERE login IN ('alisova.a', 'resp_v6')
    )
);

-- Delete sequence_items for their tests
DELETE FROM sequence_items WHERE test_id IN (
    SELECT id FROM tests WHERE created_by IN (
        SELECT id FROM users WHERE login IN ('alisova.a', 'resp_v6')
    )
);

-- Delete test_versions created by them
DELETE FROM test_versions WHERE created_by IN (
    SELECT id FROM users WHERE login IN ('alisova.a', 'resp_v6')
);

-- Delete tests created by them
DELETE FROM tests WHERE created_by IN (
    SELECT id FROM users WHERE login IN ('alisova.a', 'resp_v6')
);

-- Delete audit_log again (cleanup)
DELETE FROM audit_log WHERE user_id IN (
    SELECT id FROM users WHERE login IN ('alisova.a', 'resp_v6')
);

-- Delete users
DELETE FROM users WHERE login IN ('alisova.a', 'resp_v6');

-- Delete user_roles
DELETE FROM user_roles WHERE user_id IN (
    SELECT id FROM users WHERE login IN ('alisova.a', 'resp_v6')
);

-- Update methodist name
UPDATE users SET full_name = 'Методист' WHERE login = 'methodist';

COMMIT;

SELECT login, full_name FROM users ORDER BY login;