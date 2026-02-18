import requests


BASE_URL = "http://localhost:8000/"

class APIFunctions:
    def __init__(self):
        self.session = requests.Session()

    def get_publications(self):
        response = self.session.get(f"{BASE_URL}publications/")
        return response.json()

    def get_movements(self):
        response = self.session.get(f"{BASE_URL}movements/")
        return response.json()

    # Inventories

    def get_inventories(self):
        response = self.session.get(f"{BASE_URL}inventory/")
        return response.json()