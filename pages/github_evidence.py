import flet as ft


def github_page():
    header = ft.Row([
        ft.Text("GitHub Evidence", size=22, weight=ft.FontWeight.BOLD),
        ft.Container(expand=True),
        ft.Text("Repository highlights", size=12, color="#666666")
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    # sample repo data (name, desc, url, language, stars, readme)
    repos = [
        {
            "name": "portfolio",
            "desc": "Live UI portfolio built with Flet",
            "url": "https://github.com/Taleinawa-0511/portfolio",
            "language": "Python",
            "stars": 42,
            "readme": """# Portfolio\n\nThis repository contains the source for the web portfolio built with Flet. Highlights include responsive layout and project pages."""
        },
        {
            "name": "matlab-projects",
            "desc": "MATLAB exercises and certificates",
            "url": "https://github.com/Taleinawa-0511/matlab-projects",
            "language": "MATLAB",
            "stars": 18,
            "readme": """# MATLAB Projects\n\nCollection of MATLAB scripts and reports for coursework and experiments."""
        }
    ]

    # helper to open repo README in dialog
    def open_repo(e, repo):
        def close_dialog(e):
            e.page.dialog.open = False
            e.page.update()

        dlg = ft.AlertDialog(
            title=ft.Text(repo["name"], weight=ft.FontWeight.BOLD),
            content=ft.Container(ft.Text(repo["readme"], size=13), width=760),
            actions=[ft.TextButton("Open on GitHub", on_click=lambda e: e.page.launch_url(repo["url"])), ft.TextButton("Close", on_click=close_dialog)]
        )

        e.page.dialog = dlg
        dlg.open = True
        e.page.update()

    # build cards
    def build_cards(filtered):
        cards = []
        for i, r in enumerate(filtered):
            bg = "#ffffff" if i % 2 == 0 else "#f6fbff"
            left = ft.Row([ft.Icon(ft.Icons.CODE, color="#4B7BEC"), ft.Container(width=10)])
            center = ft.Column([
                ft.Text(r["name"], weight=ft.FontWeight.BOLD, color="#173f6b"),
                ft.Text(r["desc"], size=13, color="#666666"),
                ft.Row([ft.Container(ft.Text(r["language"], size=11), padding=ft.Padding(6, 2), bgcolor="#eef5ff", border_radius=6), ft.Container(ft.Text(f"★ {r['stars']}", size=11), padding=ft.Padding(6, 2))], spacing=8)
            ], spacing=6)
            actions = ft.Row([ft.ElevatedButton("View", on_click=lambda e, u=r["url"]: e.page.launch_url(u), bgcolor="#4B7BEC"), ft.ElevatedButton("Readme", on_click=lambda e, repo=r: open_repo(e, repo))], spacing=8)

            row = ft.Row([left, center, ft.Container(expand=True), actions], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
            cards.append(ft.Card(content=ft.Container(content=row, padding=12, bgcolor=bg), elevation=2, width=760))
        return cards

    # initial
    repos_container = ft.Column()
    repos_container.controls = build_cards(repos)

    # filters
    all_langs = sorted({r["language"] for r in repos})
    active_lang = None

    def apply_filters(e=None):
        term = search.value.lower().strip()
        filtered = []
        for r in repos:
            hay = (r["name"] + " " + r["desc"] + " " + r["language"]).lower()
            if term and term not in hay:
                continue
            if active_lang and active_lang != r["language"]:
                continue
            filtered.append(r)
        repos_container.controls = build_cards(filtered)
        if e is not None:
            e.page.update()

    def on_search(e):
        apply_filters(e)

    def on_lang_click(e, lang):
        nonlocal active_lang
        if active_lang == lang:
            active_lang = None
        else:
            active_lang = lang
        apply_filters(e)

    search = ft.TextField(label="Search repositories", width=420, on_change=on_search)
    lang_buttons = ft.Row([ft.ElevatedButton(l, on_click=lambda e, lang=l: on_lang_click(e, lang)) for l in all_langs], spacing=8)

    summary = ft.Card(content=ft.Container(content=ft.Column([ft.Text("Summary", weight=ft.FontWeight.BOLD), ft.Text("Commit history, PRs, and impact metrics are available in each repository." , size=13)], spacing=8), padding=12), elevation=2, width=760)

    controls = [header, ft.Divider(), ft.Row([search, ft.Container(expand=True)]), lang_buttons, ft.Divider(), summary, repos_container]

    return ft.Column(controls=controls, spacing=12)