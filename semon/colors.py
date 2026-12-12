
"""
Coupon Code Module - John Color Reset Portal.

Accepts numeric coupon codes of any length or email addresses.
Coupon authenticity is manually verified by the business.
"""

from __future__ import annotations

import re


EMAIL_PATTERN = re.compile(
    r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@"
    r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)+"
)


def validate_coupon(coupon: str) -> bool:
    """
    Accept any-length numeric coupon or a valid-looking email.
    No fixed digit limit is applied.
    """

    if not isinstance(coupon, str):
        return False

    coupon = coupon.strip()

    if not coupon:
        return False

    # Accept numbers of any length, including leading zeros.
    if re.fullmatch(r"[0-9]+", coupon):
        return True

    # Otherwise, check whether it looks like an email address.
    return bool(EMAIL_PATTERN.fullmatch(coupon))


def format_coupon(coupon: str) -> str:
    """Clean the coupon entry without changing its contents."""
    return coupon.strip()


def coupon_prompt() -> str:
    """Message displayed when requesting a coupon."""

    return (
        "🎟️ <b>UID Number required</b>\n\n"
        "Please enter UID Number/Email to continue.\n\n"
        "You can enter any of the above,,,\n"
    )
