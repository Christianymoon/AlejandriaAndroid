import flet as ft 

class Navbar(ft.NavigationBar):
    def __init__(self, handler):
        super().__init__(
            destinations=[
                ft.NavigationBarDestination(icon=ft.Icons.PUBLIC, label="Publicaciones"),
                ft.NavigationBarDestination(icon=ft.Icons.INVENTORY, label="Inventarios"),
                ft.NavigationBarDestination(icon=ft.Icons.PERSON, label="Usuarios"),
                ft.NavigationBarDestination(icon=ft.Icons.HISTORY, label="Movimientos"),
            ],
            on_change=handler
        )