#!/usr/bin/env python3
"""Payday plus one day: the wallet files its complaint."""

SALARY = "You held my whole salary for six hours;"
RENT_AND_SALE = "then rent took half, the Steam winter sale took $47.99,"
EMERGENCY_COINS = "and now you are asking me to survive on the coins you swore were for emergencies."


def complaint():
    parts = (SALARY, RENT_AND_SALE, EMERGENCY_COINS)
    return " ".join(parts)


if __name__ == "__main__":
    print(complaint())
