import httpx

BASE_URL = "http://localhost:8000/"

class APIFunctions:
    def __init__(self):
        self.client = httpx.AsyncClient()

    async def get_publications(self):
        response = await self.client.get(f"{BASE_URL}publications/")
        return response.json()

    async def get_movements(self):
        response = await self.client.get(f"{BASE_URL}movements/")
        return response.json()

    # Inventories

    async def get_inventories(self):
        response = await self.client.get(f"{BASE_URL}inventory/")
        return response.json()  