from core.config import AppConfig
import flet as ft

class InventoriesView:
    def __init__(self, config: AppConfig, page: ft.Page):
        self.page = page 
        self.config = config 

    async def build(self):
        return ft.Container(
            content=ft.Text("Inventarios"),
            expand=True
        )