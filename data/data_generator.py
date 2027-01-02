from faker import Faker

import datetime

fake = Faker()
faker_ru = Faker("ru_RU")
faker_en = Faker("en_US")

def get_movie_data(published=None):
    return {
        "name": fake.unique.catch_phrase(),
        "price": fake.random_int(min=100, max=2000),
        "description": fake.text(max_nb_chars=200),
        "location": fake.random_element(elements=("MSK", "SPB")),
        "published": fake.boolean() if published is None else published,
        "genreId": 1
    }


class DataGenerator:

    @staticmethod
    def generate_random_email():
        return faker_en.email()

    @staticmethod
    def generate_random_full_name():
        return faker_ru.name()

    @staticmethod
    def generate_random_password():
        return faker_en.password(
            length=12,
            special_chars=False,
            digits=True,
            upper_case=True,
            lower_case=True
        )

    @staticmethod
    def generate_user_data() -> dict:
        """Генерирует данные для тестового пользователя"""
        from uuid import uuid4

        return {
            'id': f'{uuid4()}',  # генерируем UUID как строку
            'email': DataGenerator.generate_random_email(),
            'full_name': DataGenerator.generate_random_full_name(),
            'password': DataGenerator.generate_random_password(),
            'created_at': datetime.datetime.now(),
            'updated_at': datetime.datetime.now(),
            'verified': False,
            'banned': False,
            'roles': '{USER}'
        }

    @staticmethod
    def generate_random_int(max_value: int) -> int:
        return fake.random_int(min=1, max=max_value)