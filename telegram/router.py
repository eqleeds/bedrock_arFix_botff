from telethon import events

from telegram.client import client

from handlers.command_handler import (
    handle_command
)

from handlers.server_log_handler import (
    handle_server_log
)


@client.on(events.NewMessage)
async def router(event):

    try:

        await handle_command(
            event
        )

        await handle_server_log(
            event
        )

    except Exception as e:

        print(
            f"[ROUTER ERROR] {e}"
        )
