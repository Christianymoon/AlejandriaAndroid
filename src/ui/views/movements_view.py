import flet as ft 
from core.config import AppConfig

class MovementsView(ft.Container):
    def __init__(self, config: AppConfig):
        super().__init__()
        self.config = config
        self.expand = True
        self._init()

    def _init(self):
        self.content = ft.Column(
            controls=[
                ft.Text("Aqui puedes ver los movimientos"),
            ],
        )
