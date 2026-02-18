import flet as ft
from core.config import AppConfig
from ui.views.publications_view import PublicationsView
from ui.views.inventories_view import InventoriesView
from ui.views.movements_view import MovementsView
from ui.views.users_view import UsersView
from ui.components.navbar import Navbar
from ui.components.appbar import Appbar


class App:
    
    def __init__(self, page: ft.Page):
        self.page = page
        self.config = AppConfig()
        self._setup_page()
        self.page.on_route_change = self._load_views
        self.navigation_bar = Navbar(self.navbar_change)
        self.page.on_view_pop = self.view_pop
        self.page.go("/publications")
        
    
    def _setup_page(self):
        self.page.title = self.config.WINDOW_TITLE
        self.page.window.width = self.config.WINDOW_WIDTH
        self.page.window.height = self.config.WINDOW_HEIGHT
        self.page.theme_mode = self.config.THEME_MODE
        self.page.padding = 0
        self.page.spacing = 0

    def navbar_change(self, e: ft.ControlEvent):
        value = e.control.selected_index
        if value == 0:
            self.page.go("/publications")
        elif value == 1:
            self.page.go("/inventories")
        elif value == 2:
            self.page.go("/movements")
        elif value == 3:
            self.page.go("/users")

    def view_pop(self, e: ft.ViewPopEvent):
        self.page.views.pop()
        top_view = self.page.views[-1]
        self.page.go(top_view.route)

    def get_view(self, route: str):
        if route == "/publications":
            return ft.View(
                route="/publications",
                controls=[PublicationsView(self.config)],
                bgcolor=self.config.BG_COLOR,
                navigation_bar=self.navigation_bar,
                appbar=Appbar("Publicaciones")
            )
        elif route == "/inventories":
            return ft.View(
                route="/inventories",
                controls=[InventoriesView(self.config)],
                bgcolor=self.config.BG_COLOR,
                navigation_bar=self.navigation_bar,
                appbar=Appbar("Inventarios")
            )
        elif route == "/movements":
            return ft.View(
                route="/movements",
                controls=[MovementsView(self.config)],
                bgcolor=self.config.BG_COLOR,
                navigation_bar=self.navigation_bar,
                appbar=Appbar("Movimientos")
            )
        elif route == "/users":
            return ft.View(
                route="/users",
                controls=[UsersView(self.config)],
                bgcolor=self.config.BG_COLOR,
                navigation_bar=self.navigation_bar,
                appbar=Appbar("Usuarios")
            )

    def _load_views(self, e: ft.RouteChangeEvent):
        self.page.views.clear()
        self.page.views.append(self.get_view(e.route))
        self.page.update()