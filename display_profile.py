"""Validate the optional public display profile shared by publisher and receiver."""

from base64 import b64decode, b64encode
from struct import unpack_from
from zlib import crc32


EMPTY_PROFILE = {"username": "", "avatar": None}
PROFILE_USERNAME_LIMIT = 40
PROFILE_AVATAR_BYTE_LIMIT = 12 * 1024
PROFILE_AVATAR_DIMENSION_LIMIT = 96
PROFILE_HEADER_LIMIT = 24 * 1024
PNG_HEADER = b"\x89PNG\r\n\x1a\n\x00\x00\x00\x0dIHDR"


def validate_profile(value):
    if not isinstance(value, dict) or value.keys() != EMPTY_PROFILE.keys():
        raise ValueError("Expected a display username and avatar.")

    username = value["username"]
    if not isinstance(username, str):
        raise ValueError("Display username must be text.")
    username = username.strip()
    if len(username) > PROFILE_USERNAME_LIMIT or (username and not username.isprintable()):
        raise ValueError("Display username must contain at most 40 printable characters.")

    avatar = value["avatar"]
    if avatar is None:
        return {"username": username, "avatar": None}
    if not isinstance(avatar, str) or len(avatar) > PROFILE_AVATAR_BYTE_LIMIT * 4 // 3:
        raise ValueError("Display avatar must be a PNG of at most 12 KiB.")
    try:
        png = b64decode(avatar, validate=True)
    except ValueError as error:
        raise ValueError("Display avatar must be a base64-encoded PNG.") from error
    if len(png) < 33 or not png.startswith(PNG_HEADER):
        raise ValueError("Display avatar must have a PNG header.")
    width, height = unpack_from(">II", png, 16)
    header_crc, = unpack_from(">I", png, 29)
    if header_crc != crc32(png[12:29]):
        raise ValueError("Display avatar has an invalid PNG header.")
    if not (1 <= width <= PROFILE_AVATAR_DIMENSION_LIMIT and 1 <= height <= PROFILE_AVATAR_DIMENSION_LIMIT):
        raise ValueError("Display avatar dimensions must be between 1 and 96 pixels.")
    return {"username": username, "avatar": b64encode(png).decode("ascii")}
