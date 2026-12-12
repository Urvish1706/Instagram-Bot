def login(bot):
    driver = bot.start()
    driver.get("https://www.instagram.com/accounts/login/")
    return "Instagram opened. Please complete login."