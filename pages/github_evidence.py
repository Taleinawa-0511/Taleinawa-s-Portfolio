import flet as ft


def github_page():
    header = ft.Row([
        ft.Text("GitHub Evidence", size=22, weight=ft.FontWeight.BOLD),
        ft.Container(expand=True),
        ft.Text("Repository highlights", size=12, color="#666666")
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    repos = [
        ("portfolio", "Live UI portfolio built with Flet", "https://github.com/yourusername/portfolio"),
        ("matlab-projects", "MATLAB exercises and certificates", "https://github.com/yourusername/matlab-projects"),
    ]

    cards = []
    for i, (name, desc, uri) in enumerate(repos):
        bg = "#ffffff" if i % 2 == 0 else "#f6fbff"
        row = ft.Row([
            ft.Row([ft.Icon(ft.Icons.CODE, color="#4B7BEC"), ft.Container(width=8)]),
            ft.Column([ft.Text(name, weight=ft.FontWeight.BOLD, color="#173f6b"), ft.Text(desc, size=13, color="#666666")]),
            ft.Container(expand=True),
            ft.ElevatedButton("View", on_click=lambda e, u=uri: e.page.launch_url(u), bgcolor="#4B7BEC")
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

        cards.append(ft.Card(content=ft.Container(content=row, padding=12, bgcolor=bg), elevation=2, width=760))

    summary = ft.Card(content=ft.Container(content=ft.Column([ft.Text("Summary", weight=ft.FontWeight.BOLD), ft.Text("Commit history, PRs, and impact metrics are available in each repository." , size=13)], spacing=8), padding=12), elevation=2, width=760)

    return ft.Column(controls=[header, ft.Divider(), summary] + cards, spacing=12)