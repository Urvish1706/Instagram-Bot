def open_profile(bot, username):
    username = username.strip().lstrip("@")

    if not username:
        raise ValueError("Enter a username.")

    driver = bot.start()
    driver.get(
        f"https://www.instagram.com/{username}/"
    )

    return "Profile opened for manual engagement."