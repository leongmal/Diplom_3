import requests
from data import Ingredients
import random


class CreatedOrder:
    @staticmethod
    def created_order(token):
        order_body = Ingredients.ingredients_body()
        header = {"Authorization": token}
        response = requests.post('https://stellarburgers.education-services.ru/api/orders',headers=header, json=order_body)
        return response.json()["order"]["number"]


class DataCreatedUser:
    @staticmethod
    def generate_body():
        return {"email": f'zakaz%{random.randint(2222, 9999)}@yandex.ru',
                "password": f'{random.randint(200000, 999999)}Z',
                "name": f'anTon{random.randint(200, 999)}'
                }
