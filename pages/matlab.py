import asyncio
from pathlib import Path

import flet as ft


def matlab_page():
    header = ft.Row([
        ft.Text("MATLAB Achievement Hub", size=22, weight=ft.FontWeight.BOLD),
        ft.Container(expand=True),
        ft.Text("Certificates", size=12, color="#666666")
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    asset_dir = Path(__file__).resolve().parents[1] / "assets" / "matlab"
    share = ft.Share()
    cards = []

    def show_error(e, message):
        try:
            e.page.snack_bar = ft.SnackBar(ft.Text(message))
            e.page.snack_bar.open()
            e.page.update()
        except Exception:
            pass

    def open_file(e, file_path: str):
        async def do_share():
            try:
                with open(file_path, "rb") as f:
                    data = f.read()
                await share.share_files([
                    ft.ShareFile.from_bytes(data, mime_type="application/pdf", name=Path(file_path).name)
                ])
            except Exception as ex:
                show_error(e, f"Failed to download file: {ex}")

        asyncio.create_task(do_share())

    if asset_dir.is_dir():
        pdfs = [p for p in sorted(asset_dir.iterdir()) if p.is_file() and p.suffix.lower() == ".pdf"]
        for i, pdf_path in enumerate(pdfs):
            file_path = str(pdf_path.resolve())
            bg = "#ffffff" if i % 2 == 0 else "#f6fbff"

            row = ft.Row([
                ft.Row([ft.Icon(ft.Icons.DESCRIPTION, color="#4B7BEC"), ft.Container(width=8)]),
                ft.Column([ft.Text(pdf_path.name, weight=ft.FontWeight.BOLD, color="#173f6b"), ft.Text("PDF certificate", size=12, color="#666666")]),
                ft.Container(expand=True),
                ft.ElevatedButton("Download", on_click=lambda e, p=file_path: open_file(e, p), bgcolor="#4B7BEC")
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

            cards.append(
                ft.Card(content=ft.Container(content=row, padding=12, bgcolor=bg), elevation=2, width=760)
            )

    if not cards:
        cards = [ft.Text("No MATLAB PDFs found in assets/matlab", color="#666666")]

    return ft.Column(controls=[header, ft.Divider()] + cards, spacing=12)