import json


def escape_text(text):
    """
    Makes sure quotes and special
    characters do not break tellraw.
    """

    return str(text)


def build_say_team1(username, message):
    """
    Team 1 (Bedrock)

    Username:
        dark_aqua

    Message:
        white
    """

    payload = [
        "",
        {
            "text": f"[{username}(tg)]: ",
            "color": "dark_aqua"
        },
        {
            "text": escape_text(message),
            "color": "white"
        }
    ]

    return (
        "/exec tellraw @a[team=1] "
        + json.dumps(payload, ensure_ascii=False)
    )


def build_say_not_team1(username, message):
    """
    Everyone except Team 1.

    Original message.
    """

    payload = [
        "",
        {
            "text": f"[{username}(tg)]: ",
            "color": "dark_aqua"
        },
        {
            "text": escape_text(message),
            "color": "white"
        }
    ]

    return (
        "/exec tellraw @a[team=!1] "
        + json.dumps(payload, ensure_ascii=False)
    )


def build_bedrock_chat(username, corrected_message):
    """
    Corrected Arabic relay.

    Username:
        gold

    Message:
        white
    """

    payload = [
        "",
        {
            "text": f"[{username}]: ",
            "color": "gold"
        },
        {
            "text": corrected_message,
            "color": "white"
        }
    ]

    return (
        "/exec tellraw @a[team=1] "
        + json.dumps(payload, ensure_ascii=False)
    )


def build_team_join(username):

    return (
        f"/exec team join 1 {username}"
    )


def build_team_leave(username):

    return (
        f"/exec team leave {username}"
    )
