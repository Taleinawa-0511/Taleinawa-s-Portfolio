import flet as ft
import os
import webbrowser
from pathlib import Path


def matlab_page():
    header = ft.Row([
        ft.Text("MATLAB Achievement Hub", size=22, weight=ft.FontWeight.BOLD),
        ft.Container(expand=True),
        ft.Text("Certificates", size=12, color="#666666")
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    ASSET_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "matlab")
    cards = []

    def open_file(e, file_path):
        try:
            if os.name == "nt":
                os.startfile(file_path)
            else:
                webbrowser.open(Path(file_path).resolve().as_uri())
        except Exception as ex:
            try:
                e.page.snack_bar = ft.SnackBar(ft.Text(f"Failed to open file: {ex}"))
                e.page.snack_bar.open()
            except Exception:
                pass

    if os.path.isdir(ASSET_DIR):
        pdfs = [f for f in sorted(os.listdir(ASSET_DIR)) if f.lower().endswith('.pdf')]
        for i, fname in enumerate(pdfs):
            file_path = str((Path(ASSET_DIR) / fname).resolve())
            bg = "#ffffff" if i % 2 == 0 else "#f6fbff"

            row = ft.Row([
                ft.Row([ft.Icon(ft.Icons.DESCRIPTION, color="#4B7BEC"), ft.Container(width=8)]),
                ft.Column([ft.Text(fname, weight=ft.FontWeight.BOLD, color="#173f6b"), ft.Text("PDF certificate", size=12, color="#666666")]),
                ft.Container(expand=True),
                ft.ElevatedButton("Open", on_click=lambda e, p=file_path: open_file(e, p), bgcolor="#4B7BEC")
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

            cards.append(
                ft.Card(content=ft.Container(content=row, padding=12, bgcolor=bg), elevation=2, width=760)
            )

    if not cards:
        cards = [ft.Text("No MATLAB PDFs found in assets/matlab", color="#666666")]

    return ft.Column(controls=[header, ft.Divider()] + cards, spacing=12)