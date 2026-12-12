from pathlib import Path

def upload_media(bot, file_path):
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError("Media file not found.")

    driver = bot.start()
    driver.get("https://www.instagram.com/")

    return (
        f"Selected media: {path.name}\n"
        "Click Create on Instagram and select this file."
    )