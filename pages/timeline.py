import flet as ft


def timeline_page():
    header = ft.Row([
        ft.Text("Project Timeline", size=24, weight=ft.FontWeight.BOLD),
        ft.Container(expand=True),
        ft.Text("Latest updates", size=12, color="#666666")
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    events = [
        ("Week 1", "Project Planning", "Defined scope, created initial designs, and set milestones."),
        ("Week 2", "UI Design", "Implemented main layout, navigation, and responsive cards."),
        ("Week 3", "MATLAB Integration", "Added MATLAB certificates and upload/view functionality."),
        ("Week 4", "Testing & Polish", "Fixed bugs, improved visuals, and prepared final demo."),
    ]

    rows = []
    for i, (when, title, desc) in enumerate(events):
        dot = ft.Container(
            content=ft.Icon(ft.Icons.FIBER_MANUAL_RECORD, size=12, color="#4B7BEC"),
            width=18,
            height=18,
        )

        left = ft.Column([
            ft.Text(when, weight=ft.FontWeight.BOLD),
            ft.Text(" ")
        ], width=120)

        # subtle alternating background for visual rhythm
        card_bg = "#ffffff" if i % 2 == 0 else "#f6fbff"
        card = ft.Card(
            content=ft.Container(
                content=ft.Column([
                    ft.Text(title, weight=ft.FontWeight.BOLD, color="#173f6b"),
                    ft.Text(desc, size=13, color="#444444")
                ], spacing=6),
                padding=14,
                bgcolor=card_bg
            ),
            elevation=3,
            width=640
        )

        rows.append(
            ft.Row([
                ft.Column([ft.Text(when, weight=ft.FontWeight.BOLD, color="#2f5a9e"), ft.Text(" ")], width=120),
                ft.Container(content=dot, width=24),
                card
            ], spacing=12, alignment=ft.MainAxisAlignment.START)
        )

    return ft.Column(controls=[header, ft.Divider()] + rows, spacing=16)