import requests



class UserMethods:
    @staticmethod
    def creating_user(body):
        return requests.post(f'{ApiUrl.BASE_URL}{ApiUrl.CREATING_USER_URL}', json=body)

    @staticmethod
    def delete_user(header):
        return requests.delete(f'{ApiUrl.BASE_URL}{ApiUrl.DELETE_USER_URL}', headers=header)

class ApiUrl:
    BASE_URL = 'https://stellarburgers.education-services.ru'
    CREATING_USER_URL = '/api/auth/register'
    CREATING_ORDER_URL = '/api/orders'
    DELETE_USER_URL = '/api/auth/user'
