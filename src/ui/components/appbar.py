import flet as ft 


class Appbar(ft.AppBar):
    def __init__(self, title="View", actions=None):
        super().__init__()
        self.title = ft.Text(title, size=24, weight=ft.FontWeight.BOLD)
        self.actions = actions or []
        self.actions.append(
            ft.IconButton(ft.Icons.SETTINGS, on_click=self.settings_click),
        )

    def settings_click(self, e: ft.ControlEvent):
        print("Settings clicked")