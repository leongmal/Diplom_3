import requests


class UserMethods:
    @staticmethod
    def creating_user(body):
        return requests.post(f'{ApiUrl.BASE_URL}{ApiUrl.CREATING_USER_URL}', json=body)

    @staticmethod
    def delete_user(header):
        return requests.delete(f'{ApiUrl.BASE_URL}{ApiUrl.DELETE_USER_URL}', headers=header)


class OrderMethods:
    @staticmethod
    def creating_order(header, body):
        return requests.post(f'{ApiUrl.BASE_URL}{ApiUrl.CREATING_ORDER_URL}', headers=header, json=body)


class Ingredients:
    @staticmethod
    def ingredients_body():
        bun = '61c0c5a71d1f82001bdaaa6c'
        main = '61c0c5a71d1f82001bdaaa6e'
        souse = '61c0c5a71d1f82001bdaaa73'
        return { 'ingredients': [bun, main, souse]}


class ApiUrl:
    BASE_URL = 'https://stellarburgers.education-services.ru'
    CREATING_USER_URL = '/api/auth/register'
    CREATING_ORDER_URL = '/api/orders'
    DELETE_USER_URL = '/api/auth/user'
