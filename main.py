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
    page.bgcolor = "#000000"
    page.padding = 0

    HERO_IMG = "1000359930.jpg"
    EDGE_IMG = "1000359929.jpg"

    CYAN = "#38d6ff"
    CYAN_BRIGHT = "#8be9ff"
    CYAN_GLOW = "#4438d6ff"
    BORDER = "#5538d6ff"
    CARD = "#cc050d17"
    BAR_BG = "#0b2036"
    TEXT_MAIN = "#dff6ff"

    voice_level = 0.12
    is_listening = False
    active_stage = "READY"

    hero = ft.Container(
        height=205,
        border_radius=8,
        border=ft.Border.all(1, BORDER),
        bgcolor="#00000000",
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        shadow=ft.BoxShadow(blur_radius=22, color="#3338d6ff"),
        content=ft.Stack(
            controls=[
                ft.Container(
                    width=420,
                    height=205,
                    alignment=ft.Alignment(0, -0.15),
                    content=ft.Image(
                        src=HERO_IMG,
                        width=420,
                        height=205,
                        fit=ft.BoxFit.CONTAIN,
                    ),
                ),
                ft.Container(
                    alignment=ft.Alignment(0, 1),
                    height=205,
                    gradient=ft.LinearGradient(
                        begin=ft.Alignment(0, 0.35),
                        end=ft.Alignment(0, 1.0),
                        colors=["#00000000", "#bb000000", "#ee000000"],
                    ),
                ),
                ft.Container(
                    alignment=ft.Alignment(0, 0.95),
                    content=ft.Container(
                        padding=ft.Padding.symmetric(horizontal=26, vertical=4),
                        border_radius=6,
                        border=ft.Border.all(1.2, CYAN),
                        bgcolor="#e604101e",
                        shadow=ft.BoxShadow(blur_radius=16, color=CYAN_GLOW),
                        content=ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=1,
                            controls=[
                                ft.Text("J A R V I S", size=19, weight=ft.FontWeight.BOLD, color="#ffffff"),
                                ft.Text("YOUR AI ASSISTANT", size=7.5, color=CYAN, weight=ft.FontWeight.W_600),
                            ],
                        ),
                    ),
                ),
            ]
        ),
    )

    left_grid_box = ft.Container(
        height=42,
        padding=6,
        border_radius=6,
        border=ft.Border.all(1, BORDER),
        bgcolor=CARD,
        alignment=ft.Alignment(0, 0),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_EVENLY,
            controls=[
                ft.Container(width=1, height=26, bgcolor="#2238d6ff") for _ in range(14)
            ],
        ),
    )

    listen_title = ft.Text("LISTENING...", size=10, color=CYAN_BRIGHT, weight=ft.FontWeight.W_600)
    num_bars = 29
    wave_bars = [
        ft.Container(width=2.2, height=3, bgcolor=CYAN, border_radius=1)
        for _ in range(num_bars)
    ]
    left_wave_box = ft.Container(
        height=88,
        padding=8,
        border_radius=6,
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
                    height=44,
                ),
            ],
        ),
    )

    prompt_text = ft.Text("How can I help you, Sir?", size=13.5, color=TEXT_MAIN, weight=ft.FontWeight.W_500)

    def send_cmd(cmd_key, label):
        def handler(e):
            nonlocal active_stage
            active_stage = "PROCESSING"
            prompt_text.value = f"{label}..."
            page.update()
            try:
                hit_api(f"/cmd/{cmd_key}", timeout=2)
                prompt_text.value = f"{label} executed"
            except Exception:
                prompt_text.value = "Start Termux server"
            page.update()
        return handler

    def cmd_btn(icon, label, key):
        return ft.Container(
            padding=ft.Padding.symmetric(vertical=4, horizontal=2),
            border_radius=4,
            ink=True,
            on_click=send_cmd(key, label),
            content=ft.Row(
                spacing=6,
                controls=[
                    ft.Icon(icon, color=CYAN, size=13),
                    ft.Text(label, size=8.8, color=TEXT_MAIN, weight=ft.FontWeight.W_500),
                ],
            ),
        )

    left_commands_box = ft.Container(
        padding=9,
        border_radius=6,
        border=ft.Border.all(1, BORDER),
        bgcolor=CARD,
        content=ft.Column(
            spacing=3.5,
            controls=[
                ft.Text("COMMANDS", size=10, color=CYAN_BRIGHT, weight=ft.FontWeight.W_600),
                cmd_btn(ft.Icons.APPS, "OPEN APPS", "apps"),
                cmd_btn(ft.Icons.SEARCH, "SEARCH WEB", "search"),
                cmd_btn(ft.Icons.TV, "CONTROL SYSTEM", "system"),
                cmd_btn(ft.Icons.MUSIC_NOTE, "PLAY MUSIC", "music"),
                cmd_btn(ft.Icons.INFO_OUTLINE, "GET INFORMATION", "info"),
                cmd_btn(ft.Icons.FOLDER_OUTLINED, "MANAGE FILES", "files"),
                cmd_btn(ft.Icons.SETTINGS_OUTLINED, "AUTOMATE TASKS", "automate"),
            ],
        ),
    )

    left_column = ft.Column(
        expand=1,
        spacing=6,
        controls=[left_grid_box, left_wave_box, left_commands_box],
    )

    stage_dots = {}
    stage_rows = []
    for st in ["ANALYZING", "PROCESSING", "LEARNING", "READY"]:
        dot = ft.Icon(
            ft.Icons.RADIO_BUTTON_CHECKED,
            size=10,
            color=CYAN if st == "READY" else "#1c4966",
        )
        stage_dots[st] = dot
        stage_rows.append(
            ft.Row(spacing=5, controls=[dot, ft.Text(st, size=8, color=TEXT_MAIN, weight=ft.FontWeight.W_500)])
        )

    right_radar_box = ft.Container(
        height=96,
        padding=8,
        border_radius=6,
        border=ft.Border.all(1, BORDER),
        bgcolor=CARD,
        content=ft.Row(
            spacing=8,
            controls=[
                ft.Container(
                    width=54,
                    height=54,
                    border_radius=27,
                    border=ft.Border.all(1.5, CYAN),
                    bgcolor="#09223b",
                    alignment=ft.Alignment(0, 0),
                    shadow=ft.BoxShadow(blur_radius=12, color=CYAN_GLOW),
                    content=ft.Icon(ft.Icons.PUBLIC, color=CYAN_BRIGHT, size=32),
                ),
                ft.Column(spacing=3.5, alignment=ft.MainAxisAlignment.CENTER, controls=stage_rows),
            ],
        ),
    )

    cpu_bar = ft.ProgressBar(value=0.24, color=CYAN, bgcolor=BAR_BG, height=4.5, border_radius=2)
    ram_bar = ft.ProgressBar(value=0.42, color=CYAN, bgcolor=BAR_BG, height=4.5, border_radius=2)
    sto_bar = ft.ProgressBar(value=0.61, color=CYAN, bgcolor=BAR_BG, height=4.5, border_radius=2)
    net_bar = ft.ProgressBar(value=0.86, color=CYAN, bgcolor=BAR_BG, height=4.5, border_radius=2)

    cpu_txt = ft.Text("24%", size=8.5, color=TEXT_MAIN)
    ram_txt = ft.Text("42%", size=8.5, color=TEXT_MAIN)
    sto_txt = ft.Text("61%", size=8.5, color=TEXT_MAIN)
    net_txt = ft.Text("86%", size=8.5, color=TEXT_MAIN)

    def stat_row(title, bar, txt):
        return ft.Row(
            spacing=6,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(width=52, content=ft.Text(title, size=8.2, color=TEXT_MAIN)),
                ft.Container(expand=1, content=bar),
                ft.Container(width=26, alignment=ft.Alignment(1, 0), content=txt),
            ],
        )

    right_status_box = ft.Container(
        padding=9,
        border_radius=6,
        border=ft.Border.all(1, BORDER),
        bgcolor=CARD,
        content=ft.Column(
            spacing=6,
            controls=[
                ft.Text("SYSTEM STATUS", size=10, color=CYAN_BRIGHT, weight=ft.FontWeight.W_600),
                stat_row("CPU", cpu_bar, cpu_txt),
                stat_row("RAM", ram_bar, ram_txt),
                stat_row("STORAGE", sto_bar, sto_txt),
                stat_row("NETWORK", net_bar, net_txt),
            ],
        ),
    )

    now = datetime.datetime.now()
    date_txt = ft.Text(now.strftime("%a, %b %d, %Y").upper(), size=8.2, color=TEXT_MAIN)
    time_txt = ft.Text(now.strftime("%I:%M %p"), size=8.5, color=TEXT_MAIN)

    right_today_box = ft.Container(
        padding=9,
        border_radius=6,
        border=ft.Border.all(1, BORDER),
        bgcolor=CARD,
        content=ft.Column(
            spacing=5.5,
            controls=[
                ft.Text("TODAY", size=10, color=CYAN_BRIGHT, weight=ft.FontWeight.W_600),
                ft.Row(spacing=6, controls=[ft.Icon(ft.Icons.CALENDAR_TODAY_OUTLINED, size=11, color=CYAN), date_txt]),
                ft.Row(spacing=6, controls=[ft.Icon(ft.Icons.ACCESS_TIME, size=11, color=CYAN), time_txt]),
                ft.Row(spacing=6, controls=[ft.Icon(ft.Icons.CLOUD_OUTLINED, size=11, color=CYAN), ft.Text("28°C  |  Clear Sky", size=8.2, color=TEXT_MAIN)]),
                ft.Row(spacing=6, controls=[ft.Icon(ft.Icons.LOCATION_ON_OUTLINED, size=11, color=CYAN), ft.Text("Kabnur, Maharashtra", size=8.2, color=TEXT_MAIN)]),
            ],
        ),
    )

    right_column = ft.Column(
        expand=1,
        spacing=6,
        controls=[right_radar_box, right_status_box, right_today_box],
    )

    def activate_voice(e):
        nonlocal is_listening, active_stage, voice_level
        is_listening = True
        active_stage = "ANALYZING"
        voice_level = 0.92
        listen_title.value = "LISTENING..."
        prompt_text.value = "Listening, Sir..."
        page.update()
        try:
            hit_api("/run", timeout=2)
        except Exception:
            is_listening = False
            listen_title.value = "STANDBY..."
            prompt_text.value = "Start Termux server"
            page.update()

    mic_bar = ft.Container(
        padding=ft.Padding.symmetric(horizontal=10, vertical=7),
        border_radius=30,
        border=ft.Border.all(1.8, CYAN),
        bgcolor="#dd051324",
        shadow=ft.BoxShadow(blur_radius=18, color=CYAN_GLOW),
        on_click=activate_voice,
        content=ft.Row(
            spacing=12,
            controls=[
                ft.Container(
                    width=38,
                    height=38,
                    border_radius=19,
                    border=ft.Border.all(1.5, CYAN_BRIGHT),
                    bgcolor="#1c38d6ff",
                    alignment=ft.Alignment(0, 0),
                    content=ft.Icon(ft.Icons.MIC, color="#ffffff", size=20),
                ),
                ft.Container(expand=1, content=prompt_text),
                ft.Icon(ft.Icons.AUTO_AWESOME, color="#234e6e", size=18),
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
                envelope = math.cos(dist * (math.pi / 2)) ** 2.0
                ripple = abs(math.sin((tick * 0.6) + (i * 0.42)))
                amp = voice_level if is_listening else 0.16
                bar.height = max(2, int(42 * envelope * ripple * amp))

            for st, dot in stage_dots.items():
                dot.color = CYAN if st == active_stage else "#1c4966"

            now_live = datetime.datetime.now()
            date_txt.value = now_live.strftime("%a, %b %d, %Y").upper()
            time_txt.value = now_live.strftime("%I:%M %p")
            page.update()
            await asyncio.sleep(0.15)

    root_stack = ft.Stack(
        expand=True,
        controls=[
            ft.Image(
                src=EDGE_IMG,
                fit=ft.BoxFit.FILL,
                expand=True,
            ),
            ft.Container(
                expand=True,
                padding=ft.Padding.symmetric(horizontal=12, vertical=10),
                content=ft.Column(
                    spacing=6,
                    scroll=ft.ScrollMode.AUTO,
                    controls=[
                        hero,
                        ft.Row(
                            spacing=6,
                            vertical_alignment=ft.CrossAxisAlignment.START,
                            controls=[left_column, right_column],
                        ),
                        mic_bar,
                    ],
                ),
            ),
        ],
    )

    page.add(ft.Container(expand=True, content=root_stack))
    page.run_task(hud_loop)

ft.run(main)
    
