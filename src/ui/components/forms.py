import flet as ft 
from core.config import AppConfig

class Form:
    def __init__(self, config: AppConfig, page: ft.Page, title: str):
        self.page = page 
        self.config = config
        self.container = ft.Container(
            content=ft.Column(
                [
                    ft.Text(title, color=self.config.FG_COLOR, weight=ft.FontWeight.BOLD),
                ]
            ),
            expand=True,
            bgcolor=self.config.BG_COLOR
        )

    def on_submit(self, action = None):
        if action:
            action()
        else:
            return self.get_form_data()

    def add_input(self, _Input_Field: ft.TextField):
        self.container.content.controls.append(_Input_Field)

    def add_dropdown(self, _Dropdown: ft.Dropdown):
        self.container.content.controls.append(_Dropdown)

    def add_submit_button(self, _Button: ft.ElevatedButton):
        self.container.content.controls.append(_Button)

    def get_form_data(self):
        self.results = []
        for _input in self.container.content.controls:
            if isinstance(_input, ft.TextField):
                self.results.append({"name": _input.label, "value": _input.value})
        return self.results

    def build(self):
        return self.container


class FormAddPublication(Form):
    def __init__(self, config: AppConfig, page: ft.Page, title: str):
        super().__init__(config, page, title)
        self.add_input(ft.TextField(label="Nombre", hint_text="Ingrese el nombre de la publicacion"))
        self.add_input(ft.TextField(label="Año", hint_text="Ingrese el año de la publicacion"))
        self.add_input(ft.TextField(label="Mes", hint_text="Ingrese el mes de la publicacion"))
        self.add_input(ft.TextField(label="Codigo", hint_text="Ingrese el codigo de la publicacion"))
        self.add_submit_button(ft.ElevatedButton("Agregar", on_click=self.on_submit))