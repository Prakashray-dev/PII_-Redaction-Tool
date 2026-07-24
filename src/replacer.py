from faker import Faker

fake = Faker()


def fake_name():
    return fake.name()


def fake_email():
    return fake.email()


def fake_phone():
    return fake.phone_number()


def fake_company():
    return fake.company()


def fake_address():
    return fake.address()