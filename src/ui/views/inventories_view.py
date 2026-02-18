import flet as ft 
from core.config import AppConfig
from services.api import APIFunctions

class InventoriesView(ft.Container):
    def __init__(self, config: AppConfig):
        super().__init__()
        self.config = config
        self.expand = True
        self.api = APIFunctions()
        self._init()

    def _init(self):

        self.publications = self.api.get_publications()

        self.inventories_list = ft.Column([], expand=True, scroll=ft.ScrollMode.ADAPTIVE)

        self._build_inventories_list(self.publications)

        self.content = ft.Column(
            controls=[
                self.inventories_list
            ],
        )

    def _build_inventories_list(self, publications):
        self.inventories_list.controls.clear()
        for publication in publications:
            self.inventories_list.controls.append(
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Row([
                                ft.Icon(ft.Icons.BOOK, color=self.config.BG_COLOR),
                                ft.Text(publication["name"], color=self.config.BG_COLOR, weight=ft.FontWeight.NORMAL),
                                ft.Text(publication["code"], color=self.config.BG_COLOR, weight=ft.FontWeight.BOLD),
                            ]),
                            ft.Divider(),
                            ft.Row(
                                controls=[
                                    ft.Text("Total: " + str(publication["inventory"]["total_quantity"] if publication["inventory"] else "0"), color=self.config.BG_COLOR, weight=ft.FontWeight.BOLD),
                                    ft.Text("Disponible: " + str(publication["inventory"]["available_quantity"] if publication["inventory"] else "0"), color=self.config.BG_COLOR, weight=ft.FontWeight.BOLD),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            )
                        ]
                    ),
                    data=publication["inventory"]["id"] if publication["inventory"] else None,
                    bgcolor=self.config.FG_COLOR,
                    border_radius=10,
                    padding=10,
                    margin=ft.margin.only(bottom=10),
                    on_click=lambda e: print("handle inventory" + str(e.control.data))
                )
            )