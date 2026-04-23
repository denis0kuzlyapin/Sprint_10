from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions


class BrowserFactory:
    @staticmethod
    def get_driver(browser_name: str, headless: bool = False):
        if browser_name.lower() == "chrome":
            options = ChromeOptions()
            if headless:
                options.add_argument("--headless")
            options.add_argument("--disable-save-password-bubble")
            options.add_experimental_option(
                "prefs",
                {
                    "credentials_enable_service": False,
                    "profile.password_manager_enabled": False,
                },
            )
            return webdriver.Chrome(options=options)
