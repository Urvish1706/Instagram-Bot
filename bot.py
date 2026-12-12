from selenium import webdriver
from selenium.webdriver.chrome.options import Options

class InstagramBot:

    def __init__(self):
        self.driver = None

    def start(self):
        if self.driver is None:
            options = Options()
            options.add_argument("--start-maximized")
            self.driver = webdriver.Chrome(options=options)

        return self.driver

    def stop(self):
        if self.driver:
            self.driver.quit()
            self.driver = None