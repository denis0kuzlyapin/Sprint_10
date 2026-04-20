import os
import random
import string
from faker import Faker
from pathlib import Path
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


class GenDataForUser:

    fake = Faker()

    @staticmethod
    def email_fake():
        email = GenDataForUser.fake.email()
        return email

    @staticmethod
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = "".join(random.choice(letters) for i in range(length))
        return random_string

    @staticmethod
    def gen_user():

        # генерируем логин, пароль и имя пользователя
        email = f"test_{GenDataForUser.email_fake()}"
        password = f"test_{GenDataForUser.generate_random_string(10)}"
        name = f"test{GenDataForUser.generate_random_string(10)}"

        # собираем тело запроса
        return {"email": email, "password": password, "name": name}

    @staticmethod
    def user_payload():
        return GenDataForUser.gen_user()

    @staticmethod
    def static_password():
        password = "12345678"
        return password

    @staticmethod
    def static_email():
        email = "guest_01@email.ru"
        return email
