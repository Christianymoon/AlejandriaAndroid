import flet as ft
from core.config import AppConfig
from ui.views.publications_view import PublicationsView, AddPublicationView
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
    
    def _setup_page(self):
        self.page.title = self.config.WINDOW_TITLE
        self.page.window.width = self.config.WINDOW_WIDTH
        self.page.window.height = self.config.WINDOW_HEIGHT
        self.page.theme_mode = self.config.THEME_MODE
        self.page.padding = 0
        self.page.spacing = 0

    async def navbar_change(self, e: ft.ControlEvent):
        value = e.control.selected_index
        if value == 0:
            await self.page.push_route("/publications")
        elif value == 1:
            await self.page.push_route("/inventories")
        elif value == 2:
            await self.page.push_route("/movements")
        elif value == 3:
            await self.page.push_route("/users")

    async def view_pop(self, e: ft.ViewPopEvent):
        self.page.views.pop()
        top_view = self.page.views[-1]
        await self.page.push_route(top_view.route)

    async def get_view(self, route: str):
        # PUBLICATIONS 

        if route == "/publications":
            view = PublicationsView(self.config, self.page)
            return ft.View(
                route="/publications",
                controls=[await view.build()],
                bgcolor=self.config.BG_COLOR,
                navigation_bar=self.navigation_bar,
                appbar=Appbar("Publicaciones")
            )

        if route == "/add_publication":
            view = AddPublicationView(self.config, self.page)
            return ft.View(
                route="/add_publication",
                controls=[await view.build()],
                bgcolor=self.config.BG_COLOR,
                navigation_bar=self.navigation_bar,
                appbar=Appbar("Agregar Publicacion")
            )

        elif route == "/inventories":
            view = InventoriesView(self.config, self.page)
            return ft.View(
                route="/inventories",
                controls=[await view.build()],
                bgcolor=self.config.BG_COLOR,
                navigation_bar=self.navigation_bar,
                appbar=Appbar("Inventarios")
            )
        elif route == "/movements":
            view = MovementsView(self.config, self.page)
            return ft.View(
                route="/movements",
                controls=[await view.build()],
                bgcolor=self.config.BG_COLOR,
                navigation_bar=self.navigation_bar,
                appbar=Appbar("Movimientos")
            )
        elif route == "/users":
            view = UsersView(self.config, self.page)
            return ft.View(
                route="/users",
                controls=[await view.build()],
                bgcolor=self.config.BG_COLOR,
                navigation_bar=self.navigation_bar,
                appbar=Appbar("Usuarios")
            )

    async def _load_views(self, e: ft.RouteChangeEvent):
        self.page.views.clear()
        self.page.views.append(await self.get_view(e.route))
        self.page.update()
