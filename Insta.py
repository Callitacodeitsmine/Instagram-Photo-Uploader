import os
from pathlib import Path
from instabot import Bot


def upload_instagram_photo(
    username: str,
    password: str,
    image_path: str,
    caption: str = "",
) -> None:
    """Log in with instabot and upload a photo with a caption."""
    if not username or not password:
        raise ValueError(
            "Instagram username and password are required. "
            "Set 'INSTAGRAM_USERNAME' and 'INSTAGRAM_PASSWORD' environment variables "
            "or update 'USERNAME' and 'PASSWORD' in the script."
        )

    source_file = Path(image_path)
    if not source_file.exists():
        raise FileNotFoundError(
            f"Image file '{source_file}' was not found. "
            "Update 'IMAGE_PATH' with the path or name of your image file (e.g., 'your_photo.jpg')."
        )

    bot = Bot()
    logged_in = False
    try:
        logged_in = bot.login(username=username, password=password)
        if not logged_in:
            raise RuntimeError(
                "Login failed. Instagram may have blocked the request, changed endpoints, "
                "or triggered a login/2FA challenge."
            )

        uploaded = bot.upload_photo(str(source_file), caption=caption)
        if not uploaded:
            raise RuntimeError(
                f"Upload did not complete for '{source_file}'. "
                "Note: 'instabot' relies on an older unofficial API flow and may fail on current Instagram endpoints."
            )

        print(f"Successfully uploaded '{source_file}' with caption: {caption!r}")
    finally:
        if logged_in:
            try:
                bot.logout()
            except Exception:
                pass


if __name__ == "__main__":
    # Replace placeholders or set INSTAGRAM_USERNAME / INSTAGRAM_PASSWORD in your environment.
    USERNAME = os.getenv("INSTAGRAM_USERNAME", "your_instagram_username")
    PASSWORD = os.getenv("INSTAGRAM_PASSWORD", "your_instagram_password")

    # Replace "your_photo.jpg" with the name or path of the image you want to upload.
    IMAGE_PATH = "your_photo.jpg"
    CAPTION = "Your post caption here"

    upload_instagram_photo(
        username=USERNAME,
        password=PASSWORD,
        image_path=IMAGE_PATH,
        caption=CAPTION,
    )
