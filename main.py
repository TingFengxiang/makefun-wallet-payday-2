#!/usr/bin/env python3
"""The wallet speaks the day after payday."""

OPENING = "You held my whole salary for six hours;"
DAMAGE = "then rent took half, the Steam winter sale took $47.99,"
CLOSING = "and now you are asking me to survive on the coins you swore were for emergencies."


def wallet_line():
    return " ".join((OPENING, DAMAGE, CLOSING))


if __name__ == "__main__":
    print(wallet_line())
