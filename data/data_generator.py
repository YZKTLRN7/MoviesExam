from faker import Faker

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