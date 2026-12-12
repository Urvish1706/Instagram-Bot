from urllib.parse import quote

def search_hashtag(bot, hashtag):
    hashtag = hashtag.strip().lstrip("#")

    if not hashtag:
        raise ValueError("Enter a hashtag.")

    driver = bot.start()

    driver.get(
        "https://www.instagram.com/explore/tags/"
        + quote(hashtag) + "/"
    )