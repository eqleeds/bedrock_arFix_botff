from telethon.tl.types import (
    ChannelParticipantAdmin,
    ChannelParticipantCreator
)

from locales.ar import (
    MESSAGES,
    TELEGRAM_LOG_ICON
)

from services.validation import (
    is_valid_minecraft_username
)

from services.profiles import (
    get_profile,
    save_profile,
    minecraft_name_available,
    get_profiles,
    remove_profile,
    get_profile_by_mc_name,
    get_profile_by_username
)

from services.tellraw import (
    build_team_join,
    build_team_leave,
    build_say_team1,
    build_say_not_team1
)

from services.arabic import (
    fix_arabic
)

from telegram.client import client

from config.settings import (
    EVENTS_CONSOLE_GROUP_ID,
    CHAT_CONSOLE_GROUP_ID,
    PUBLIC_GROUP_ID,
    COMMAND_TOPIC_ID,
    LOG_TOPIC_ID
)


async def is_admin(user_id):

    try:

        perms = await client.get_permissions(
            PUBLIC_GROUP_ID,
            user_id
        )

        return isinstance(
            perms.participant,
            (
                ChannelParticipantAdmin,
                ChannelParticipantCreator
            )
        )

    except Exception:

        return False


async def handle_command(event):

    if event.chat_id != PUBLIC_GROUP_ID:
        return

    if not getattr(event.message, "reply_to", None):
        return

    topic_id = getattr(
        event.message.reply_to,
        "reply_to_msg_id",
        None
    )

    if topic_id != COMMAND_TOPIC_ID:
        return

    if not event.raw_text:
        return

    text = event.raw_text.strip()
    sender = await event.get_sender()

    # /list

    if text == "/list":

        if not await is_admin(event.sender_id):

            await event.reply(
                MESSAGES["NO_PERMISSION"]
            )
            return

        users = get_profiles()

        if not users:

            await event.reply(
                MESSAGES["NO_LINKED_USERS"]
            )
            return

        lines = ["📋 الحسابات المربوطة", ""]

        for user in users:

            lines.append(
                f'• {user["minecraft_name"]} | {user["telegram_id"]}'
            )

        await event.reply("\n".join(lines))
        return

    # /delink self

    if text == "/delink":

        profile = get_profile(event.sender_id)

        if not profile:

            await event.reply(
                MESSAGES["ACCOUNT_NOT_FOUND"]
            )
            return

        if profile["bedrock_enabled"]:

            await client.send_message(
                EVENTS_CONSOLE_GROUP_ID,
                build_team_leave(
                    "." + profile["minecraft_name"]
                )
            )

        remove_profile(profile["telegram_id"])

        await event.reply(
            MESSAGES["DELINK_SUCCESS"]
        )
        return

    # /delink target

    if text.startswith("/delink "):

        if not await is_admin(event.sender_id):

            await event.reply(
                MESSAGES["NO_PERMISSION"]
            )
            return

        target = text.split(maxsplit=1)[1].strip()

        profile = None

        if target.isdigit():
            profile = get_profile(int(target))

        if not profile:
            profile = get_profile_by_username(target)

        if not profile:
            profile = get_profile_by_mc_name(target)

        if not profile:

            await event.reply(
                MESSAGES["ACCOUNT_NOT_FOUND"]
            )
            return

        if profile["bedrock_enabled"]:

            await client.send_message(
                EVENTS_CONSOLE_GROUP_ID,
                build_team_leave(
                    "." + profile["minecraft_name"]
                )
            )

        remove_profile(profile["telegram_id"])

        await event.reply(
            MESSAGES["ADMIN_DELINK_SUCCESS"]
        )
        return

    # /link

    if text == "/link" or text.startswith("/link "):

        parts = text.split()

        if len(parts) < 2:

            await event.reply(MESSAGES["LINK_USAGE"])
            return

        raw_name = parts[1].strip()

        bedrock_requested = raw_name.startswith(".")
        minecraft_name = raw_name.lstrip(".")

        if not is_valid_minecraft_username(raw_name):

            await event.reply(
                MESSAGES["INVALID_USERNAME"]
            )
            return

        current = get_profile(event.sender_id)

        if not minecraft_name_available(
            minecraft_name,
            event.sender_id
        ):

            await event.reply(
                MESSAGES["USERNAME_TAKEN"]
            )
            return

        telegram_username = (
            sender.username if sender and sender.username else None
        )

        old_name = None
        old_bedrock = False

        if current:
            old_name = current["minecraft_name"]
            old_bedrock = bool(current["bedrock_enabled"])

        if current and old_bedrock and not bedrock_requested:

            await client.send_message(
                EVENTS_CONSOLE_GROUP_ID,
                build_team_leave("." + old_name)
            )

        elif current and old_bedrock and bedrock_requested:

            await client.send_message(
                EVENTS_CONSOLE_GROUP_ID,
                build_team_leave("." + old_name)
            )

            await client.send_message(
                EVENTS_CONSOLE_GROUP_ID,
                build_team_join("." + minecraft_name)
            )

        elif current and not old_bedrock and bedrock_requested:

            await client.send_message(
                EVENTS_CONSOLE_GROUP_ID,
                build_team_join("." + minecraft_name)
            )

        elif not current and bedrock_requested:

            await client.send_message(
                EVENTS_CONSOLE_GROUP_ID,
                build_team_join("." + minecraft_name)
            )

        save_profile(
            telegram_id=event.sender_id,
            telegram_username=telegram_username,
            minecraft_name=minecraft_name,
            bedrock_enabled=1 if bedrock_requested else 0,
            arabic_fix=0
        )

        if bedrock_requested:

            msg = (
                MESSAGES["LINK_UPDATED_BEDROCK"]
                if current
                else MESSAGES["LINK_SUCCESS_BEDROCK"]
            )

            await event.reply(
                msg.format(username=minecraft_name)
            )

        else:

            msg = (
                MESSAGES["LINK_UPDATED"]
                if current
                else MESSAGES["LINK_SUCCESS"]
            )

            msg = msg.format(username=minecraft_name)

            if "." not in raw_name:
                msg += MESSAGES["LINK_BEDROCK_SUGGESTION"]

            await event.reply(msg)

        return

    if text == "/linkb":

        profile = get_profile(event.sender_id)

        if not profile:

            await event.reply(
                MESSAGES["NOT_LINKED"]
            )
            return

        if profile["bedrock_enabled"]:

            await event.reply(
                MESSAGES["BEDROCK_ALREADY_ENABLED"]
            )
            return

        await client.send_message(
            EVENTS_CONSOLE_GROUP_ID,
            build_team_join("." + profile["minecraft_name"])
        )

        save_profile(
            telegram_id=profile["telegram_id"],
            telegram_username=profile["telegram_username"],
            minecraft_name=profile["minecraft_name"],
            bedrock_enabled=1,
            arabic_fix=0
        )

        await event.reply(MESSAGES["BEDROCK_ENABLED"])
        return

    if text == "/fix":

        profile = get_profile(event.sender_id)

        if not profile:

            await event.reply(
                MESSAGES["NOT_LINKED"]
            )
            return

        mc_name = "." + profile["minecraft_name"]

        if profile["bedrock_enabled"]:

            await client.send_message(
                EVENTS_CONSOLE_GROUP_ID,
                build_team_leave(mc_name)
            )

            save_profile(
                telegram_id=profile["telegram_id"],
                telegram_username=profile["telegram_username"],
                minecraft_name=profile["minecraft_name"],
                bedrock_enabled=0
            )

            await event.reply(MESSAGES["FIX_DISABLED"])

        else:

            await client.send_message(
                EVENTS_CONSOLE_GROUP_ID,
                build_team_join(mc_name)
            )

            save_profile(
                telegram_id=profile["telegram_id"],
                telegram_username=profile["telegram_username"],
                minecraft_name=profile["minecraft_name"],
                bedrock_enabled=1
            )

            await event.reply(MESSAGES["FIX_ENABLED"])

        return

    if text == "/say" or text.startswith("/say "):

        profile = get_profile(event.sender_id)

        if not profile:

            await event.reply(MESSAGES["NOT_LINKED"])
            return

        parts = text.split(maxsplit=1)

        if len(parts) < 2:

            await event.reply(MESSAGES["SAY_EMPTY"])
            return

        message = parts[1].strip()

        if not message:

            await event.reply(MESSAGES["SAY_EMPTY"])
            return

        username = profile["minecraft_name"]

        corrected_message = fix_arabic(message)

        await client.send_message(
            CHAT_CONSOLE_GROUP_ID,
            build_say_team1(
                username,
                corrected_message
            )
        )

        await client.send_message(
            CHAT_CONSOLE_GROUP_ID,
            build_say_not_team1(
                username,
                message
            )
        )

        log_message = (
            f"{TELEGRAM_LOG_ICON} "
            f"{username}: "
            f"{message}"
        )

        await client.send_message(
            PUBLIC_GROUP_ID,
            log_message,
            reply_to=LOG_TOPIC_ID
        )

        return
