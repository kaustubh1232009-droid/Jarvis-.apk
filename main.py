import flet as ft
import requests

def main(page: ft.Page):
    page.title = "J.A.R.V.I.S"
    page.bgcolor = "#020813"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    status = ft.Text("TAP CORE TO ACTIVATE", color="#00f0ff", size=14)

    def activate(e):
        status.value = "ACTIVATING JARVIS..."
        page.update()
        try:
            requests.get("http://127.0.0.1:5000/run", timeout=2)
            status.value = "JARVIS LISTENING"
        except Exception:
            status.value = "START TERMUX SERVER FIRST"
        page.update()

    core = ft.Container(
        content=ft.Text("JARVIS", color="#00f0ff", size=24, weight=ft.FontWeight.BOLD),
        width=200,
        height=200,
        border_radius=100,
        border=ft.Border.all(4, "#00f0ff"),
        alignment=ft.Alignment(0, 0),
        on_click=activate,
    )

    page.add(core, ft.Container(height=25), status)

ft.run(main)
