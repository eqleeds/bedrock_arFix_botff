from database.models import (
    get_user_by_telegram_id,
    get_user_by_minecraft_name,
    get_user_by_username,
    create_or_update_user,
    delete_user,
    get_all_users
)

from services.validation import (
    username_taken
)


def get_profile(telegram_id):

    return get_user_by_telegram_id(
        telegram_id
    )


def get_profile_by_mc_name(
    minecraft_name
):

    return get_user_by_minecraft_name(
        minecraft_name
    )


def get_profile_by_username(
    username
):

    username = username.lstrip("@")

    return get_user_by_username(
        username
    )


def save_profile(
    telegram_id,
    telegram_username,
    minecraft_name,
    bedrock_enabled=0,
    arabic_fix=0
):

    create_or_update_user(
        telegram_id=telegram_id,
        telegram_username=telegram_username,
        minecraft_name=minecraft_name,
        bedrock_enabled=bedrock_enabled,
        arabic_fix=arabic_fix
    )


def remove_profile(
    telegram_id
):

    delete_user(
        telegram_id
    )


def get_profiles():

    return get_all_users()


def minecraft_name_available(
    minecraft_name,
    telegram_id=None
):

    return not username_taken(
        minecraft_name,
        telegram_id
    )


def get_team_name(profile):

    if profile["bedrock_enabled"]:
        return "." + profile["minecraft_name"]

    return profile["minecraft_name"]


def is_bedrock(profile):

    return bool(
        profile["bedrock_enabled"]
    )
