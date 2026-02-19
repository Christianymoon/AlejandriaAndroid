import flet as ft
from core.app import App
import asyncio

async def main(page: ft.Page):
    app = App(page)
    await page.push_route("/publications")


if __name__ == "__main__":
    ft.run(main)

