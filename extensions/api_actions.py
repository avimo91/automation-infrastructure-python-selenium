import allure
import requests
from requests.auth import HTTPBasicAuth

header = {"Content-Type": "application/json"}

class APIActions:
    @staticmethod
    @allure.step('Get Request')
    def get(path, user, password):
        response = requests.get(path, auth=HTTPBasicAuth(user, password))
        return response

    @staticmethod
    @allure.step('Extract value from response')
    def extract_value_from_response(response, nodes):
        extracted_value = response.json()
        for node in nodes:
            extracted_value = extracted_value[node]
        return extracted_value

    @staticmethod
    @allure.step('Post Request')
    def post(path, payload, user, password):
        response = requests.post(path, json=payload, auth=HTTPBasicAuth(user, password))
        return response.status_code

    @staticmethod
    @allure.step('Put Request')
    def put(path, payload, user, password):
        response = requests.put(path, json=payload, auth=HTTPBasicAuth(user, password))
        return response.status_code

    @staticmethod
    @allure.step('Delete Request')
    def delete(path, user, password):
        response = requests.delete(path, auth=HTTPBasicAuth(user, password))
        return response.status_code