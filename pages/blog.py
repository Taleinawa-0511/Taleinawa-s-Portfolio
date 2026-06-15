import flet as ft


def blog_page():
    header = ft.Row([
        ft.Text("Technical Blog", size=22, weight=ft.FontWeight.BOLD),
        ft.Container(expand=True),
        ft.Text("Latest posts", size=12, color="#666666")
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    posts = [
        {
            "title": "Understanding Arrays",
            "summary": "A short guide to arrays and matrix operations in MATLAB.",
            "content": "Arrays and matrices are fundamental in MATLAB. This post covers indexing, slicing, and basic operations.\n\nA = [1,2,3;4,5,6]\nB = A'",
            "tags": ["MATLAB", "Arrays"]
        },
        {
            "title": "Plotting Data",
            "summary": "How to create effective MATLAB plots for exploration.",
            "content": "Good plotting practices: label axes, use legends, and choose readable colors.\n\nx = 0:0.1:10\ny = sin(x)\nplot(x,y)",
            "tags": ["MATLAB", "Visualization"]
        },
        {
            "title": "Small Web Tools",
            "summary": "Building lightweight UI with Flet and Python.",
            "content": "Flet makes it simple to build UI in Python. Use rows, columns, and cards for flexible layouts.",
            "tags": ["Flet", "Python"]
        }
    ]

    all_tags = sorted({t for p in posts for t in p["tags"]})
    posts_container = ft.Column()

    def open_post(e, post):
        def close_dialog(e):
            e.page.dialog.open = False
            e.page.update()

        dlg = ft.AlertDialog(
            title=ft.Text(post["title"], weight=ft.FontWeight.BOLD),
            content=ft.Container(ft.Text(post["content"], size=13), width=760),
            actions=[ft.TextButton("Close", on_click=close_dialog)]
        )
        e.page.dialog = dlg
        dlg.open = True
        e.page.update()

    def build_cards(filtered_posts):
        cards = []
        for i, p in enumerate(filtered_posts):
            bg = "#ffffff" if i % 2 == 0 else "#f6fbff"
            cards.append(
                ft.Card(
                    content=ft.Container(
                        content=ft.Column([
                            ft.Text(p["title"], weight=ft.FontWeight.BOLD, color="#173f6b"),
                            ft.Text(p["summary"], size=13, color="#444444"),
                            ft.Row([ft.Container(ft.Text(t, size=11), padding=ft.Padding(6, 2), bgcolor="#eef5ff", border_radius=6) for t in p["tags"]], spacing=6),
                            ft.Row([ft.ElevatedButton("Read", on_click=lambda e, post=p: open_post(e, post))], spacing=8)
                        ], spacing=12),
                        padding=16,
                        bgcolor=bg
                    ),
                    elevation=2,
                    width=760
                )
            )
        return cards

    posts_container.controls = build_cards(posts)
    active_tag = None

    def apply_filters(e=None):
        term = search.value.lower().strip()
        filtered = []
        for p in posts:
            hay = (p["title"] + " " + p["summary"] + " " + " ".join(p["tags"])) .lower()
            if term and term not in hay:
                continue
            if active_tag and active_tag not in p["tags"]:
                continue
            filtered.append(p)
        posts_container.controls = build_cards(filtered)
        if e is not None:
            e.page.update()

    def on_search(e):
        apply_filters(e)

    def on_tag_click(e, tag):
        nonlocal active_tag
        active_tag = None if active_tag == tag else tag
        apply_filters(e)

    search = ft.TextField(label="Search posts", width=420, on_change=on_search)
    tag_buttons = ft.Row([ft.ElevatedButton(t, on_click=lambda e, tag=t: on_tag_click(e, tag)) for t in all_tags], spacing=8)

    controls = [header, ft.Divider(), ft.Row([search, ft.Container(expand=True)]), tag_buttons, ft.Divider(), posts_container]
    return ft.Column(controls=controls, spacing=12)