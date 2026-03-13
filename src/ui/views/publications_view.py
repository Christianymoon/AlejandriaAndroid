import flet as ft 
from core.config import AppConfig
from services.api import APIFunctions
from ui.components.forms import FormAddPublication
from utils.parsedata import parse_form_data


class PublicationsView:
    def __init__(self, config: AppConfig, page: ft.Page):
        self.page = page 
        self.config = config 
        self.api = APIFunctions()

    async def add_publication(self, e: ft.ControlEvent):
        await self.page.push_route("/add_publication")


    async def build(self):
        self.panel = ft.Container(
            content=ft.Row(
                [
                    ft.IconButton(icon=ft.Icons.ADD, icon_color=self.config.FG_COLOR, on_click=self.add_publication),
                    ft.IconButton(icon=ft.Icons.SEARCH, icon_color=self.config.FG_COLOR, on_click=lambda e: print("Search")),
                ],
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            bgcolor=self.config.ACCENT_COLOR,
            border_radius=12,
            padding=ft.Padding(left=15, right=5, top=5, bottom=5),
            margin=ft.Margin.only(bottom=20, top=10),
            border=ft.Border.all(1, ft.Colors.with_opacity(0.1, self.config.TEXT_SECONDARY)),
        )
        
        self.pub_list = ft.Column([], expand=True, scroll=ft.ScrollMode.AUTO)

        await self.build_pub_list()

        return ft.Container(
            content=ft.Column(
                [
                    self.panel,
                    self.pub_list,
                ]
            ),
            expand=True,
            bgcolor=self.config.BG_COLOR
        )


    async def build_pub_list(self):
        publications = await self.api.get_publications()
        self.pub_list.controls.clear()
        
        for publication in publications:
            # A more professional card design
            card = ft.Container(
            content=ft.Row(
                controls=[
                    # Leading section with icon
                    ft.Container(
                        content=ft.Icon(
                            ft.Icons.BOOK_ROUNDED, 
                            color=self.config.FG_COLOR,
                            size=24
                        ),
                        bgcolor=ft.Colors.with_opacity(0.1, self.config.FG_COLOR),
                        padding=12,
                        border_radius=12,
                    ),
                    # Middle section with text hierarchy
                    ft.Column(
                        controls=[
                            ft.Text(
                                publication["name"], 
                                color=self.config.TEXT_PRIMARY, 
                                size=16, 
                                weight=ft.FontWeight.W_600,
                                no_wrap=True,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Text(
                                f"Código: {publication['code']}", 
                                color=self.config.TEXT_SECONDARY, 
                                size=12,
                                weight=ft.FontWeight.W_400,
                            ),
                        ],
                        spacing=2,
                        expand=True,
                    ),
                    # Trailing section/Action hint
                    ft.Icon(
                        ft.Icons.CHEVRON_RIGHT_ROUNDED,
                        color=self.config.TEXT_SECONDARY,
                        size=20,
                    ),
                ],
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            data=publication["id"],
            bgcolor="#252525", # Slightly lighter than BG_COLOR for depth
            border_radius=16,
            padding=12,
            margin=ft.Margin.only(bottom=10, left=5, right=5),
            on_click=lambda e: print(e.control.data),
            # Subtle hover/active feel
            animate=ft.Animation(300, ft.AnimationCurve.DECELERATE),
        )
            self.pub_list.controls.append(card)



class AddPublicationView:
    def __init__(self, config: AppConfig, page: ft.Page):
        self.page = page 
        self.config = config 
        self.api = APIFunctions()
        self.form = FormAddPublication(config, page, "Agregar Publicacion")

    def submit_action(self, e: ft.ControlEvent):
        data = self.form.get_form_data()
        try: 
            parsed_data = parse_form_data(data)
            print(parsed_data)
            response = self.api.set_publication(parsed_data)
            print(response)
        except Exception as e:
            print(e) #TODO: Debugggin actions (not in production mode)


    async def build(self):
        self.form.on_submit(self.submit_action)
        return ft.Container(
            content=ft.Column(
                [
                    self.form.build(),
                ]
            ),
            expand=True,
        )