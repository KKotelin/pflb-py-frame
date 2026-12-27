from decimal import Decimal

from faker import Faker

from api.model.user.create_user_request import CreateUserRequest

faker = Faker()


class DataGenerator:
    @staticmethod
    def generate_user(money: Decimal) -> CreateUserRequest:
        return CreateUserRequest(
            first_name=faker.first_name(),
            second_name=faker.last_name(),
            age=faker.random_int(18, 60),
            sex="MALE",
            money=money,
        )
