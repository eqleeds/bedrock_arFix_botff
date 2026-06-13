import re

from database.models import get_all_users


USERNAME_PATTERN = re.compile(
    r"^\.?[A-Za-z0-9_]{1,16}$"
)


def is_valid_minecraft_username(username):
    """
    Validates Minecraft usernames.

    Allows:
        Steve
        Ahmed
        Player_123
        .Ahmed
    """

    if not username:
        return False

    return bool(
        USERNAME_PATTERN.fullmatch(
            username.strip()
        )
    )


def normalize_username(username):
    """
    Makes usernames compare equally.

    Ahmed
    .Ahmed

    become

    ahmed
    """

    return (
        username
        .strip()
        .lstrip(".")
        .lower()
    )


def username_taken(username, telegram_id=None):
    """
    Prevent username stealing.

    Ahmed and .Ahmed are treated
    as the same account.
    """

    target = normalize_username(username)

    users = get_all_users()

    for user in users:

        existing = normalize_username(
            user["minecraft_name"]
        )

        if existing == target:

            if (
                telegram_id is not None
                and user["telegram_id"] == telegram_id
            ):
                continue

            return True

    return False
