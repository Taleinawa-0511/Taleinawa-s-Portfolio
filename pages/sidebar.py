import flet as ft


def sidebar(change_page_by_index):
    return ft.Column(
        controls=[
            ft.Container(
                content=ft.ElevatedButton(content=ft.Row([ft.Icon(ft.Icons.HOME), ft.Text("Home")]), on_click=lambda e, i=0: change_page_by_index(i)),
                padding=8
            ),
            ft.Container(
                content=ft.ElevatedButton(content=ft.Row([ft.Icon(ft.Icons.TIMELINE), ft.Text("Timeline")]), on_click=lambda e, i=1: change_page_by_index(i)),
                padding=8
            ),
            ft.Container(
                content=ft.ElevatedButton(content=ft.Row([ft.Icon(ft.Icons.SCHOOL), ft.Text("MATLAB")]), on_click=lambda e, i=2: change_page_by_index(i)),
                padding=8
            ),
            ft.Container(
                content=ft.ElevatedButton(content=ft.Row([ft.Icon(ft.Icons.ARTICLE), ft.Text("Blog")]), on_click=lambda e, i=3: change_page_by_index(i)),
                padding=8
            ),
            ft.Container(
                content=ft.ElevatedButton(content=ft.Row([ft.Icon(ft.Icons.CODE), ft.Text("GitHub")]), on_click=lambda e, i=4: change_page_by_index(i)),
                padding=8
            ),
            ft.Container(
                content=ft.ElevatedButton(content=ft.Row([ft.Icon(ft.Icons.CONTACT_PAGE), ft.Text("Contact")]), on_click=lambda e, i=5: change_page_by_index(i)),
                padding=8
            ),
        ],
        spacing=6,
        tight=True,
        alignment=ft.MainAxisAlignment.START,
    )
