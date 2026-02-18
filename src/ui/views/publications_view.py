from core.config import AppConfig
from services.api import APIFunctions
import flet as ft 


class PublicationsView(ft.Container):
    def __init__(self, config: AppConfig):
        super().__init__()
        self.config = config
        self.expand = True
        self.api = APIFunctions()
        self._init()

    def _init(self):
        publications = self.api.get_publications()

        self._publications_list = ft.Column([], expand=True, scroll=ft.ScrollMode.ADAPTIVE)

        self._build_publications_list(publications)

        self.content = ft.Column(
            controls=[
                self._publications_list
            ],
        )

        

    def _build_publications_list(self, publications):
        self._publications_list.controls.clear()
        for publication in publications:
            self._publications_list.controls.append(
                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Icon(ft.Icons.BOOK, color=self.config.BG_COLOR),
                            ft.Text(publication["name"], color=self.config.BG_COLOR, weight=ft.FontWeight.NORMAL),
                            ft.Text(publication["code"], color=self.config.BG_COLOR, weight=ft.FontWeight.BOLD),
                        ]
                    ),
                    data=publication["id"],
                    bgcolor=self.config.FG_COLOR,
                    border_radius=10,
                    padding=10,
                    margin=ft.margin.only(bottom=10),
                    on_click=lambda e: print("handle publication" + str(e.control.data))
                )
            )