import flet as ft
import urllib.request
import json
import datetime
import asyncio
import math

API = "http://127.0.0.1:5000"

def hit_api(endpoint, timeout=1.5):
    req = urllib.request.urlopen(f"{API}{endpoint}", timeout=timeout)
    return req.read().decode("utf-8")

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
                    padding=ft.Padding.symmetric(horizontal=26, vertical=5),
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

    prompt_text = ft.Text("How can I help you, Sir?", size=14, color="#e6fbff", weight=ft.FontWeight.W_500)

    def send_cmd(cmd_key, label):
        def handler(e):
            nonlocal active_stage
            active_stage = "PROCESSING"
            prompt_text.value = f"Running: {label}..."
            page.update()
            try:
                hit_api(f"/cmd/{cmd_key}", timeout=2)
                prompt_text.value = f"{label} executed"
            except Exception:
                prompt_text.value = "Start Termux server first"
            page.update()
        return handler

    def cmd_btn(icon, label, key):
        return ft.Container(
            padding=ft.Padding.symmetric(vertical=4, horizontal=4),
            border_radius=6,
            ink=True,
            on_click=send_cmd(key, label),
            content=ft.Row(
                spacing=6,
                controls=[
                    ft.Icon(icon, color=CYAN, size=14),
                    ft.Text(label, size=9.5, color="#e0faff", weight=ft.FontWeight.W_500),
                ],
            ),
        )

    commands_card = ft.Container(
        expand=1,
        padding=10,
        border_radius=10,
        border=ft.Border.all(1, BORDER),
        bgcolor=CARD,
        content=ft.Column(
            spacing=4,
            controls=[
                ft.Text("COMMANDS", size=11, color=CYAN, weight=ft.FontWeight.BOLD),
                cmd_btn(ft.Icons.APPS, "OPEN APPS", "apps"),
                cmd_btn(ft.Icons.SEARCH, "SEARCH WEB", "search"),
                cmd_btn(ft.Icons.SETTINGS_REMOTE, "CONTROL SYSTEM", "system"),
                cmd_btn(ft.Icons.MUSIC_NOTE, "PLAY MUSIC", "music"),
                cmd_btn(ft.Icons.INFO_OUTLINE, "GET INFORMATION", "info"),
                cmd_btn(ft.Icons.FOLDER_OPEN, "MANAGE FILES", "files"),
                cmd_btn(ft.Icons.AUTO_MODE, "AUTOMATE TASKS", "automate"),
            ],
        ),
    )

    cpu_bar = ft.ProgressBar(value=0.24, color=CYAN, bgcolor="#0d2a45", height=5, border_radius=3)
    ram_bar = ft.ProgressBar(value=0.42, color=CYAN, bgcolor="#0d2a45", height=5, border_radius=3)
    sto_bar = ft.ProgressBar(value=0.61, color=CYAN, bgcolor="#0d2a45", height=5, border_radius=3)
    net_bar = ft.ProgressBar(value=0.86, color=CYAN, bgcolor="#0d2a45", height=5, border_radius=3)

    cpu_txt = ft.Text("24%", size=9, color=CYAN)
    ram_txt = ft.Text("42%", size=9, color=CYAN)
    sto_txt = ft.Text("61%", size=9, color=CYAN)
    net_txt = ft.Text("86%", size=9, color=CYAN)

    def stat_row(title, bar, txt):
        return ft.Column(
            spacing=2,
            controls=[
                ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=[ft.Text(title, size=9, color="#b8ecff"), txt]),
                bar,
            ],
        )

    sys_card = ft.Container(
        padding=9,
        border_radius=10,
        border=ft.Border.all(1, BORDER),
        bgcolor=CARD,
        content=ft.Column(
            spacing=4,
            controls=[
                ft.Text("SYSTEM STATUS", size=11, color=CYAN, weight=ft.FontWeight.BOLD),
                stat_row("CPU", cpu_bar, cpu_txt),
                stat_row("RAM", ram_bar, ram_txt),
                stat_row("STORAGE", sto_bar, sto_txt),
                stat_row("NETWORK", net_bar, net_txt),
            ],
        ),
    )

    now = datetime.datetime.now()
    date_txt = ft.Text(now.strftime("%a, %b %d, %Y").upper(), size=8.5, color="#d8f8ff")
    time_txt = ft.Text(now.strftime("%I:%M %p"), size=9.5, color=CYAN, weight=ft.FontWeight.BOLD)

    today_card = ft.Container(
        padding=9,
        border_radius=10,
        border=ft.Border.all(1, BORDER),
        bgcolor=CARD,
        content=ft.Column(
            spacing=4,
            controls=[
                ft.Text("TODAY", size=11, color=CYAN, weight=ft.FontWeight.BOLD),
                ft.Row(spacing=5, controls=[ft.Icon(ft.Icons.CALENDAR_TODAY, size=11, color=CYAN), date_txt]),
                ft.Row(spacing=5, controls=[ft.Icon(ft.Icons.ACCESS_TIME, size=11, color=CYAN), time_txt]),
                ft.Row(spacing=5, controls=[ft.Icon(ft.Icons.WB_SUNNY_OUTLINED, size=11, color=CYAN), ft.Text("28°C | Clear Sky", size=8.5, color="#d8f8ff")]),
                ft.Row(spacing=5, controls=[ft.Icon(ft.Icons.LOCATION_ON_OUTLINED, size=11, color=CYAN), ft.Text("Kabnur, Maharashtra", size=8.5, color="#d8f8ff")]),
            ],
        ),
    )

    def activate_voice(e):
        nonlocal is_listening, active_stage, voice_level
        is_listening = True
        active_stage = "ANALYZING"
        voice_level = 0.85
        listen_title.value = "LISTENING..."
        prompt_text.value = "Speak your command, Sir..."
        page.update()
        try:
            hit_api("/run", timeout=2)
        except Exception:
            is_listening = False
            listen_title.value = "OFFLINE — START TERMUX"
            prompt_text.value = "Run python ~/jarvis_app.py"
            page.update()

    mic_bar = ft.Container(
        padding=ft.Padding.symmetric(horizontal=12, vertical=8),
        border_radius=30,
        border=ft.Border.all(2, CYAN),
        bgcolor="#071c30",
        shadow=ft.BoxShadow(blur_radius=18, color="#5500f0ff"),
        on_click=activate_voice,
        content=ft.Row(
            spacing=10,
            controls=[
                ft.Container(
                    width=40,
                    height=40,
                    border_radius=20,
                    border=ft.Border.all(2, CYAN),
                    bgcolor="#1800f0ff",
                    alignment=ft.Alignment(0, 0),
                    content=ft.Icon(ft.Icons.MIC, color="#ffffff", size=20),
                ),
                prompt_text,
            ],
        ),
    )

    async def hud_loop():
        nonlocal voice_level, is_listening, active_stage
        tick = 0
        while True:
            tick += 1
            if tick % 4 == 0:
                try:
                    raw = hit_api("/status", timeout=0.5)
                    r = json.loads(raw)
                    cpu_bar.value = r["cpu"] / 100
                    cpu_txt.value = f"{r['cpu']}%"
                    ram_bar.value = r["ram"] / 100
                    ram_txt.value = f"{r['ram']}%"
                    sto_bar.value = r["storage"] / 100
                    sto_txt.value = f"{r['storage']}%"
                    voice_level = r["level"]
                    is_listening = r["listening"]
                    active_stage = r["status"]
                except Exception:
                    pass

            mid = num_bars // 2
            for i, bar in enumerate(wave_bars):
                dist = abs(i - mid) / mid
                envelope = math.cos(dist * (math.pi / 2)) ** 1.6
                ripple = abs(math.sin((tick * 0.6) + (i * 0.45)))
                amp = voice_level if is_listening else 0.14
                bar.height = max(3, int(36 * envelope * ripple * amp))

            for st, dot in stage_dots.items():
                dot.color = CYAN if st == active_stage else "#1f4d66"

            now_live = datetime.datetime.now()
            date_txt.value = now_live.strftime("%a, %b %d, %Y").upper()
            time_txt.value = now_live.strftime("%I:%M %p")
            page.update()
            await asyncio.sleep(0.15)

    page.add(
        ft.Column(
            spacing=8,
            controls=[
                hero,
                radar_row,
                waveform_card,
                ft.Row(
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    controls=[commands_card, ft.Column(expand=1, spacing=8, controls=[sys_card, today_card])],
                ),
                mic_bar,
            ],
        )
    )
    page.run_task(hud_loop)

ft.run(main)
    
