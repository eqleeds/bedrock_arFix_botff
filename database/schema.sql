CREATE TABLE IF NOT EXISTS users (

    telegram_id INTEGER PRIMARY KEY,

    telegram_username TEXT,

    minecraft_name TEXT NOT NULL,

    bedrock_enabled INTEGER DEFAULT 0,

    arabic_fix INTEGER DEFAULT 0,

    created_at TEXT,

    updated_at TEXT
);

CREATE INDEX IF NOT EXISTS idx_minecraft_name
ON users(minecraft_name);

CREATE INDEX IF NOT EXISTS idx_telegram_username
ON users(telegram_username);