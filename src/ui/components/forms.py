import flet as ft 
from core.config import AppConfig

class Form:
    def __init__(self, config: AppConfig, page: ft.Page, title: str):
        self.page = page 
        self.config = config
        self.submit_action = None
        self.inputs = []
        self.column = ft.Column([], expand=True)
        self.title = ft.Container(
            content=ft.Row(
                [ft.Text(title, color=self.config.TEXT_PRIMARY, weight=ft.FontWeight.BOLD)],
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            border_radius=15,
            padding=ft.Padding.all(10)
        )
        self.column.controls.append(self.title)
        self.container = ft.Container(
            content=self.column,
            bgcolor=self.config.ACCENT_COLOR,
            border_radius=15,
            padding=ft.Padding.all(10),
            margin=ft.Margin.all(10)
        )



    def on_submit(self, function):
        self.submit_action = function

    def add_input(self, _Input_Field: ft.TextField):
        self.inputs.append(_Input_Field)
        self.column.controls.append(
            ft.Row([
                _Input_Field
            ], alignment=ft.MainAxisAlignment.CENTER)
        )

    def add_dropdown(self, _Dropdown: ft.Dropdown):
        self.column.controls.append(_Dropdown)

    def add_submit_button(self, _Button: ft.Button):
        self.column.controls.append(_Button)

    def get_form_data(self):
        self.results = []
        for _input in self.inputs:
            self.results.append({"name": _input.label, "value": _input.value})
        return self.results

    def build(self):
        return self.container


class FormAddPublication(Form):
    def __init__(self, config: AppConfig, page: ft.Page, title: str):
        super().__init__(config, page, title)
        self.add_input(
            ft.TextField(
                label="name", 
                hint_text="Ingrese el nombre de la publicacion", 
                border_radius=15,
                border=ft.InputBorder.OUTLINE,
                border_color=self.config.TEXT_SECONDARY,
                
            )
        )
        self.add_input(
            ft.TextField(
                label="year", 
                hint_text="Ingrese el año de la publicacion", 
                border_radius=15,
                border=ft.InputBorder.OUTLINE,
                border_color=self.config.TEXT_SECONDARY,
            )
        )
        
        self.add_input(
            ft.TextField(
                label="month", 
                hint_text="Ingrese el mes de la publicacion", 
                border_radius=15,
                border=ft.InputBorder.OUTLINE,
                border_color=self.config.TEXT_SECONDARY,
            )
        )

        self.add_input(
            ft.TextField(
                label="type",
                hint_text="Tipo",
                border_radius=15,
                border=ft.InputBorder.OUTLINE,
                border_color=self.config.TEXT_SECONDARY,
            )
        )


        self.add_input(
            ft.TextField(
                label="code", 
                hint_text="Ingrese el codigo de la publicacion", 
                border_radius=15,
                border=ft.InputBorder.OUTLINE,
                border_color=self.config.TEXT_SECONDARY,
            )
        )
        self.add_submit_button(
            ft.Button(
                "Agregar", 
                on_click=lambda e: self.submit_action(e)
            )
        )