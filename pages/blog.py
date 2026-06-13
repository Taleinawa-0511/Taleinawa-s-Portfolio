import flet as ft


def blog_page():
    header = ft.Row([
        ft.Text("Technical Blog", size=22, weight=ft.FontWeight.BOLD),
        ft.Container(expand=True),
        ft.Text("Latest posts", size=12, color="#666666")
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    posts = [
        ("Understanding Arrays", "A short guide to arrays and matrix operations in MATLAB."),
        ("Plotting Data", "How to create effective MATLAB plots for exploration."),
        ("Small Web Tools", "Building lightweight UI with Flet and Python."),
    ]

    cards = []
    for i, (title, summary) in enumerate(posts):
        bg = "#ffffff" if i % 2 == 0 else "#f6fbff"
        cards.append(
            ft.Card(
                content=ft.Container(
                    content=ft.Column([
                        ft.Text(title, weight=ft.FontWeight.BOLD, color="#173f6b"),
                        ft.Text(summary, size=13, color="#444444")
                    ], spacing=8),
                    padding=14,
                    bgcolor=bg
                ),
                elevation=2,
                width=760
            )
        )

    return ft.Column(controls=[header, ft.Divider()] + cards, spacing=12)