import flet as ft


def contact_page():
    header = ft.Row([
        ft.Text("Contact Me", size=22, weight=ft.FontWeight.BOLD),
        ft.Container(expand=True),
        ft.Text("Get in touch", size=12, color="#666666")
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    contacts = [
        ("Email", "225067234@students.na", "mailto:225067234@students.na", ft.Icons.EMAIL),
        ("GitHub", "https://github.com/yourusername", "https://github.com/yourusername", ft.Icons.CODE),
        ("LinkedIn", "https://linkedin.com/in/yourprofile", "https://linkedin.com/in/yourprofile", ft.Icons.PERSON)
    ]

    cards = []
    for i, (label, text, uri, icon) in enumerate(contacts):
        bg = "#ffffff" if i % 2 == 0 else "#f6fbff"
        row = ft.Row([
            ft.Row([ft.Icon(icon, color="#4B7BEC"), ft.Container(width=8)]),
            ft.Column([ft.Text(label, weight=ft.FontWeight.BOLD, color="#173f6b"), ft.Text(text, size=13, color="#666666")]),
            ft.Container(expand=True),
            ft.ElevatedButton("Open", on_click=lambda e, u=uri: e.page.launch_url(u), bgcolor="#4B7BEC")
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

        cards.append(ft.Card(content=ft.Container(content=row, padding=12, bgcolor=bg), elevation=2, width=760))

    return ft.Column(controls=[header, ft.Divider()] + cards, spacing=12)