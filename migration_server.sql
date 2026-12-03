BEGIN;

ALTER TABLE scales ADD COLUMN IF NOT EXISTS order_num INTEGER DEFAULT 0;

CREATE INDEX IF NOT EXISTS ix_scales_version_order ON scales (version_id, order_num);

WITH numbered AS (
    SELECT id, ROW_NUMBER() OVER (PARTITION BY version_id ORDER BY id) - 1 AS new_order
    FROM scales
)
UPDATE scales SET order_num = numbered.new_order
FROM numbered WHERE scales.id = numbered.id;

ALTER TABLE users ADD COLUMN IF NOT EXISTS totp_secret VARCHAR(32);
ALTER TABLE users ADD COLUMN IF NOT EXISTS totp_enabled BOOLEAN NOT NULL DEFAULT false;
ALTER TABLE users ADD COLUMN IF NOT EXISTS totp_enabled_at TIMESTAMP;

CREATE TABLE IF NOT EXISTS question_keywords (
    id BIGSERIAL PRIMARY KEY,
    question_id BIGINT NOT NULL REFERENCES questions(id) ON DELETE CASCADE,
    raw_value VARCHAR(500) NOT NULL
);

CREATE INDEX IF NOT EXISTS ix_question_keywords_question ON question_keywords (question_id);

CREATE TABLE IF NOT EXISTS keyword_scores (
    id BIGSERIAL PRIMARY KEY,
    keyword_id BIGINT NOT NULL REFERENCES question_keywords(id) ON DELETE CASCADE,
    scale_id BIGINT NOT NULL REFERENCES scales(id) ON DELETE CASCADE,
    score NUMERIC(10,2) NOT NULL DEFAULT 0
);

CREATE INDEX IF NOT EXISTS ix_keyword_scores_keyword ON keyword_scores (keyword_id);
CREATE INDEX IF NOT EXISTS ix_keyword_scores_scale ON keyword_scores (scale_id);

COMMIT;
