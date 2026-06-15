import flet as ft
from pathlib import Path


def home_page():
    image_path = Path(__file__).resolve().parents[1] / "assets" / "pic1.jpeg"
    # profile image
    img_ctrl = ft.Image(src=str(image_path), width=200, height=200, fit="cover")

    # right-side column with title, profession, badges and CTAs
    right_col = ft.Column([
        ft.Text("Taleinawa Haipinge", size=34, weight=ft.FontWeight.BOLD, color="#0b3b66"),
        ft.Text("I am an Electrical Engineer", size=14, color="#4a4a4a"),
        ft.Text("Built Environment Student • Computer Programming", size=12, color="#777777"),
        ft.Row([
            ft.Container(ft.Text("Python", size=12), padding=ft.Padding(6, 4), bgcolor="#eef5ff", border_radius=6),
            ft.Container(ft.Text("MATLAB", size=12), padding=ft.Padding(6, 4), bgcolor="#eef5ff", border_radius=6),
            ft.Container(ft.Text("Flet", size=12), padding=ft.Padding(6, 4), bgcolor="#eef5ff", border_radius=6),
        ], spacing=8),
        ft.Row([
            ft.ElevatedButton("View Projects", on_click=lambda e: e.page.launch_url('https://github.com/Taleinawa-0511')),
            ft.ElevatedButton("Contact", on_click=lambda e: e.page.launch_url('mailto:225067234@students.na'))
        ], spacing=12)
    ], spacing=8, alignment=ft.MainAxisAlignment.START)

    hero = ft.Card(
        content=ft.Container(
            content=ft.Row([
                ft.Container(content=img_ctrl, width=200, height=200),
                ft.Container(content=right_col, padding=16, expand=True)
            ], spacing=20),
            padding=18,
            width=920,
        ),
        elevation=6
    )

    intro = ft.Container(
        content=ft.Text("A concise portfolio showcasing projects, timelines and MATLAB achievements.", size=16, color="#333333"),
        padding=ft.Padding(12, 8),
        bgcolor="#fbfdff",
        border_radius=8
    )

    skills = ft.Row([
        ft.TextButton("Python"),
        ft.TextButton("MATLAB"),
        ft.TextButton("Flet")
    ], spacing=8)

    return ft.Column(controls=[hero, intro, skills], spacing=20)
