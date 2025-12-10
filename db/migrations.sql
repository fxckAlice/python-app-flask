-- ================================
--  INITIAL MIGRATION: USERS, ARTICLES, SESSIONS, TRIGGERS, PROCEDURES
-- ================================

-- ======================================
-- 1. TABLE: users
-- ======================================

CREATE TABLE users (
    id            SERIAL PRIMARY KEY,
    email         VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    full_name     VARCHAR(255) NOT NULL,
    created_at    TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at    TIMESTAMP NOT NULL DEFAULT NOW()
);

-- ======================================
-- 2. TABLE: articles
-- ======================================

CREATE TABLE articles (
    id         SERIAL PRIMARY KEY,
    author_id  INTEGER NOT NULL,
    title      VARCHAR(255) NOT NULL,
    body       TEXT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_articles_author
        FOREIGN KEY (author_id)
            REFERENCES users(id)
            ON DELETE RESTRICT
);

CREATE INDEX idx_articles_author_id ON articles(author_id);

-- ======================================
-- 3. TABLE (optional): sessions
-- ======================================

CREATE TABLE sessions (
    id         SERIAL PRIMARY KEY,
    user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    token      VARCHAR(255) NOT NULL UNIQUE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    expires_at TIMESTAMP NOT NULL
);

-- ======================================
-- 4. TRIGGER FUNCTION: auto-updated updated_at
-- ======================================

CREATE OR REPLACE FUNCTION set_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at := NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- ======================================
-- 5. TRIGGERS: for users & articles
-- ======================================

CREATE TRIGGER trg_users_set_updated_at
BEFORE UPDATE ON users
FOR EACH ROW
EXECUTE FUNCTION set_updated_at();

CREATE TRIGGER trg_articles_set_updated_at
BEFORE UPDATE ON articles
FOR EACH ROW
EXECUTE FUNCTION set_updated_at();

-- ======================================
-- 6. PROCEDURE: create_user
-- ======================================

CREATE OR REPLACE FUNCTION create_user(
    p_email         VARCHAR,
    p_password_hash VARCHAR,
    p_full_name     VARCHAR
)
RETURNS INTEGER AS $$
DECLARE
    v_id INTEGER;
BEGIN
    INSERT INTO users (email, password_hash, full_name)
    VALUES (p_email, p_password_hash, p_full_name)
    RETURNING id INTO v_id;

    RETURN v_id;
END;
$$ LANGUAGE plpgsql;

-- ======================================
-- 7. PROCEDURE: create_article
-- ======================================

CREATE OR REPLACE FUNCTION create_article(
    p_author_id INTEGER,
    p_title     VARCHAR,
    p_body      TEXT
)
RETURNS INTEGER AS $$
DECLARE
    v_id INTEGER;
BEGIN
    INSERT INTO articles (author_id, title, body)
    VALUES (p_author_id, p_title, p_body)
    RETURNING id INTO v_id;

    RETURN v_id;
END;
$$ LANGUAGE plpgsql;

-- ======================================
-- 8. PROCEDURE: safe_delete_user
-- ======================================

CREATE OR REPLACE FUNCTION safe_delete_user(p_user_id INTEGER)
RETURNS VOID AS $$
BEGIN

    DELETE FROM articles WHERE author_id = p_user_id;

    DELETE FROM users WHERE id = p_user_id;
END;
$$ LANGUAGE plpgsql;

-- ================================
-- END OF MIGRATION
-- ================================
