
"""Keyboard layouts and Telegram Mini App URL helpers."""

from __future__ import annotations

from telegram import InlineKeyboardButton, InlineKeyboardMarkup


# --------------------------------------------------
# MAIN MENU CALLBACKS
# --------------------------------------------------

CB_BUY = "buy_tank"
CB_CHECK = "check_tank"
CB_REVIEW = "review_tank"

CB_TANK_TOP = "tank_top"
CB_VARIETY_PREFIX = "variety:"


# --------------------------------------------------
# TANK TOP VARIETIES
# These names should match bot.py.
# --------------------------------------------------

TANK_TOP_VARIETIES = {
    "1": "Variety 1",
    "2": "Variety 2",
    "3": "Variety 3",
    "4": "Variety 4",
}


# --------------------------------------------------
# TELEGRAM MINI APP LINK
# --------------------------------------------------

def mini_app_link(bot_username: str, short_name: str) -> str:
    """Generate the direct Telegram Mini App URL."""

    bot_username = bot_username.strip().lstrip("@")
    short_name = short_name.strip()

    if not bot_username:
        raise ValueError("Telegram bot username is missing.")

    if not short_name:
        raise ValueError("Mini App short name is missing.")

    return f"https://t.me/{bot_username}/{short_name}"


# --------------------------------------------------
# MAIN MENU
# --------------------------------------------------

def main_menu_keyboard() -> InlineKeyboardMarkup:
    """Display the three main customer options."""

    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                text="🛍️ Buy Tank-Top",
                callback_data=CB_BUY,
            )
        ],
        [
            InlineKeyboardButton(
                text="🔍 Check Tank-Top",
                callback_data=CB_CHECK,
            )
        ],
        [
            InlineKeyboardButton(
                text="⭐ Review Tank-Top",
                callback_data=CB_REVIEW,
            )
        ],
    ])


# --------------------------------------------------
# TANK TOP MENU
# --------------------------------------------------

def tank_top_keyboard() -> InlineKeyboardMarkup:
    """Display the Tank-Top button."""

    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                text="👕 TANK-TOP",
                callback_data=CB_TANK_TOP,
            )
        ]
    ])


# --------------------------------------------------
# VARIETIES MENU
# --------------------------------------------------

def varieties_keyboard() -> InlineKeyboardMarkup:
    """Display four Tank-Top varieties."""

    rows = []

    for number, variety in TANK_TOP_VARIETIES.items():
        rows.append([
            InlineKeyboardButton(
                text=variety,
                callback_data=f"{CB_VARIETY_PREFIX}{number}",
            )
        ])

    return InlineKeyboardMarkup(rows)


# --------------------------------------------------
# FINAL SHOPPING BUTTON
# --------------------------------------------------

def shop_keyboard(
    link: str,
    label: str = "🛍️ Proceed to Website",
) -> InlineKeyboardMarkup:
    """Display the button that opens the Telegram Mini App."""

    if not link or not link.startswith("https://t.me/"):
        raise ValueError(
            "Invalid Mini App link. Expected an https://t.me/ URL."
        )

    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                text=label,
                url=link,
            )
        ]
    ])
