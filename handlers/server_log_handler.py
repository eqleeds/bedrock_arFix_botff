from services.arabic import (
    fix_arabic
)

from services.tellraw import (
    build_bedrock_chat
)

from telegram.client import client

from config.settings import (
    SERVER_LOG_CHANNEL_ID,
    PUBLIC_GROUP_ID,
    LOG_TOPIC_ID,
    CHAT_CONSOLE_GROUP_ID
)


async def handle_server_log(event):

    if event.chat_id != SERVER_LOG_CHANNEL_ID:
        return

    if not event.raw_text:
        return

    text = event.raw_text.strip()

    # Always forward to logs topic
    await client.send_message(
        PUBLIC_GROUP_ID,
        text,
        reply_to=LOG_TOPIC_ID
    )

    # Chat relay
    if not (
        text.startswith("[")
        and "]" in text
    ):
        return

    try:

        username = (
            text.split("]", 1)[0]
            .replace("[", "")
            .strip()
        )

        message = (
            text.split("]", 1)[1]
            .strip()
        )

        corrected = fix_arabic(
            message
        )

        await client.send_message(
            CHAT_CONSOLE_GROUP_ID,
            build_bedrock_chat(
                username,
                corrected
            )
        )

    except Exception as e:

        print(
            f"[CHAT PARSE ERROR] {e}"
        )
