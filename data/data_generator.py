from faker import Faker

fake = Faker()

def get_movie_data(published=None):
    return {
        "name": fake.unique.catch_phrase(),
        "price": fake.random_int(min=100, max=2000),
        "description": fake.text(max_nb_chars=200),
        "location": fake.random_element(elements=("MSK", "SPB")),
        "published": fake.boolean() if published is None else published,
        "genreId": 1
    }