import flet as ft

from pages.home import home_page
from pages.timeline import timeline_page
from pages.matlab import matlab_page
from pages.blog import blog_page
from pages.github_evidence import github_page
from pages.contact import contact_page
from pages.sidebar import sidebar


def main(page: ft.Page):

    page.title = "Web Portfolio"
    page.scroll = ft.ScrollMode.AUTO

    header = ft.Row([
        ft.Column([ft.Text("Taleinawa Haipinge", size=18, weight=ft.FontWeight.BOLD), ft.Text("Web Portfolio", size=12, color="#666666")]),
        ft.Container(expand=True),
        ft.Container(ft.Icon(ft.Icons.ACCOUNT_CIRCLE, size=40), padding=6)
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    content = ft.Container(
        content=ft.Card(content=home_page(), elevation=2),
        expand=True,
        padding=20
    )

    def change_page(e):
        # keep compatibility with NavigationRail events
        selected = e.control.selected_index
        change_page_by_index(selected)

    def change_page_by_index(selected: int):
        if selected == 0:
            content.content = ft.Card(content=home_page(), elevation=2)

        elif selected == 1:
            content.content = ft.Card(content=timeline_page(), elevation=2)

        elif selected == 2:
            content.content = ft.Card(content=matlab_page(), elevation=2)

        elif selected == 3:
            content.content = ft.Card(content=blog_page(), elevation=2)

        elif selected == 4:
            content.content = ft.Card(content=github_page(), elevation=2)

        elif selected == 5:
            content.content = ft.Card(content=contact_page(), elevation=2)

        page.update()

    rail = sidebar(change_page_by_index)

    page.add(
        ft.Column([
            header,
            ft.Row(
                [
                    ft.Card(content=rail, elevation=2),
                    ft.VerticalDivider(width=1),
                    content
                ],
                expand=True
            )
        ], spacing=12)
    )

ft.run(main)