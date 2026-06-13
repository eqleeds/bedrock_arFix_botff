import asyncio

from telegram.client import client

from telegram import router

from database.db import (
    initialize_database
)


async def main():

    print(
        "Starting Bedrock Bridge..."
    )

    initialize_database()

    await client.start()

    me = await client.get_me()

    print(
        f"Connected as: {me.first_name}"
    )

    print(
        "Bot ready."
    )

    await client.run_until_disconnected()


if __name__ == "__main__":

    asyncio.run(main())
