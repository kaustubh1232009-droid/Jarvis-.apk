import flet as ft
import requests
import datetime
import asyncio
import math

API = "http://127.0.0.1:5000"

def main(page: ft.Page):
    page.title = "J.A.R.V.I.S"
    page.bgcolor = "#030a14"
    page.padding = 10
    page.scroll = ft.ScrollMode.AUTO

    CYAN = "#00f0ff"
    BORDER = "#5500f0ff"
    CARD = "#061322"

    voice_level = 0.1
    is_listening = False
    active_stage = "READY"

    hero = ft.Container(
        padding=12,
        border_radius=12,
        border=ft.Border.all(1.5, CYAN),
        bgcolor=CARD,
        shadow=ft.BoxShadow(blur_radius=20, color="#4400f0ff"),
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=8,
            controls=[
                ft.Container(
                    width=105,
                    height=105,
                    border_radius=53,
                    border=ft.Border.all(3, CYAN),
                    bgcolor="#092138",
                    alignment=ft.Alignment(0, 0),
                    shadow=ft.BoxShadow(blur_radius=25, color="#7700f0ff"),
                    content=ft.Container(
                        width=58,
                        height=58,
                        border_radius=29,
                        border=ft.Border.all(2, "#ffffff"),
                        bgcolor="#2200f0ff",
                        alignment=ft.Alignment(0, 0),
                        content=ft.Icon(ft.Icons.SHIELD_MOON, color=CYAN, size=30),
                    ),
                ),
                ft.Container(
                    padding=ft.padding.symmetric(horizontal=26, vertical=5),
                    border_radius=8,
                    border=ft.Border.all(1.5, CYAN),
                    bgcolor="#081c30",
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=1,
                        controls=[
                            ft.Text("J A R V I S", size=20, weight=ft.FontWeight.BOLD, color="#ffffff"),
                            ft.Text("YOUR AI ASSISTANT", size=8, color=CYAN, weight=ft.FontWeight.W_600),
                        ],
                    ),
                ),
            ],
        ),
    )

    stage_dots = {}
    stage_rows = []
    for st in ["ANALYZING", "PROCESSING", "LEARNING", "READY"]:
        dot = ft.Icon(ft.Icons.RADIO_BUTTON_CHECKED, size=12, color=CYAN if st == "READY" else "#1f4d66")
        stage_dots[st] = dot
        stage_rows.append(
            ft.Row(spacing=6, controls=[dot, ft.Text(st, size=9, color="#d6f7ff", weight=ft.FontWeight.W_500)])
        )

    radar_row = ft.Row(
        spacing=8,
        controls=[
            ft.Container(
                expand=1,
                height=86,
                border_radius=10,
                border=ft.Border.all(1, BORDER),
                bgcolor=CARD,
                alignment=ft.Alignment(0, 0),
                content=ft.Icon(ft.Icons.GRAPHIC_EQ, color="#256d85", size=44),
            ),
            ft.Container(
                expand=1,
                height=86,
                padding=8,
                border_radius=10,
                border=ft.Border.all(1, BORDER),
                bgcolor=CARD,
                content=ft.Row(
                    spacing=8,
                    controls=[
                        ft.Container(
                            width=44,
                            height=44,
                            border_radius=22,
                            border=ft.Border.all(2, CYAN),
                            alignment=ft.Alignment(0, 0),
                            content=ft.Icon(ft.Icons.PUBLIC, color=CYAN, size=24),
                        ),
                        ft.Column(spacing=3, alignment=ft.MainAxisAlignment.CENTER, controls=stage_rows),
                    ],
                ),
            ),
        ],
    )

    listen_title = ft.Text("STANDBY...", size=11, color=CYAN, weight=ft.FontWeight.BOLD)
    num_bars = 33
    wave_bars = [
        ft.Container(width=3.5, height=4, bgcolor=CYAN, border_radius=2)
        for _ in range(num_bars)
    ]
    waveform_card = ft.Container(
        padding=10,
        border_radius=10,
        border=ft.Border.all(1, BORDER),
        bgcolor=CARD,
        content=ft.Column(
            spacing=6,
            controls=[
                listen_title,
                ft.Row(
                    controls=wave_bars,
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    height=38,
                ),
            ],
        ),
    )

    prompt_text = ft.Text("How can I help you, Sir?", size=
    
