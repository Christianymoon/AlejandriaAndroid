import flet as ft 
from core.config import AppConfig

class MovementsView:
    def __init__(self, config: AppConfig, page: ft.Page):
        self.config = config 
        self.page = page

    async def build(self):
        return ft.Container(
            content=ft.Column(
                [ft.Text("Movements")]
            )
        )