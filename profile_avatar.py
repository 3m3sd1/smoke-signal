"""Import a local image as a small PNG for the public display."""

from base64 import b64encode
from io import BytesIO
from struct import error as StructError

from PIL import Image, ImageOps

from display_profile import PROFILE_AVATAR_BYTE_LIMIT, PROFILE_AVATAR_DIMENSION_LIMIT


SOURCE_BYTE_LIMIT = 16 * 1024 * 1024
SOURCE_PIXEL_LIMIT = 16_000_000
SOURCE_FORMATS = ("PNG", "JPEG", "WEBP", "GIF")


def encode_avatar(path):
    try:
        with path.open("rb") as source_file:
            data = source_file.read(SOURCE_BYTE_LIMIT + 1)
    except OSError:
        raise ValueError("Could not read that image.") from None
    if len(data) > SOURCE_BYTE_LIMIT:
        raise ValueError("Choose an image no larger than 16 MB.")

    image = None
    try:
        with Image.open(BytesIO(data), formats=SOURCE_FORMATS) as source:
            if source.width * source.height <= SOURCE_PIXEL_LIMIT:
                image = ImageOps.exif_transpose(source).convert("RGBA")
    except (OSError, SyntaxError, ValueError, EOFError, StructError,
            Image.DecompressionBombError, Image.DecompressionBombWarning):
        raise ValueError("Could not open that image. Choose a PNG, JPEG, WebP, or GIF file.") from None
    if image is None:
        raise ValueError("Choose an image with at most 16 million pixels.")

    image.thumbnail((PROFILE_AVATAR_DIMENSION_LIMIT,) * 2, Image.Resampling.LANCZOS)
    if image.getextrema()[3] == (255, 255):
        image = image.convert("RGB")
    image.info.clear()
    png = encode_png(image)
    if len(png) > PROFILE_AVATAR_BYTE_LIMIT:
        for colors in (256, 128, 64):
            png = encode_png(image.quantize(colors=colors, method=Image.Quantize.FASTOCTREE))
            if len(png) <= PROFILE_AVATAR_BYTE_LIMIT:
                break
        else:
            raise ValueError("Could not make that image small enough. Choose a simpler image.")
    return b64encode(png).decode("ascii")


def encode_png(image):
    with BytesIO() as data:
        image.save(data, format="PNG", optimize=True)
        return data.getvalue()
