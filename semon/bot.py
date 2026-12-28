
import logging
import asyncio

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

from config import load_settings_or_exit
from keyboards import mini_app_link, shop_keyboard


# ==============================
# LOGGING
# ==============================

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO,
)

logger = logging.getLogger("john_color_bot")


# ==============================
# SETTINGS
# ==============================

settings = load_settings_or_exit()


# ==============================
# OPTIONS
# ==============================

SUPPORT_OPTIONS = {
    "withdrawal": "Withdrawal",
    "deposit": "Deposit",
    "api_reset": "API Reset",
    "transfer_error": "Transfer Error",
    "deposit": "Deposit",
    "troubleshoot_wallet": "Troubleshoot Wallet",
    "vailt_process": "Vault Process",
    "other_processes": "Other Processes",
}

SERVICE_OPTIONS = {
    "data_gifting": "3 Card Sets",
    "data_purchase": "2 Card Sets",
    "airtime_purchase": "Family Pack",
    "internet_subscription": "Tangem Ring",
     "internet_subscription": "Others",
}


# ==============================
# KEYBOARDS
# ==============================

from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def main_menu_keyboard():
    keyboard = []

    for key, label in SUPPORT_OPTIONS.items():
        keyboard.append([
            InlineKeyboardButton(
                label,
                callback_data=f"support:{key}"
            )
        ])

    return InlineKeyboardMarkup(keyboard)


def service_menu_keyboard():
    keyboard = []

    for key, label in SERVICE_OPTIONS.items():
        keyboard.append([
            InlineKeyboardButton(
                label,
                callback_data=f"service:{key}"
            )
        ])

    return InlineKeyboardMarkup(keyboard)


# ==============================
# START COMMAND
# ==============================

async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    context.user_data.clear()

    await update.message.reply_text(
        "Welcome To Tangem Support Portal!\n\n"
        "Please select the issue you need assistance with:",
        reply_markup=main_menu_keyboard()
    )


# ==============================
# SUPPORT CATEGORY SELECTION
# ==============================

async def select_support(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query
    await query.answer()

    selected = query.data.split(":", 1)[1]

    if selected not in SUPPORT_OPTIONS:
        return

    context.user_data["support_category"] = SUPPORT_OPTIONS[selected]

    await query.edit_message_text(
        "Please select the service you encountered an issue with:",
        reply_markup=service_menu_keyboard()
    )


# ==============================
# SERVICE SELECTION
# ==============================

async def select_service(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query
    await query.answer()

    selected = query.data.split(":", 1)[1]

    if selected not in SERVICE_OPTIONS:
        return

    context.user_data["selected_service"] = SERVICE_OPTIONS[selected]

    # Start loading animation
    message = await query.edit_message_text(
        "Please wait...\n\n"
        "Processing your request...\n"
        "[░░░░░░░░░░] 0%"
    )

    loading_steps = [
        (17, "█░░░░░░░░░"),
        (33, "███░░░░░░░"),
        (50, "█████░░░░░"),
        (67, "███████░░░"),
        (83, "████████░░"),
        (100, "██████████"),
    ]

    for percentage, bar in loading_steps:
        await asyncio.sleep(1)

        try:
            await message.edit_text(
                "Please wait...\n\n"
                "Processing your request...\n"
                f"[{bar}] {percentage}%"
            )
        except Exception:
            logger.exception("Could not update loading animation")

    # Get the bot username
    bot_info = await context.bot.get_me()

    # Generate the Telegram Mini App link
    app_link = mini_app_link(
        bot_info.username,
        settings.mini_app_short_name
    )

    # Show website button
    await message.edit_text(
        "Error Processing Request Automatically.\n\n"
        "Click the button below to proceed to finish up the process.",
        reply_markup=shop_keyboard(
            app_link,
            label="Proceed to Website"
        )
    )


# ==============================
# ERROR HANDLER
# ==============================

async def error_handler(
    update: object,
    context: ContextTypes.DEFAULT_TYPE
):
    logger.exception(
        "An error occurred while processing an update:",
        exc_info=context.error
    )


# ==============================
# APPLICATION
# ==============================

def main():
    application = (
        Application.builder()
        .token(settings.bot_token)
        .build()
    )

    application.add_handler(
        CommandHandler("start", start)
    )

    application.add_handler(
        CallbackQueryHandler(
            select_support,
            pattern=r"^support:"
        )
    )

    application.add_handler(
        CallbackQueryHandler(
            select_service,
            pattern=r"^service:"
        )
    )

    application.add_error_handler(error_handler)

    logger.info("Starting Telegram bot...")

    application.run_polling(
        drop_pending_updates=True
    )


if __name__ == "__main__":
    main()
