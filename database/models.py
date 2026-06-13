from datetime import datetime

from database.db import get_connection


def get_user_by_telegram_id(telegram_id):

    conn = get_connection()

    user = conn.execute(
        """
        SELECT *
        FROM users
        WHERE telegram_id = ?
        """,
        (telegram_id,)
    ).fetchone()

    conn.close()

    return user


def get_user_by_minecraft_name(minecraft_name):

    conn = get_connection()

    user = conn.execute(
        """
        SELECT *
        FROM users
        WHERE LOWER(minecraft_name) = LOWER(?)
        """,
        (minecraft_name,)
    ).fetchone()

    conn.close()

    return user


def get_user_by_username(username):

    conn = get_connection()

    user = conn.execute(
        """
        SELECT *
        FROM users
        WHERE LOWER(telegram_username) = LOWER(?)
        """,
        (username,)
    ).fetchone()

    conn.close()

    return user


def create_or_update_user(
    telegram_id,
    telegram_username,
    minecraft_name,
    bedrock_enabled=0,
    arabic_fix=0
):

    now = datetime.utcnow().isoformat()

    conn = get_connection()

    existing = conn.execute(
        """
        SELECT telegram_id
        FROM users
        WHERE telegram_id = ?
        """,
        (telegram_id,)
    ).fetchone()

    if existing:

        conn.execute(
            """
            UPDATE users
            SET
                telegram_username = ?,
                minecraft_name = ?,
                bedrock_enabled = ?,
                arabic_fix = ?,
                updated_at = ?
            WHERE telegram_id = ?
            """,
            (
                telegram_username,
                minecraft_name,
                bedrock_enabled,
                arabic_fix,
                now,
                telegram_id
            )
        )

    else:

        conn.execute(
            """
            INSERT INTO users (
                telegram_id,
                telegram_username,
                minecraft_name,
                bedrock_enabled,
                arabic_fix,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                telegram_id,
                telegram_username,
                minecraft_name,
                bedrock_enabled,
                arabic_fix,
                now,
                now
            )
        )

    conn.commit()
    conn.close()


def delete_user(telegram_id):

    conn = get_connection()

    conn.execute(
        """
        DELETE FROM users
        WHERE telegram_id = ?
        """,
        (telegram_id,)
    )

    conn.commit()
    conn.close()


def get_all_users():

    conn = get_connection()

    users = conn.execute(
        """
        SELECT *
        FROM users
        ORDER BY minecraft_name
        """
    ).fetchall()

    conn.close()

    return users
